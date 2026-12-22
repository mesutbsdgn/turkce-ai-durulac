"""Kurulu paket için ağsız, örnek metinle işlev testi."""
import argparse
import json
from pathlib import Path
import re
import sys


def denetle():
    import bilgi_koruma
    import tarama
    kok = Path(__file__).resolve().parents[1]
    def oku(ad):
        return (kok / ad).read_text(encoding="utf-8-sig").strip()

    once, sonra = oku("ornekler/once.txt"), oku("ornekler/sonra.txt")
    surum = re.search(r'^  version: "([0-9.]+)"$', oku("SKILL.md"), re.M)
    if not surum:
        raise ValueError("Sürüm bulunamadı.")
    kurallar = tarama.derle()
    sonuc = {
        "rehber": oku("DURULAC-CHATGPT.md").endswith("Rehber sonu • Durulaç " + surum[1]),
        "sozluk": bool(tarama.sozluk_kurallari()),
        "tarama": len(tarama.tara(once, kurallar)) > len(tarama.tara(sonra, kurallar)),
        "koruma": not bilgi_koruma.kayiplar(once, sonra),
        "kayip": "12" in bilgi_koruma.kayiplar(once, sonra.replace("12", "21")).get("sayı", []),
    }
    return {"surum": surum[1], "temel_hazir": all(sonuc.values()), "testler": sonuc}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    try:
        rapor = denetle()
    except (ImportError, OSError, ValueError) as hata:
        rapor = {"temel_hazir": False, "hata": str(hata)}
    print(json.dumps(rapor, ensure_ascii=False, indent=None if args.json else 2))
    sys.exit(0 if rapor["temel_hazir"] else 1)
