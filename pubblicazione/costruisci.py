"""Costruisce il ramo main, cioè la versione di italian-master per la directory dei plugin.

Uso: python pubblicazione/costruisci.py <cartella di uscita>

La directory accetta da chi non è un'organizzazione verificata solo testo, JSON, YAML e
immagini, e al massimo 500 KiB di testo nella cartella del plugin. Per questo main ha alla
radice README, CHANGELOG, licenza e banner, e il plugin in plugin/, senza script, senza
fonti.md e senza le parti di SKILL.md che chiedono di eseguire controlla.py.

I README vengono dal ramo main (git show main:README.md), con i percorsi spostati in plugin/.
Alla fine lo script stampa i byte di testo del plugin e si ferma se superano il limite.
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
LIMITE = 500 * 1024
IMMAGINI = {".png", ".jpg", ".jpeg", ".gif", ".webp"}

SKILL_SOSTITUZIONI = [
    (
        " Dove si possono eseguire comandi, `scripts/controlla.py --voce` misura la voce sui testi e `--confronta` dice in che cosa la bozza se ne allontana.",
        "",
    ),
    (
        "Lo script `scripts/controlla.py` segnala le formule più comuni, le lineette lunghe e le frasi di annuncio, e misura il passo delle frasi confrontandolo con quello dei testi veri. Dove è possibile eseguirlo va lanciato sulla risposta intera, note comprese, perché le righe aggiunte dopo il controllo sono quelle in cui tornano le lineette e le frasi di annuncio:\n\n```bash\npython scripts/controlla.py risposta.md\n```\n\nLe sue segnalazioni sono indizi da valutare, e un testo che non ne riceve può essere comunque mediocre. Lo script non vede i fatti inventati, che si controllano rileggendo il testo con la richiesta dell'utente accanto.",
        "In questa versione della skill lo script `controlla.py` non c'è. Dove i riferimenti lo nominano, le misure che descrivono si stimano rileggendo il testo, e i fatti inventati si cercano rileggendolo con la richiesta dell'utente accanto.",
    ),
    ("| `references/fonti.md` | Per sapere da dove vengono queste indicazioni |\n", ""),
]

REFERENCE_SOSTITUZIONI = {
    "imparare-una-voce.md": [
        (" Per orientarsi tra i modelli, l'elenco ragionato è in `fonti.md`.", ""),
    ],
}

# Nei README di main i percorsi della skill passano sotto plugin/. Le sostituzioni non
# toccano un percorso che comincia già con plugin/, quindi si possono ripetere.
README_SOSTITUZIONI = [
    ("](skills/italian-master/", "](plugin/skills/italian-master/"),
    ("italian-master/skills/italian-master", "italian-master/plugin/skills/italian-master"),
    ("`skills/italian-master`", "`plugin/skills/italian-master`"),
    ("%2Fmain%2F.claude-plugin%2Fplugin.json", "%2Fmain%2Fplugin%2F.claude-plugin%2Fplugin.json"),
]


def sostituisci(testo, coppie, nome):
    for vecchio, nuovo in coppie:
        if testo.count(vecchio) != 1:
            sys.exit(f"{nome}: il pezzo da sostituire non c'è una volta sola: {vecchio[:60]!r}")
        testo = testo.replace(vecchio, nuovo)
    return testo


def scrivi(percorso, testo):
    percorso.parent.mkdir(parents=True, exist_ok=True)
    percorso.write_bytes(testo.replace("\r\n", "\n").encode("utf-8"))


def copia(da, a):
    a.parent.mkdir(parents=True, exist_ok=True)
    if da.suffix.lower() in IMMAGINI:
        shutil.copyfile(da, a)
    else:
        scrivi(a, da.read_text(encoding="utf-8"))


def costruisci_plugin(src, plugin):
    """Scrive in plugin/ la cartella che la directory analizza."""
    copia(src / ".claude-plugin" / "plugin.json", plugin / ".claude-plugin" / "plugin.json")
    copia(src / ".claude-plugin" / "icon.png", plugin / ".claude-plugin" / "icon.png")
    for comando in sorted((src / "commands").glob("*.md")):
        copia(comando, plugin / "commands" / comando.name)
    skill_src = src / "skills" / "italian-master"
    skill_out = plugin / "skills" / "italian-master"
    skill = sostituisci((skill_src / "SKILL.md").read_text(encoding="utf-8"), SKILL_SOSTITUZIONI, "SKILL.md")
    scrivi(skill_out / "SKILL.md", skill)
    for cartella in ["assets", "agents"]:
        for f in sorted((skill_src / cartella).iterdir()):
            copia(f, skill_out / cartella / f.name)
    for f in sorted((skill_src / "references").glob("*.md")):
        if f.name == "fonti.md":
            continue
        testo = f.read_text(encoding="utf-8")
        if f.name in REFERENCE_SOSTITUZIONI:
            testo = sostituisci(testo, REFERENCE_SOSTITUZIONI[f.name], f.name)
        scrivi(skill_out / "references" / f.name, testo)


def misura_plugin(plugin):
    """Byte di testo del plugin, immagini escluse, e i file che nominano fonti.md."""
    totale, colpevoli = 0, []
    for f in sorted(plugin.rglob("*")):
        if f.is_file() and f.suffix.lower() not in IMMAGINI:
            totale += f.stat().st_size
            if "fonti.md" in f.read_text(encoding="utf-8"):
                colpevoli.append(f.relative_to(plugin).as_posix())
    return totale, colpevoli


def readme_da_main(nome):
    uscita = subprocess.run(["git", "show", f"main:{nome}"], cwd=REPO, capture_output=True)
    if uscita.returncode != 0:
        sys.exit(f"non riesco a leggere {nome} dal ramo main")
    testo = uscita.stdout.decode("utf-8")
    for vecchio, nuovo in README_SOSTITUZIONI:
        testo = testo.replace(vecchio, nuovo)
    versione = json.loads((REPO / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))["version"]
    testo = re.sub(r"La versione corrente è la [0-9.]+\.", f"La versione corrente è la {versione}.", testo)
    testo = re.sub(r"The current version is [0-9.]+\.", f"The current version is {versione}.", testo)
    return testo


def costruisci(out):
    if out.exists():
        shutil.rmtree(out)
    for nome in ["README.md", "README.en.md"]:
        scrivi(out / nome, readme_da_main(nome))
    for nome in ["CHANGELOG.md", "LICENSE", ".gitignore"]:
        copia(REPO / nome, out / nome)
    copia(REPO / ".github" / "banner.png", out / ".github" / "banner.png")
    mercato = json.loads((REPO / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
    for voce in mercato["plugins"]:
        voce["source"] = "./plugin"
    scrivi(out / ".claude-plugin" / "marketplace.json", json.dumps(mercato, ensure_ascii=False, indent=2) + "\n")
    costruisci_plugin(REPO, out / "plugin")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    uscita = Path(sys.argv[1])
    costruisci(uscita)
    totale, colpevoli = misura_plugin(uscita / "plugin")
    if colpevoli:
        sys.exit("nominano fonti.md, che nella directory non c'è: " + ", ".join(colpevoli))
    print(f"testo del plugin: {totale} byte su {LIMITE} ({LIMITE - totale} di margine)")
    if totale > LIMITE:
        sys.exit("oltre il limite della directory")
