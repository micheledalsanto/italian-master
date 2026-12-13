"""Prove della versione per la directory dei plugin (il ramo main).

La directory rifiuta un plugin con più di 500 KiB di testo se l'organizzazione non è
verificata. Le prove costruiscono la cartella plugin/ come la costruisce
pubblicazione/costruisci.py e controllano che resti sotto il limite.
"""
import importlib.util
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("costruisci", REPO / "pubblicazione" / "costruisci.py")
costruisci = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(costruisci)


class Pubblicazione(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._cartella = tempfile.TemporaryDirectory()
        cls.plugin = Path(cls._cartella.name) / "plugin"
        costruisci.costruisci_plugin(REPO, cls.plugin)
        cls.totale, cls.colpevoli = costruisci.misura_plugin(cls.plugin)

    @classmethod
    def tearDownClass(cls):
        cls._cartella.cleanup()

    def test_sotto_il_limite(self):
        self.assertLessEqual(self.totale, costruisci.LIMITE, "il testo del plugin supera i 500 KiB")

    def test_niente_script_ne_fonti(self):
        self.assertFalse((self.plugin / "skills" / "italian-master" / "scripts").exists())
        self.assertFalse((self.plugin / "skills" / "italian-master" / "references" / "fonti.md").exists())
        self.assertEqual(self.colpevoli, [], "file che nominano fonti.md")

    def test_skill_senza_controlla_da_eseguire(self):
        skill = (self.plugin / "skills" / "italian-master" / "SKILL.md").read_text(encoding="utf-8")
        self.assertNotIn("python scripts/controlla.py", skill)
        self.assertIn("lo script `controlla.py` non c'è", skill)

    def test_solo_file_ammessi(self):
        ammesse = {".md", ".json", ".yaml", ".yml"}  # l'unica immagine è l'icona chiesta dalla directory
        estranei = [f.relative_to(self.plugin).as_posix() for f in self.plugin.rglob("*")
                    if f.is_file() and f.suffix.lower() not in ammesse]
        self.assertEqual(estranei, [".claude-plugin/icon.png"])

    def test_icona_quadrata(self):
        import struct
        icona = (self.plugin / ".claude-plugin" / "icon.png").read_bytes()
        self.assertEqual(icona[:8], b"\x89PNG\r\n\x1a\n")
        larghezza, altezza = struct.unpack(">II", icona[16:24])
        self.assertEqual(larghezza, altezza)
        self.assertTrue(512 <= larghezza <= 2048)
        self.assertLess(len(icona), 2 * 1024 * 1024)

    def test_niente_da_scaricare_o_eseguire(self):
        """La directory blocca le istruzioni che scaricano o lanciano programmi."""
        vietati = ["npx ", "npm ", "pip ", "curl ", "wget ", "git clone", "controlla.py\"", "python scripts/", "python \""]
        trovati = []
        for f in self.plugin.rglob("*"):
            if f.is_file() and f.suffix.lower() != ".png":
                testo = f.read_text(encoding="utf-8")
                trovati += [f"{f.relative_to(self.plugin).as_posix()}: {v}" for v in vietati if v in testo]
        self.assertEqual(trovati, [])


if __name__ == "__main__":
    unittest.main()
