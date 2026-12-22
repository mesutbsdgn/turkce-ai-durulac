#!/usr/bin/env python3
"""Sohbet rehberi ve taşınabilir beceri paketini yerel Git kaydından üretir."""
import argparse
import json
import re
import subprocess
import zipfile
from pathlib import Path

KOK = Path(__file__).resolve().parents[1]
DOSYALAR = (
    "SKILL.md", "eval.md", "LICENSE", "LICENSE-NOTES.md", "THIRD-PARTY-NOTICES.md",
    "BASLAT.txt", "DURULAC-CHATGPT.md", "docs/kurulum.md", "docs/uyumluluk.md",
    "ornekler/once.txt", "ornekler/sonra.txt",
)

KOMUTLAR = {"baslat", "temizle", "tespit", "ozet", "istem", "kiyasla", "rapor", "yardim"}


def rehberi_dogrula(rehber, surum):
    satirlar = rehber.strip().splitlines()
    if (not satirlar or not satirlar[0].startswith(f"# Durulaç {surum} ")
            or satirlar[-1] != f"Rehber sonu • Durulaç {surum}"):
        raise ValueError("Sohbet rehberi eksik veya sürüm bilgisi farklı.")
    komutlar = re.findall(r"^- `/([a-z]+)` — .+$", rehber, re.M)
    if len(komutlar) != len(KOMUTLAR) or set(komutlar) != KOMUTLAR:
        raise ValueError("Eksik veya yinelenen sohbet komutu.")


def paketle(hedef):
    hedef.mkdir(parents=True, exist_ok=True)
    # Sadece izlenen varlıklar. Çalışma klasöründeki kişisel ayarlar ve belgeler dışarıda kalır.
    izlenen = subprocess.check_output(["git", "ls-files", "-z", "--", "assets", "references", "scripts/*.py", ":!scripts/test*", ":!scripts/paketle.py"], cwd=KOK)
    varliklar = [s for s in izlenen.decode("utf-8").split("\0") if s]
    if not varliklar:
        raise ValueError("Paket dosyaları bulunamadı. Git çalışma kopyasını kullanın.")
    rehber = (KOK / "DURULAC-CHATGPT.md").read_text(encoding="utf-8")
    surum = re.search(r'(?m)^  version: "([0-9.]+)"$', (KOK / "SKILL.md").read_text(encoding="utf-8"))
    if not surum:
        raise ValueError("SKILL.md sürümü bulunamadı.")
    rehberi_dogrula(rehber, surum[1])
    mesaj = (KOK / "BASLAT.txt").read_text(encoding="utf-8-sig")
    # TXT okuyucuları için UTF-8 işareti, Markdown için yalın UTF-8.
    (hedef / "BASLAT.txt").write_bytes(mesaj.encode("utf-8-sig"))
    (hedef / "DURULAC-CHATGPT.txt").write_bytes(rehber.encode("utf-8-sig"))
    (hedef / "DURULAC-CHATGPT.md").write_bytes(rehber.encode("utf-8"))
    manifest = {"name": "durulac", "description": "Durulaç Türkçe metin editörü",
                "version": surum[1], "author": {"name": "mesutbsdgn"}}

    def ekle(arsiv, isim, icerik):
        bilgi = zipfile.ZipInfo(isim)
        bilgi.create_system = 3
        bilgi.external_attr = 0o100644 << 16
        arsiv.writestr(bilgi, icerik, compress_type=zipfile.ZIP_DEFLATED)

    with zipfile.ZipFile(hedef / "DURULAC-CHATGPT.zip", "w") as paket, \
            zipfile.ZipFile(hedef / "DURULAC-CLAUDE-CODE.zip", "w") as eklenti:
        ekle(eklenti, ".claude-plugin/plugin.json", json.dumps(manifest).encode())
        ekle(eklenti, "README.md", (KOK / "docs/claude-plugin.md").read_bytes())
        ekle(eklenti, ".claude-plugin/icon.svg", (KOK / "assets/durulac-logo.svg").read_bytes())
        ekle(eklenti, "LICENSE", (KOK / "LICENSE").read_bytes())
        for ad in sorted((*DOSYALAR, *varliklar)):
            yol = KOK / ad
            if yol.is_symlink() or KOK not in yol.resolve().parents:
                raise ValueError("Paket dışına bağlantı: " + ad)
            veri = yol.read_bytes()
            ekle(paket, "turkce-ai-durulac/" + ad, veri)
            ekle(eklenti, "skills/turkce-ai-durulac/" + ad, veri)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cikti", type=Path, required=True)
    paketle(ap.parse_args().cikti)
