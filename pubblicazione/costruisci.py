"""Costruisce il ramo main, cioè la versione di italian-master per la directory dei plugin.

Uso: python pubblicazione/costruisci.py <cartella di uscita>

La directory accetta da chi non è un'organizzazione verificata solo testo, JSON e YAML,
niente immagini o font, nemmeno l'icona, e al massimo 500.000 byte di testo nella cartella
del plugin (la build si ferma a 480.000, per avere margine). Non accetta istruzioni che eseguono programmi assenti dal plugin o scaricati al
momento. Per questo main ha alla radice README, CHANGELOG, licenza e banner, e il plugin in
plugin/, senza script, senza fonti.md e senza le parti di SKILL.md, dei comandi e dei
riferimenti che chiedono di eseguire controlla.py.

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
# La directory rifiuta «troppo testo» già a 506.068 byte: il limite è 500.000 byte, e si tiene margine.
LIMITE = 480_000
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
    (
        "In questa versione della skill lo script `controlla.py` non c'è.",
        "In questa versione della skill mancano `giochi-di-parole.md`, `narrativa-fantastica.md` e `scrittura-accademica.md`: dove gli altri riferimenti li nominano, valgono le indicazioni di questa pagina. Lo script `controlla.py` non c'è.",
    ),
    (" `references/narrativa-fantastica.md` per fantasy, fiaba e fantastico quotidiano,", ""),
    (" Vedi `references/scrittura-accademica.md`.", ""),
    (" Vedi `references/giochi-di-parole.md`.", ""),
    ("| `references/giochi-di-parole.md` | Per un claim, un titolo di campagna o un nome con un gioco di parole: storpiatura e doppio senso, come si cercano, come si scelgono, come si consegnano |\n", ""),
    ("| `references/narrativa-fantastica.md` | Per un racconto, una scena o un attacco di genere fantastico: fantasy, fiaba, fantastico di paese o urbano |\n", ""),
    ("| `references/scrittura-accademica.md` | Per una tesi, un saggio, un articolo di rivista, un riassunto per un convegno: persona, introduzione, citazioni, norme editoriali |\n", ""),
]

# Riferimenti che non vanno nella versione per la directory, per stare sotto il limite di testo.
ESCLUSI = {"fonti.md", "giochi-di-parole.md", "narrativa-fantastica.md", "scrittura-accademica.md"}

REFERENCE_SOSTITUZIONI = {
    "imparare-una-voce.md": [
        (" Per orientarsi tra i modelli, l'elenco ragionato è in `fonti.md`.", ""),
        (
            "Se i testi sono in file e si possono eseguire comandi, lo script della skill conta quello che a occhio si stima male: la persona di chi scrive e quella del lettore, la lunghezza media delle frasi e dei capoversi, la quota di frasi brevi e di periodi lunghi, la punteggiatura, i legami che l'autore usa di più e quelli che non usa mai, le parole che tornano.\n\n```bash\npython scripts/controlla.py --voce post1.md post2.md post3.md\npython scripts/controlla.py --voce post1.md post2.md post3.md --confronta bozza.md\n```\n\nIl secondo comando dice in quali misure la bozza si allontana dalla voce, e va lanciato prima di consegnare un testo scritto «con la voce di». Sotto",
            "Alcune cose a occhio si stimano male, e vanno contate sui testi: la persona di chi scrive e quella del lettore, la lunghezza media delle frasi e dei capoversi, la quota di frasi brevi e di periodi lunghi, la punteggiatura, i legami che l'autore usa di più e quelli che non usa mai, le parole che tornano. Le stesse misure, prese sulla bozza, dicono in che cosa si allontana dalla voce, e vanno prese prima di consegnare un testo scritto «con la voce di». Sotto",
        ),
    ],
}

# I comandi del plugin non chiedono di lanciare controlla.py, che nella directory non c'è.
COMANDI_SOSTITUZIONI = {
    "rivedi.md": [
        (
            "2. Se puoi eseguire comandi, lancia `python \"${CLAUDE_PLUGIN_ROOT}/skills/italian-master/scripts/controlla.py\"` sul testo e tieni conto delle segnalazioni, che sono indizi e non verdetti.\n3. ",
            "2. ",
        ),
        ("\n4. Consegna", "\n3. Consegna"),
    ],
    "voce.md": [
        (
            "2. Se puoi eseguire comandi, misura la voce con `python \"${CLAUDE_PLUGIN_ROOT}/skills/italian-master/scripts/controlla.py\" --voce` seguito dai file. Se l'utente ha indicato anche una bozza, aggiungi `--confronta` e il file della bozza.",
            "2. Conta sui testi le misure che il riferimento elenca: persona, lunghezza delle frasi e dei capoversi, punteggiatura, legami e parole che tornano. Se l'utente ha indicato anche una bozza, prendi le stesse misure anche su quella.",
        ),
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
    for comando in sorted((src / "commands").glob("*.md")):
        testo = comando.read_text(encoding="utf-8")
        if comando.name in COMANDI_SOSTITUZIONI:
            testo = sostituisci(testo, COMANDI_SOSTITUZIONI[comando.name], comando.name)
        scrivi(plugin / "commands" / comando.name, testo)
    skill_src = src / "skills" / "italian-master"
    skill_out = plugin / "skills" / "italian-master"
    skill = sostituisci((skill_src / "SKILL.md").read_text(encoding="utf-8"), SKILL_SOSTITUZIONI, "SKILL.md")
    scrivi(skill_out / "SKILL.md", skill)
    for cartella in ["assets", "agents"]:
        for f in sorted((skill_src / cartella).iterdir()):
            copia(f, skill_out / cartella / f.name)
    for f in sorted((skill_src / "references").glob("*.md")):
        if f.name in ESCLUSI:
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


CHANGELOG_DA = "## [1.20.4]"
CHANGELOG_RINVIO = (
    "## Versioni precedenti\n\n"
    "Le versioni fino alla 1.20.4 sono nel CHANGELOG del ramo "
    "[`completo`](https://github.com/micheledalsanto/italian-master/blob/completo/CHANGELOG.md).\n"
)


def changelog_breve():
    """Il CHANGELOG di main: le versioni recenti, senza i comandi di installazione di quelle vecchie."""
    testo = (REPO / "CHANGELOG.md").read_text(encoding="utf-8")
    if testo.count(CHANGELOG_DA) != 1:
        sys.exit(f"CHANGELOG.md: manca {CHANGELOG_DA}")
    return testo[: testo.index(CHANGELOG_DA)] + CHANGELOG_RINVIO


COMPLETO = "https://github.com/micheledalsanto/italian-master/blob/completo/"

# Il CONTRIBUTING di main: i criteri sì, i comandi e la struttura del ramo completo no.
CONTRIBUTING_SOSTITUZIONI = [
    (
        "1. Apri una issue per discutere le modifiche grandi. Per le piccole basta una pull request.\n2. Modifica i file in `skills/italian-master/`.\n3. Se aggiungi una formula allo script, provala su un testo vero e controlla che non scatti su frasi innocenti.\n4.",
        "1. Apri una issue per discutere le modifiche grandi. Per le piccole basta una pull request, aperta verso il ramo `completo`: il ramo `main` è costruito da lì a ogni versione, e le modifiche fatte direttamente su `main` andrebbero perse.\n2. Modifica i file in `skills/italian-master/` del ramo `completo`.\n3.",
    ),
    ("\n5. Aggiungi una riga", "\n4. Aggiungi una riga"),
    ("\n6. Se cambi il `README.md`", "\n5. Se cambi il `README.md`"),
    (" Aggiungi la fonte in `references/fonti.md` se è nuova.", " Aggiungi la fonte in `references/fonti.md`, nel ramo `completo`, se è nuova."),
    (
        " Prima di aprire la pull request passa il tuo testo allo script:\n\n```bash\npython skills/italian-master/scripts/controlla.py skills/italian-master/SKILL.md\n```\n\nNei file di riferimento molte segnalazioni sono inevitabili, perché contengono gli esempi da evitare. In `SKILL.md` e nel `README.md` dovrebbero essere vicine a zero.",
        " Prima di aprire la pull request conviene passare il testo al correttore del ramo `completo`.",
    ),
]


def contributing_breve():
    testo = (REPO / "CONTRIBUTING.md").read_text(encoding="utf-8")
    testo = sostituisci(testo, CONTRIBUTING_SOSTITUZIONI, "CONTRIBUTING.md")
    taglio = "## Struttura\n"
    if testo.count(taglio) != 1:
        sys.exit("CONTRIBUTING.md: manca la sezione Struttura")
    return testo[: testo.index(taglio)] + (
        "## Struttura, prove e correttore\n\n"
        "La struttura della repo, le prove automatiche, il correttore e i casi di prova sono descritti nel "
        f"[CONTRIBUTING completo]({COMPLETO}CONTRIBUTING.md) del ramo `completo`, dove si lavora.\n"
    )


def costruisci(out):
    if out.exists():
        shutil.rmtree(out)
    for nome in ["README.md", "README.en.md"]:
        scrivi(out / nome, readme_da_main(nome))
    scrivi(out / "CHANGELOG.md", changelog_breve())
    scrivi(out / "CONTRIBUTING.md", contributing_breve())
    for nome in ["LICENSE", ".gitignore", "CODE_OF_CONDUCT.md", "CODE_OF_CONDUCT.it.md", "SECURITY.md"]:
        copia(REPO / nome, out / nome)
    copia(REPO / ".github" / "banner.png", out / ".github" / "banner.png")
    copia(REPO / ".github" / "pull_request_template.md", out / ".github" / "pull_request_template.md")
    for f in sorted((REPO / ".github" / "ISSUE_TEMPLATE").glob("*.yml")):
        copia(f, out / ".github" / "ISSUE_TEMPLATE" / f.name)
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
