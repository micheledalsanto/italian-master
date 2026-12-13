# Changelog

Le modifiche rilevanti di questa skill, versione per versione. Il formato segue [Keep a Changelog](https://keepachangelog.com/it/1.1.0/) e i numeri di versione seguono il [versionamento semantico](https://semver.org/lang/it/).

## [1.23.3] - 2026-12-13

### Corretto

- **La versione per la directory ha meno testo.** La directory ha rifiutato la 1.23.2 perché il testo da controllare era troppo: 506.068 byte, sopra un limite che a quanto pare è di 500.000 byte e non di 500 KiB. La versione per la directory non contiene più `giochi-di-parole.md`, `narrativa-fantastica.md` e `scrittura-accademica.md`, e `SKILL.md` lì lo dice; il ramo `completo` resta intero. Ora sono 477.121 byte, e la prova sulla build si ferma oltre i 480.000.

## [1.23.2] - 2026-12-13

### Corretto

- **Nel README di `main` nessun passo di installazione scarica ed esegue codice.** La directory dei plugin ha bloccato la 1.23.1 perché il README proponeva l'installatore che scarica il ramo `completo` senza fissarne versione e checksum. Ora il README di `main` installa la skill come plugin, o copiandone la cartella, e crea la configurazione con `/italian-master:configura`; l'installatore, skills.sh e il correttore sono descritti solo nel ramo `completo`. Una prova controlla che i README costruiti per `main` non contengano comandi che scaricano o eseguono codice.
- Il CHANGELOG di `main` riporta solo le versioni dalla 1.21.0 in poi, che non citano comandi di installazione, e rimanda per le precedenti a quello del ramo `completo`.

## [1.23.1] - 2026-12-13

### Corretto

- **Le note delle revisioni stanno in un capoverso.** La sezione sulle revisioni chiedeva note «raggruppate per tipo di intervento», e la 1.23.0 ammetteva «un capoverso breve per tipo di intervento»: nelle prove le note sotto una riscrittura restavano di tre capoversi, circa 180 parole. Ora sono tre o quattro frasi in un solo capoverso, una per tipo di intervento.

## [1.23.0] - 2026-12-13

### Modificato

- **Le note sono più corte.** `SKILL.md` diceva «poche righe», e nelle prove le note sotto una riscrittura arrivavano a due o tre capoversi, con la stessa richiesta di dati ripetuta. Ora indica tre o quattro frasi, e i dati mancanti si chiedono una volta sola, tutti insieme.
- **Il lei verso l'utente tiene in ogni verbo.** Dopo la 1.22.0 le note davano del lei all'utente e poi scivolavano sul voi («se consegnate»), o alternavano «Lei» e «le». La regola ora lo dice con un esempio, e chiede la stessa forma del pronome in tutte le note.

## [1.22.1] - 2026-12-13

### Corretto

- La versione per la directory non contiene più l'icona. La revisione automatica rifiuta le immagini e i font che non riesce a controllare, anche l'icona che la documentazione chiedeva di aggiungere, e la 1.22.0 era stata bloccata per questo. La prova sulla build torna a controllare che nella cartella `plugin/` ci siano solo testo, JSON e YAML.

## [1.22.0] - 2026-12-13

### Modificato

- **Le note danno del lei a chi ha dato del lei.** La regola diceva solo di dare del tu a chi aveva dato del tu, e nelle prove le note sotto il testo passavano al tu («ti conviene», «se me li mandi») anche con chi aveva scritto «mi scriva» o «potrebbe rivedere». Ora `SKILL.md` lo dice con un esempio, e il controllo prima di inviare lo verifica.
- **Nelle revisioni non entrano dettagli nuovi, nemmeno segnalati.** Un dettaglio verosimile che né l'originale né la richiesta contengono, come «prima dell'alba» per un forno che consegna entro le sette, resta fuori dal testo rivisto: dirlo nelle note non lo rende un fatto.

## [1.21.2] - 2026-12-13

### Corretto

- **Nessuna istruzione scarica o lancia programmi.** `tono-e-pubblico.md` diceva di creare la configurazione con un pacchetto npm che non esiste e che quindi chiunque avrebbe potuto pubblicare. Ora il modello si copia e si compila a mano, oppure con il comando `/italian-master:configura`. La scansione di sicurezza della directory aveva bloccato la 1.21.1 per questo.
- Nella versione per la directory i comandi `/rivedi` e `/voce` e il riferimento `imparare-una-voce.md` non chiedono più di lanciare `controlla.py`, che lì non c'è: le misure si prendono leggendo i testi. Una prova controlla che nella cartella `plugin/` non restino comandi da scaricare o da eseguire.
- L'icona quadrata torna nella versione per la directory, in `plugin/.claude-plugin/icon.png`, come la directory chiede per la scheda del plugin.

## [1.21.1] - 2026-12-11

### Corretto

- La versione per la directory non contiene più `icon.png`. Nessun file del plugin la usava, e la directory rifiuta le immagini e i font che il plugin non usa. La prova sulla build ora controlla che nella cartella `plugin/` non ci siano immagini.

## [1.21.0] - 2026-12-11

### Modificato

- **Il plugin sta nella cartella `plugin/` del ramo `main`.** La directory dei plugin di Anthropic accetta da chi non è un'organizzazione verificata al massimo 500 KiB di testo, e la 1.20.4 ne aveva circa 690. Alla radice di `main` restano README, CHANGELOG, licenza e banner, che non contano, e `marketplace.json` punta a `./plugin`. Chi installa con `/plugin marketplace add` non deve cambiare niente.
- **I riferimenti sono più corti di circa un quinto.** Sono state tolte le frasi che ripetevano un concetto già detto, buona parte delle descrizioni di come sono stati raccolti i testi, che `fonti.md` riassume, e la seconda e la terza copia dell'avviso di chiusura estiva, che ora sta solo in `corrispondenza-formale.md`. Le misure, le tabelle, gli esempi e i modelli scritti dall'autore sono rimasti com'erano.
- `fonti.md` resta nel ramo `completo` e non va nella versione della directory, perché dice da dove vengono le regole e non serve a scrivere.
- Lo script `pubblicazione/costruisci.py`, nel ramo `completo`, costruisce `main` a ogni versione, e una prova controlla che il plugin resti sotto il limite.

### Corretto

- In `mente-del-lettore.md` l'esempio della frase che si legge meglio era sgrammaticato («che la ditta lo aveva mandato a controllare»).
- In `titoli.md` la regola del presente nei titoli non contraddice più la sezione sulle forme dei titoli veri, dove la forma più comune è il passato prossimo.

## Versioni precedenti

Le versioni fino alla 1.20.4 sono nel CHANGELOG del ramo [`completo`](https://github.com/micheledalsanto/italian-master/blob/completo/CHANGELOG.md).
