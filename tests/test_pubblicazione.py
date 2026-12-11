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
        ammesse = {".md", ".json", ".yaml", ".yml"}  # niente immagini: la directory rifiuta quelle che il plugin non usa
        estranei = [f.relative_to(self.plugin).as_posix() for f in self.plugin.rglob("*")
                    if f.is_file() and f.suffix.lower() not in ammesse]
        self.assertEqual(estranei, [])


if __name__ == "__main__":
    unittest.main()
