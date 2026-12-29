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
        self.assertIn("script `controlla.py` non c'è", skill)

    def test_solo_file_ammessi(self):
        ammesse = {".md", ".json", ".yaml", ".yml"}  # niente immagini né font: la revisione automatica della directory li rifiuta
        estranei = [f.relative_to(self.plugin).as_posix() for f in self.plugin.rglob("*")
                    if f.is_file() and f.suffix.lower() not in ammesse]
        self.assertEqual(estranei, [])

    def test_niente_da_scaricare_o_eseguire(self):
        """La directory blocca le istruzioni che scaricano o lanciano programmi."""
        vietati = ["npx ", "npm ", "pip ", "curl ", "wget ", "git clone", "controlla.py\"", "python scripts/", "python \""]
        trovati = []
        for f in self.plugin.rglob("*"):
            if f.is_file():
                testo = f.read_text(encoding="utf-8")
                trovati += [f"{f.relative_to(self.plugin).as_posix()}: {v}" for v in vietati if v in testo]
        self.assertEqual(trovati, [])


    def test_readme_di_main_senza_comandi_da_scaricare(self):
        """La directory blocca i passi di installazione che scaricano codice non fissato."""
        import re
        for nome in ["README.md", "README.en.md"]:
            testo = costruisci.readme_da_main(nome)
            blocchi = "\n".join(re.findall(r"```[a-z]*\n(.*?)```", testo, re.S))
            for vietato in ["npx ", "npm ", "pip ", "curl ", "wget ", "python "]:
                self.assertNotIn(vietato, blocchi, f"{nome}: {vietato.strip()} in un blocco di comandi")


    def test_changelog_di_main_senza_comandi(self):
        testo = costruisci.changelog_breve()
        self.assertIn("## [1.21.0]", testo)
        self.assertNotIn("## [1.20.4]", testo)
        for vietato in ["npx", "`npm ", "`pip ", "`curl ", "`python "]:
            self.assertNotIn(vietato, testo)


    def test_contributing_di_main_senza_comandi(self):
        testo = costruisci.contributing_breve()
        self.assertNotIn("```", testo)
        self.assertIn("ramo `completo`", testo)


if __name__ == "__main__":
    unittest.main()
