import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unicodedata import normalize

import bilgi_koruma as bilgi
import tarama


class Duzeltmeler(unittest.TestCase):
    def test_ad(self):
        self.assertEqual(bilgi.kayiplar("Bugün Van açık.", "Bugün Vancouver açık."), {"ad": ["Van"]})
        self.assertFalse(bilgi.kayiplar("Bugün Van açık.", "Van’da hava açık."))

    def test_turkce(self):
        metin = 'Kent Şişli için “Önlem alındı” dedi.'
        self.assertFalse(bilgi.kayiplar(metin, normalize("NFD", metin)))
        self.assertIn("alıntı", bilgi.kayiplar(metin, metin.replace("alındı", "alınmadı")))

    def test_kod(self):
        blok = "\n\n".join(["Ayrıca önem arz ediyor."] * 3)
        tara = lambda s: tarama.tara(s, tarama.derle())
        self.assertIn(52, [b[2] for b in tara(blok)])
        self.assertFalse(tara("\ufeff````md\n```\n" + blok + "\n````"))
        self.assertFalse(tara("~~~\n\n" + blok + "\n~~~"))

    def test_json(self):
        with tempfile.TemporaryDirectory() as d:
            yol = Path(d) / "test.json"
            for veri, kod in [('[{"id":1,"ozet":"Şubat"}]', 0), ('{}', 2),
                               ('[{"id":1,"ozet":"a"},{"id":1,"ozet":"b"}]', 2),
                               ('[{"id":1}]', 2), ('[{"ozet":"x"}]', 2), ('{', 2)]:
                yol.write_text(veri, encoding="utf-8-sig")
                with self.subTest(veri=veri), contextlib.redirect_stderr(io.StringIO()):
                    self.assertEqual(bilgi.main(["--json", str(yol), str(yol)]), kod)


if __name__ == "__main__":
    unittest.main()
