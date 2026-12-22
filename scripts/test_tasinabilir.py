"""Sohbet, Agent Skills, Claude Code ve yerel MCP dağıtım denetimleri."""
import asyncio
import codecs
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

sys.dont_write_bytecode = True
DIZIN = Path(__file__).resolve().parent
sys.path.insert(0, str(DIZIN))
import paketle
from durulac_mcp import durulac_tara, durulac_kiyasla


class Paket(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.gecici = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.gecici.cleanup)
        cls.kok = Path(cls.gecici.name)
        paketle.paketle(cls.kok)
        with zipfile.ZipFile(cls.kok / "DURULAC-CHATGPT.zip") as z:
            z.extractall(cls.kok)
        cls.beceri = cls.kok / "turkce-ai-durulac"

    def test_rehber(self):
        kaynak = (self.beceri / "DURULAC-CHATGPT.md").read_bytes()
        txt = (self.kok / "DURULAC-CHATGPT.txt").read_bytes()
        self.assertTrue(txt.startswith(codecs.BOM_UTF8))
        self.assertEqual(txt.decode("utf-8-sig"), kaynak.decode("utf-8"))
        self.assertIn("Durulaç", txt.decode("utf-8-sig"))
        self.assertFalse(kaynak.startswith(codecs.BOM_UTF8))
        self.assertEqual((self.kok / "DURULAC-CHATGPT.md").read_bytes(), kaynak)

    def test_baslatma_mesaji(self):
        mesaj = (self.kok / "BASLAT.txt").read_text(encoding="utf-8-sig").strip()
        self.assertIn("https://raw.githubusercontent.com/mesutbsdgn/turkce-ai-durulac/main/DURULAC-CHATGPT.md", mesaj)
        for dosya in ("README.md", "docs/uyumluluk.md", "BASLAT.txt"):
            self.assertIn(mesaj, (paketle.KOK / dosya).read_text(encoding="utf-8-sig"))

    def test_kesik_rehber(self):
        s = (self.beceri / "DURULAC-CHATGPT.md").read_text(encoding="utf-8")
        with self.assertRaises(ValueError):
            paketle.rehberi_dogrula(s.rsplit("Rehber sonu", 1)[0], s.split()[2])

    def test_eksik_ve_yinelenen(self):
        s = (self.beceri / "DURULAC-CHATGPT.md").read_text(encoding="utf-8")
        for kusur in (s.replace("/kiyasla", "/rapor"), s.replace("/istem", "")):
            with self.assertRaises(ValueError):
                paketle.rehberi_dogrula(kusur, s.split()[2])

    def test_eski_surum(self):
        s = (self.beceri / "DURULAC-CHATGPT.md").read_text(encoding="utf-8")
        with self.assertRaises(ValueError):
            paketle.rehberi_dogrula(s, "0.0.0")

    def test_beceri(self):
        with zipfile.ZipFile(self.kok / "DURULAC-CHATGPT.zip") as z:
            self.assertIn("turkce-ai-durulac/SKILL.md", z.namelist())
            for ad in z.namelist():
                self.assertTrue(ad.startswith("turkce-ai-durulac/"))
                self.assertNotIn("..", Path(ad).parts)
                self.assertNotIn("yerel-kaynak.json", ad)
                self.assertNotIn(".git", ad)

    def test_eklenti(self):
        with zipfile.ZipFile(self.kok / "DURULAC-CLAUDE-CODE.zip") as z:
            m = json.loads(z.read(".claude-plugin/plugin.json"))
            self.assertEqual(m["name"], "durulac")
            self.assertEqual(z.read("skills/turkce-ai-durulac/SKILL.md"), (self.beceri / "SKILL.md").read_bytes())
            self.assertIn(m["version"], (self.beceri / "DURULAC-CHATGPT.md").read_text(encoding="utf-8"))

    def test_paket_calistir(self):
        p = subprocess.run([sys.executable, "-B", "-S", "-X", "utf8", "scripts/kurulum_doktoru.py", "--json"],
                           cwd=self.beceri, capture_output=True, encoding="utf-8", timeout=60)
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertTrue(json.loads(p.stdout)["temel_hazir"])

    def test_paket_ayni(self):
        paketle.paketle(self.kok / "ikinci")
        for ad in ("DURULAC-CHATGPT.zip", "DURULAC-CLAUDE-CODE.zip"):
            self.assertEqual((self.kok / ad).read_bytes(), (self.kok / "ikinci" / ad).read_bytes())


class Arac(unittest.TestCase):
    def test_metin(self):
        with self.assertRaises(ValueError):
            durulac_tara(" ")
        self.assertFalse(durulac_tara("Önem arz ediyor.", "edebî")["tarandi"])
        self.assertTrue(durulac_tara("Önem arz ediyor.")["bulgular"])
        self.assertEqual(durulac_kiyasla("12 okul", "21 okul")["kayiplar"], {"sayı": ["12"]})

    @unittest.skipUnless(importlib.util.find_spec("mcp"), "İsteğe bağlı MCP SDK yok")
    def test_stdio(self):
        from mcp import ClientSession, StdioServerParameters
        from mcp.client.stdio import stdio_client

        async def dene():
            p = StdioServerParameters(command=sys.executable, args=["-B", str(DIZIN / "durulac_mcp.py")])
            async with stdio_client(p) as (r, w):
                async with ClientSession(r, w) as oturum:
                    await oturum.initialize()
                    self.assertEqual({t.name for t in (await oturum.list_tools()).tools},
                                     {"durulac_tara", "durulac_kiyasla"})
                    for arac, veri in [(durulac_tara, {"metin": "Önem arz ediyor."}),
                                       (durulac_kiyasla, {"once": "12 okul", "sonra": "21 okul"})]:
                        cevap = await oturum.call_tool(arac.__name__, veri)
                        self.assertFalse(cevap.isError)
                        self.assertEqual(cevap.structuredContent, arac(**veri))

        asyncio.run(asyncio.wait_for(dene(), timeout=60))


if __name__ == "__main__":
    unittest.main()
