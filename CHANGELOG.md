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

## [1.20.4] - 2026-11-18

### Corretto

- Tolto dal README il badge dei test: GitHub non trova il workflow, che sta solo nel ramo `completo`, e il badge mostrava un errore.

## [1.20.3] - 2026-11-18

### Corretto

- I badge del README mostravano «missing»: la versione ora si legge da `.claude-plugin/plugin.json` e lo stato dei test dal ramo `completo`, dove stanno `package.json` e il workflow.

## [1.20.2] - 2026-11-10

### Modificato

- **Il ramo `main` contiene solo la skill.** La directory dei plugin di Anthropic accetta da chi non è un'organizzazione verificata solo file Markdown, di testo, JSON, YAML e immagini. Il correttore `controlla.py`, l'installatore per npx, il benchmark e i test sono passati nel ramo `completo`, e in questa versione i controlli che faceva lo script si fanno rileggendo il testo.
- L'installazione con npx ora si fa con `npx github:micheledalsanto/italian-master#completo`.

## [1.20.1] - 2026-11-10

### Corretto

- I due grafici del benchmark nel README (`.github/benchmark.svg` e `.github/benchmark.en.svg`) sono scritti su più righe. Su una riga sola, con il foglio di stile dentro, il controllo automatico della directory dei plugin non riusciva a leggerli e teneva la versione in attesa di revisione. Il disegno non cambia.

## [1.20.0] - 2026-10-16

### Modificato

- **La descrizione della skill nomina i generi in cui non si attivava.** Nel benchmark la 1.18.6 si attivava in 17 sessioni su 24 e non scattava mai sulla spiegazione per una bambina né sulla scena realistica. La descrizione ora elenca anche pagine «Chi siamo», claim, slogan e nomi, racconti, scene e altra narrativa, testi e spiegazioni per bambini, ed è più corta (879 caratteri anziché 939). Nella 1.20.0 le attivazioni salgono a 22 su 24, e il testo con la skill è giudicato migliore in 21 confronti su 24, con un pari.
- Il README, in italiano e in inglese, aggiunge la 1.20.0 al grafico e alla tabella del benchmark, e riscrive i limiti della skill in «Fonti e limiti».

## [1.19.0] - 2026-10-16

### Aggiunto

- **Benchmark contro Claude senza skill (`evals/benchmark.py`).** Dodici casi fissi, copiati da `evals.json` in `evals/benchmark/casi.json`, vengono eseguiti due volte con la skill e due volte senza. Ogni coppia di risposte va a una sessione separata che non sa quale delle due abbia usato la skill e sceglie la migliore. Lo script misura anche le formule segnalate da `controlla.py` ogni mille parole e quante volte la skill si è attivata. Riusa le risposte già salvate, quindi un giro interrotto dal limite di utilizzo riprende da dove si era fermato, e segnala le versioni che Claude Code non riesce a caricare. Nella repo vanno solo i numeri aggregati (`evals/benchmark/esiti.json`) e il grafico.
- **Il README, in italiano e in inglese, ha una sezione «Messa alla prova contro Claude da solo»** con il grafico (`.github/benchmark.svg`, chiaro e scuro), la tabella delle versioni 1.10.0, 1.13.0, 1.15.0 e 1.18.6 e i limiti della misura. Con la skill il testo è giudicato migliore in 18-22 confronti su 24. La fascia del grafico mostra il rumore del giudice, misurato su 48 confronti tra due testi di Claude senza skill: 39% anziché 50%.
- Prove automatiche del benchmark e del grafico (`tests/test_benchmark.py`), che non lanciano sessioni.

### Modificato

- `evals/esegui.py` può aprire una sessione senza plugin, che fa da termine di paragone.
- `CONTRIBUTING.md` spiega come aggiornare il benchmark.

## [1.18.6] - 2026-10-15

### Modificato

- **`fonti.md` aggiornato.** Tra i testi misurati entrano le lezioni e gli articoli su cui si fonda `scrivere-per-bambini.md` e le correzioni di un lettore madrelingua da cui vengono molte indicazioni di `descrivere-e-raccontare.md` e di `corrispondenza-formale.md`. Si aggiunge l'articolo di Lucisano e Piemontese sull'indice Gulpease. L'introduzione non elenca più solo cinque file, la sezione sulla scrittura professionale non ripete il manuale di Lesina e ha le voci nello stesso formato delle altre, e la *Grammatica della fantasia* è «già citata sopra», non «sotto».
- Il README, in italiano e in inglese, riporta le stesse fonti nuove nella tabella dei generi e in «Fonti e limiti».

## [1.18.5] - 2026-10-15

### Modificato

- Il totale delle parole lette e misurate diventa «più di cinque milioni» nel README e in `fonti.md`. La stima di «circa cinque milioni» era ferma alla 1.15.0, prima che si aggiungessero i venti romanzi della narrativa.

## [1.18.4] - 2026-10-15

### Modificato

- Il README, in italiano e in inglese, si apre con un banner (`.github/banner.png`) al posto dell'icona. La stessa immagine fa da anteprima della repo quando il link viene condiviso.

## [1.18.3] - 2026-10-15

### Rimosso

- **`.gitattributes`.** Conteneva `* text=auto eol=lf`, la regola che imponeva i fine riga Unix. Il catalogo dei plugin non apre un commit il cui `.gitattributes` contenga attributi che riscrivono il contenuto dei file (`text`, `eol`, `filter`, Git LFS, `export-ignore`, `export-subst`), e si fermava senza dire quale fosse la causa. I fine riga restano Unix: li tiene a posto la prova automatica, che li controlla nell'indice a ogni push.

### Modificato

- **`tests/test_pacchetto.py` controlla tutte le cause per cui il catalogo rifiuta un commit:** gli attributi che riscrivono i file, i nomi riservati su Windows e i nomi che differiscono solo per le maiuscole, il limite dei 256 KiB per file e dei 512 file, oltre ai file di servizio del sistema operativo, ai collegamenti simbolici, ai sottomoduli e ai fine riga già controllati.

## [1.18.2] - 2026-10-15

### Aggiunto

- **`tests/test_pacchetto.py`.** Controlla quello che entra nel commit, perché i cataloghi di plugin rifiutano un commit che contenga file di servizio del sistema operativo (`.DS_Store`, `Thumbs.db`, `desktop.ini`, `__MACOSX`, i doppioni `._*` di macOS), collegamenti simbolici, sottomoduli o file speciali, file troppo grandi e fine riga di Windows. Le prove girano a ogni push, su Linux e su Windows, e leggono l'indice: in locale segnalano il file prima che venga pubblicato.
- Nel `.gitignore`, i file di servizio che restavano fuori elenco: `desktop.ini`, `__MACOSX/`, `._*`, `.AppleDouble`, `.Spotlight-V100`, `.Trashes`, `$RECYCLE.BIN/`.

## [1.18.1] - 2026-10-15

### Modificato

- **README riscritto**, in italiano e in inglese. Si apre con il logo, una promessa breve e i badge (versione, test, licenza, agenti supportati, requisiti); l'installazione con un solo comando arriva subito dopo l'esempio della mail, e una tabella riassume i numeri dei testi misurati. Le frasi che suonavano tradotte o restavano senza verbo sono state riscritte.

## [1.18.0] - 2026-10-14

La skill spiega perché le sue regole funzionano su chi legge, e ha un metodo per trovare le idee e per convincere senza ingannare.

### Aggiunto

- **`references/mente-del-lettore.md`.** Come legge chi legge: il noto prima del nuovo e l'ultima parola che pesa di più, la fatica dei legami lasciati aperti tra soggetto e verbo, la fluidità che fa sembrare vero quello che si legge facilmente, la concretezza, la maledizione della conoscenza, la sorpresa che lascia riconoscere il noto, la curiosità, le storie. Riporta che cosa dicono decine di migliaia di prove di titoli alternativi (contano il dettaglio concreto e la persona con un nome, non contano la brevità e il «tu»), come lavora chi scrive bene, e in che cosa lo stile dei modelli differisce da quello umano secondo uno studio del 2025.
- **`references/persuasione.md`.** Le leve della persuasione con lo stato delle prove: la cornice, la ragione, la prova sociale, la scarsità, il dare prima di chiedere, la libertà di dire di no, il fatto preciso, il ritmo. Alcune delle più citate non hanno retto alle repliche, e il file lo dice. Una sezione elenca le forme che non si scrivono (urgenze e recensioni false, il rifiuto che colpevolizza, i costi nascosti, i primati non dimostrabili), con il riferimento al Codice del consumo.
- **`references/tecniche-creative.md`.** Come si trovano le idee per un claim, un nome, una campagna o un racconto: perché le prime sono di tutti, prima produrre e poi giudicare, i vincoli, il binomio fantastico e la bisociazione, l'ipotesi fantastica, la deformazione delle parole, gli esercizi di stile, quindici figure retoriche con esempi costruiti, le prove per scegliere e il modo di consegnare.
- In `SKILL.md`, la regola del noto prima del nuovo e due voci nuove, «Scrivere per convincere» e «Trovare un'idea».
- In `fonti.md`, la sezione «Come si legge e come si scrive», con gli studi usati.
- Due casi di prova, su una pagina di vendita che chiede urgenza e recensioni non fornite e su un payoff da trovare.

### Modificato

- `giochi-di-parole.md` e `titoli.md` rimandano alle prove sperimentali sulle storpiature e sui titoli.

## [1.17.0] - 2026-10-12

### Aggiunto

- **`references/giochi-di-parole.md`.** Il claim con un gioco di parole: la differenza tra il doppio senso e la storpiatura, che è quello che di solito si chiede per il lancio di un prodotto, i cinque meccanismi con cui il nome entra in un'altra parola, come si cercano incrociando le sillabe del nome con le parole del beneficio, le prove per scegliere, e la consegna in un elenco numerato con le tre proposte migliori. Nasce da una prova fatta con l'autore, in cui la skill aveva risposto con dei doppi sensi a una richiesta di storpiature.
- Un caso di prova su un claim di lancio.

## [1.16.1] - 2026-10-12

Nono lotto di confronti alla cieca, sui tre generi nuovi, contro la versione precedente: le schede prodotto sono state preferite tre volte su tre, gli annunci nessuna volta su tre, i racconti una su due. Nello stesso giro sono state votate le quattro pagine «Chi siamo» rimaste dall'ottavo lotto, tutte e quattro a favore della skill.

### Modificato

- **Gli annunci si scrivono a frasi intere**, in due o tre capoversi brevi, con una frase che dice a che cosa serve quello che si offre e un invito finale che può accogliere («ti aspettiamo»). L'elenco resta per quando i dati sono quattro o più. Il titolo porta il luogo o il nome di chi firma, e la consegna è nell'ordine titolo, testo, descrizione, pulsante. Negli annunci di ricerca un titolo può essere una frase con il suo verbo. L'esempio è stato riscritto.
- **Nelle schede prodotto la prosa descrive e l'elenco misura**: i dati tecnici stanno solo nell'elenco, e quello che la prosa ha già detto non vi torna. L'esempio è stato riscritto.
- Il controllo finale di `SKILL.md` nomina anche la riga che conta le parole del testo, comparsa in testa a un racconto.

## [1.16.0] - 2026-10-12

La narrativa realistica ha il suo riferimento.

### Aggiunto

- **`references/narrativa.md`.** Scena e riassunto, dialogo, attribuzione delle battute, punto di vista e pensieri, personaggi, inizi e finali di capitolo. Le misure vengono da venti romanzi e raccolte di novelle usciti tra il 1879 e il 1926: il dialogo occupa poco più di un quarto del testo, una battuta ha otto parole, metà delle battute ha un verbo del dire e una volta su tre quel verbo è «dire». Con una scena di esempio e la stessa scena come esce quando i personaggi si spiegano.
- In `fonti.md`, la sezione «Narrativa e stile» e altri titoli tra quelli sulla pubblicità.
- Un caso di prova su una scena realistica.
- In `annunci.md` e in `schede-prodotto.md`, la prova della frase che vale per qualunque prodotto, da un saggio di Annamaria Testa letto in rete.

## [1.15.0] - 2026-10-12

Due generi nuovi, tutti e due di vendita: la scheda di un prodotto e l'annuncio a pagamento.

### Aggiunto

- **`references/schede-prodotto.md`.** La pagina di un prodotto in un negozio online: le misure di 1.138 schede di dieci negozi italiani (ottanta parole in mediana, frasi di diciassette, quasi nessun esclamativo), come si compone il nome, la prima frase che dice che cosa è l'oggetto, la prosa e l'elenco dei dati, che cosa cambia quando le schede sono molte. Sapori, profumi, effetti, luoghi e tradizioni che la richiesta non dà non si scrivono.
- **`references/annunci.md`.** Le inserzioni sui social e sui motori di ricerca: le misure di 904 inserzioni di 732 inserzionisti (sessantotto parole in mediana, frasi di otto, emoji in sette casi su dieci), la prima riga, il corpo, il titolo sotto l'immagine e il pulsante, i limiti di caratteri degli annunci di ricerca. È un genere in cui le regole sul periodo si rovesciano, e la skill lo dice. Prezzi, sconti e urgenze sono solo quelli forniti.
- In `fonti.md`, la sezione «Pubblicità e vendita», con i manuali da cui vengono i principi ripresi e le norme delle piattaforme lette.
- Due casi di prova, uno per genere.

### Modificato

- **Il README comincia dall'esempio** e presenta i riferimenti genere per genere, ognuno con i testi su cui è stato misurato, al posto dell'elenco dei file. Vale anche per la versione inglese.

## [1.14.0] - 2026-10-10

### Modificato

- **Il «Chi siamo» di una piccola attività ha un modello scritto dall'autore**, ed è trattato come una pagina commerciale: sottotitolo, apertura piana con i nomi in grassetto, una frase di convinzione, che cosa si fa e per chi, un momento concreto, un invito finale. In tre lotti di confronti alla cieca era il solo genere in cui la skill non era mai stata preferita. Le parole calde («passione», «entusiasmo», «crediamo che») in questa pagina sono il registro del genere, purché stiano accanto a un fatto della richiesta; se la configurazione chiede un tono sobrio si tolgono.
- Il caso di prova sul «Chi siamo» non vieta più «passione».

## [1.13.1] - 2026-10-10

Settimo lotto di confronti alla cieca, sui tre generi rimasti indietro: tre preferenze per parte. Le due mail formali sono passate dalla parte della skill.

### Modificato

- **«Chi siamo»** comincia in modo piano, dal luogo, dall'anno e da chi ha cominciato. Niente superlativi, niente contrasti in apertura, nessun metodo attribuito all'attività che la richiesta non descriva. Il calore viene dal legare ogni fatto a quello che cambia per il cliente.
- **La pagina di un servizio** ha frasi di dieci o quindici parole e un tono familiare, con prezzo e durata nelle prime righe.
- **Le promesse al futuro**, come ha segnato l'autore in un testo della skill («ti mandiamo» per «ti manderemo»): la regola c'era già, ora è nel controllo finale di `SKILL.md` e lo script segnala anche «entro tre giorni ti mandiamo» e «ti ricontattiamo noi».

## [1.13.0] - 2026-10-10

Quinto e sesto lotto di confronti alla cieca, su generi diversi dalle hero: mail formale, «Chi siamo», post, guida, racconto, newsletter, articolo, traduzione. Nel quinto la skill è stata preferita due volte su otto, con un pari. Le modifiche di questa versione vengono da lì, e nel sesto, fatto dopo le prime due, le preferenze sono state due su sei con un pari.

### Modificato

- **La prima regola distingue i fatti dallo sviluppo.** I fatti su chi firma restano quelli della richiesta. Spiegare in che cosa consiste quello che la richiesta nomina, mettere i passaggi e le formule che il genere prevede e rispondere alle domande del lettore è invece dovuto: nei confronti i testi tenuti ai soli dati sono usciti corretti e magri, e hanno perso.
- **La narrativa ha le sue regole.** Capoversi brevi, frasi di una quindicina di parole, dettagli concreti inventati da chi scrive. La regola sui periodi lunghi non vale per un racconto, che prima usciva in un blocco solo.
- **Le comunicazioni formali** hanno sempre l'oggetto e una chiusura con disponibilità e ringraziamento, e uno studio non scrive «si comunica che». La lettera modello dello studio medico è stata corretta.
- **«Chi siamo»** in tre o quattro capoversi brevi, con tono caldo e una chiusura che si ricorda, senza il numero dei dipendenti.

### Aggiunto

- In `siti.md`, **la pagina che spiega un servizio**, con un modello scritto dall'autore: titolo rivolto al lettore, grassetto su quello che decide, invito finale.
- In `registri.md`, la chiusura di un post personale, che non passa di colpo dal ringraziamento all'invito commerciale.

## [1.12.0] - 2026-10-10

Due generi nuovi: la scrittura accademica e i testi che devono farsi trovare su un motore di ricerca.

### Aggiunto

- **`references/scrittura-accademica.md`.** Tesi, saggi e articoli di rivista: le misure di quarantacinque articoli usciti in nove riviste universitarie (frasi di una trentina di parole, il punto e virgola, quali connettivi), chi parla, che cosa fa un'introduzione, i due sistemi di citazione, le norme editoriali più diffuse, e la regola di non scrivere mai un riferimento che l'utente non ha fornito.
- **`references/testi-per-la-ricerca.md`.** Articoli e guide che devono farsi trovare: le misure di titoli, descrizioni e titoletti su sessantuno pagine di tredici siti italiani, la risposta nel primo capoverso, la frase cercata scritta in italiano corretto.
- Nel README, la sezione «Su che cosa si regge», e una descrizione nuova del plugin.

## [1.11.1] - 2026-10-10

Tre correzioni venute dalla lettura dei casi di prova, eseguiti due volte ciascuno.

### Corretto

- **I comandi del plugin non vengono più scelti dal modello al posto della skill.** Nella 1.11.0 una richiesta di revisione poteva far partire il comando `rivedi` senza caricare le regole della skill, e il testo usciva con le lineette lunghe e con «Ecco il testo rivisto». Ora i tre comandi partono solo quando li chiama l'utente, e come prima cosa caricano la skill.
- **Il testo sta nella risposta.** Quando il testo veniva scritto in un file per passarlo allo script, la risposta poteva contenere solo le note. La terza regola ora lo dice, insieme al fatto che le note non si scrivono se la richiesta chiede solo il testo.
- **Una sola configurazione.** Se nel progetto c'è il file di configurazione, quello personale non viene più letto.

### Aggiunto

- In fondo a `SKILL.md`, un controllo di quattro righe da fare sulla risposta prima di inviarla.
- Tre casi di prova in cui la richiesta chiede solo il testo: un articolo da appunti, una pagina «Chi siamo» e la newsletter di un negozio, con i controlli sulle circostanze aggiunte e sulle note non richieste.

## [1.11.0] - 2026-10-10

La voce di un autore si può misurare, il plugin ha tre comandi, e lo script ha le sue prove automatiche.

### Aggiunto

- **`controlla.py --voce`.** Dati i testi di un autore, stampa una scheda misurata: persona di chi scrive e del lettore, passo delle frasi e dei capoversi, domande, punteggiatura, virgolette, legami preferiti e assenti, parole che tornano. Con `--confronta bozza.md` elenca le misure in cui una bozza si allontana da quella voce, e con `--strict` esce con codice 1 se ce ne sono.
- **Tre comandi del plugin:** `rivedi`, `voce` e `configura`, per rivedere un testo, ricavare una scheda di stile e compilare la configurazione di tono e pubblico.
- **Prove automatiche.** Trentaquattro prove per lo script e per l'installatore, eseguite a ogni push su Linux e su Windows. Verificano anche l'intestazione di `SKILL.md`, i rimandi ai riferimenti e l'allineamento delle versioni.
- In `imparare-una-voce.md`, la sezione su quando e come misurare.

### Corretto

- L'installatore non copia più i file compilati di Python che possono trovarsi nella cartella dello script.

## [1.10.3] - 2026-10-09

### Modificato

- L'installatore per npx è passato da `bin/` a `installer/`. La directory dei plugin non rende disponibile su Cowork e sulle app di Claude un plugin che ha una cartella `bin/` alla radice. I comandi `npx` non cambiano.

## [1.10.2] - 2026-10-09

### Aggiunto

- L'icona per la scheda nella directory dei plugin, nella cartella del manifest: le virgolette basse, verde e rossa su fondo chiaro.

## [1.10.1] - 2026-10-09

### Corretto

- **La descrizione in testa a `SKILL.md` è tra virgolette.** Conteneva «persone: articoli», e i due punti seguiti da uno spazio rendono non valido lo YAML per chi lo legge in modo rigoroso. Claude Code la accettava lo stesso, mentre il comando `npx skills add` di skills.sh rispondeva «No skills found», e la directory dei plugin di Anthropic blocca le skill la cui intestazione non si legge.

### Aggiunto

- Nei due README, l'installazione con `npx skills add micheledalsanto/italian-master`.

## [1.10.0] - 2026-10-09

Lo studio dei tempi verbali su ventidue libri di generi diversi, e il README anche in inglese.

### Aggiunto

- **`references/tempi-verbali.md`.** Come usano i tempi un giallo, due romanzi d'avventura, un romanzo d'appendice, romanzi e novelle, due commedie, un reportage, diari e memorie, una storia letteraria, una biografia, un manuale di buone maniere e un carteggio: circa due milioni e mezzo di parole scaricate da Liber Liber, di cui 770.000 analizzate verbo per verbo. Il file dà il tempo di base di ogni genere, la distinzione tra primo piano e sfondo, il trapassato per l'antefatto, il condizionale passato per il futuro nel passato, i pensieri dei personaggi, la durata con «da», i quattro casi in cui il presente entra in un racconto al passato, e una tabella degli errori tipici del testo generato o tradotto.
- In `SKILL.md`, il capoverso «Dai a ogni fatto il suo tempo», la riga nella tabella dei riferimenti e il rimando dalla narrativa e dalla traduzione.
- Un caso di prova, `traduzione-scena-al-passato`: una scena in inglese che richiede trapassato, imperfetto semplice, «da tre anni», condizionale passato e passato prossimo nella battuta. Passa due volte su due.
- `README.en.md`, la versione inglese completa del README. Sostituisce il riassunto in fondo al README italiano.

### Note

- Nelle due prove la skill ha tradotto con i tempi giusti senza aprire il nuovo riferimento, perché per un passo breve le è bastato il capoverso di `SKILL.md`. Il caso quindi controlla il risultato e non verifica che il riferimento venga letto.
- I libri sono tutti usciti tra il 1870 e il 1926. Per l'uso di oggi il file rimanda alle misure già fatte sui giornali e sui racconti contemporanei.

## [1.9.3] - 2026-10-09

### Aggiunto

- In testa al README, le etichette con versione, licenza, stelle, lingua, agenti e requisiti. Versione e licenza sono lette dalla repo e si aggiornano da sole.

## [1.9.2] - 2026-10-09

Il README riletto con la skill e con `controlla.py`.

### Corretto

- **La richiesta dell'esempio «Prima e dopo» contiene i dati che il testo usa.** Diceva solo che lo studio chiude due settimane ad agosto, mentre la mail scritta con la skill riporta le date, la scadenza del 31 luglio e il contatto per le urgenze: letto così, l'esempio contraddiceva la regola di non aggiungere fatti.
- L'uscita di esempio di `controlla.py` riporta i conteggi che lo script dà oggi.

### Modificato

- L'elenco dei file viene dopo l'installazione e l'uso, e la riga di `siti.md` nomina claim e hero section.
- Il README dice che la skill non aggiunge fatti a quelli ricevuti e che lo script non li controlla. Il riassunto in inglese nomina l'installazione con npx e la configurazione.

## [1.9.1] - 2026-10-09

### Corretto

- **Le prove non dipendono più dalla configurazione di chi le lancia.** La skill legge la configurazione personale dalla home, e quindi i casi di prova davano risultati diversi a seconda di chi eseguiva lo script. Ora `evals/esegui.py` mette in ogni cartella di prova una configurazione di progetto che la esclude, tranne nei casi che ne portano una propria.

## [1.9.0] - 2026-10-09

La sezione sulle hero e sui claim riscritta dopo il parere di un secondo lettore, che su alcuni punti dice il contrario dell'autore.

### Modificato

- **Regole e gusto sono separati.** Dove i due lettori sono d'accordo la sezione dà una regola. Dove la pensano in modo opposto dice che è una scelta di chi firma. Le parole calde nel titolo («al tuo fianco», «il partner ideale») e il «tu» rivolto al cliente non sono più indicati come il registro giusto: la skill non li aggiunge di sua iniziativa e li usa quando la configurazione o la richiesta li chiedono.
- **Il «tu» nel titolo non si usa su argomenti delicati**: salute, psicologia, questioni legali. «Psicoterapia per la tua ansia» era uscito dalla regola della 1.8.0.

### Aggiunto

- Cinque precisazioni del secondo lettore: il testo non promette più di quello che la richiesta dice («la compila e la invia da solo», «scelto per te»), l'articolo dice quanti ce ne sono («il nido di Bologna» è l'unico della città), le formule a doppio senso si sciolgono («pratiche a nostro carico»), nel sottotitolo va una cosa per frase, e il nome del prodotto tiene il suo genere.
- Nel modello di configurazione, un esempio di eccezione per titoli e claim.

## [1.8.2] - 2026-10-09

Quarto lotto di confronti alla cieca, valutato da un secondo lettore: otto claim e hero section, 1.8.1 contro 1.6.1. Quattro preferenze per parte.

### Corretto

- **«Più di» vale solo per i dati approssimati.** La regola della 1.8.0 («più di», non «circa») ha fatto scrivere «oltre 600 impianti» dove la richiesta diceva 600, e il secondo lettore lo ha segnato come un dato non rispettato. Ora la sezione sulle hero dice che un dato esatto resta esatto.

## [1.8.1] - 2026-10-09

Terzo lotto di confronti alla cieca: otto claim e hero section su attività nuove, 1.8.0 contro 1.7.1. La versione nuova è stata preferita due volte, quella precedente quattro, e in due coppie nessuna delle due.

### Aggiunto

- In `siti.md`, tre precisazioni dette dall'autore nei voti: i numeri che descrivono l'azienda dall'interno (dipendenti, persone per classe) non vanno nella hero, perché a chi legge interessa il servizio; nel titolo niente che restringa, come un orario o un limite, che stanno nella descrizione; il verbo dice che cosa si fa con la cosa («vieni a provarla», di una sala pesi, e non «a vederla»).

### Limiti noti

- **Le regole ricavate dai voti non hanno ancora migliorato i risultati in modo misurabile.** Nei due lotti in cui una versione nuova è stata confrontata con quella precedente, sedici coppie in tutto, la nuova è stata preferita due volte e la precedente otto. Con un'esecuzione per caso può essere in parte caso, ma di certo non c'è la prova che la sezione sulle hero abbia fatto scrivere hero migliori.

## [1.8.0] - 2026-10-09

Seconda versione corretta sui voti dell'autore: otto coppie di claim e di hero section, 1.7.0 contro 1.6.1. La versione nuova non è stata preferita in nessuna coppia, quella precedente in quattro, e in tre nessuna delle due andava bene.

### Aggiunto

- In `siti.md`, la sezione **«Claim e hero section»**, ricavata dai voti e dalle riscritture dell'autore. Il titolo parla al cliente e dice che cosa trova, con il «tu» dentro, e i dati dell'attività stanno nel sottotitolo. Le parole calde del genere («il partner ideale», «al tuo fianco», «passione») sono ammesse nel titolo e nel claim se sotto c'è una riga di fatti. «Più di» al posto di «circa». Non tutti i fatti forniti vanno usati. Un claim deve avere una logica, e quello secco funziona quando il vantaggio è reale. Con quattro riscritture dell'autore come modelli.

### Modificato

- La regola «il fatto al posto della lode» resta per il corpo delle pagine e per i «Chi siamo», e non vale più per il titolo della hero e per i claim. Nelle prove produceva titoli che erano l'anagrafe dell'attività («Sei persone, a Padova, dal 2017»).

## [1.7.1] - 2026-10-09

### Corretto

- **Con i fine riga di Windows la skill non si caricava.** Chi clonava la repo su Windows con la conversione automatica dei fine riga otteneva un `SKILL.md` che Claude Code caricava come plugin senza registrarne la skill. Un file `.gitattributes` ora fissa i fine riga Unix su tutte le piattaforme. L'installazione con npx non era toccata dal problema.

### Aggiunto

- In `evals/esegui.py`, l'opzione `--casi`, per eseguire un file di casi diverso da `evals.json`.

## [1.7.0] - 2026-10-09

Prima versione corretta sui voti dell'autore: otto coppie di testi confrontate alla cieca, con la skill e senza. La skill è stata preferita quattro volte, ha perso due volte e ha pareggiato due.

### Modificato

- **Le liste dei segnali valgono secondo il genere.** In un testo commerciale o in un post social il contrasto «non è solo X, ma Y», i due punti che portano alla parola chiave, una triade di qualità e qualche punto esclamativo sono forme normali, e toglierle tutte lascia un testo senza tono. Restano segnali in un articolo, in un saggio, in una guida, in una lettera. Nelle riscritture dell'autore queste forme ci sono, e la skill era più severa di lui.
- **Nei post della pagina di un'azienda il calore resta.** Il post tradotto e ripulito ha perso due volte su due contro quello non ripulito, perché «non ha tono». La regola della 1.3.1, che sostituiva le formule di entusiasmo con la notizia «detta con un tono più basso», è tolta: si rendono con quelle che un'azienda italiana userebbe. `registri.md` ha la versione scritta dall'autore.

### Aggiunto

- **Il futuro per le promesse**: «scrivici, ti risponderemo», non «ti rispondiamo» o «ti diciamo come». In `grammatica.md`, nella rilettura finale e nello script. Corretti anche un esempio di `newsletter.md` e una riga di `calchi.md` che facevano il contrario.
- **Il confronto con gli altri** tra le strutture da evitare: «a differenza di molti, noi…».
- In `descrivere-e-raccontare.md`, tre accostamenti corretti dall'autore: «i nostri 25 remoti», «trovarsi il cambiamento addosso», «controllare ogni ora».

### Limiti noti

- Sull'articolo scritto da appunti i due testi sono stati giudicati pari, ma quelli senza skill contenevano una citazione inventata e una durata sbagliata. I confronti alla cieca misurano come suona un testo e non vedono i fatti inventati, che restano affidati ai controlli automatici.

## [1.6.1] - 2026-10-09

### Aggiunto

- In `evals/esegui.py`: l'opzione `--plugin`, per provare un'altra copia della skill e confrontare due versioni sugli stessi casi, e `--mancanti`, che riprende un giro interrotto eseguendo solo i casi senza risposta.

### Corretto

- L'esecutore si accorge quando il piano ha raggiunto il limite di utilizzo. Prima salvava l'avviso del limite come se fosse la risposta e continuava a lanciare sessioni: ora si ferma, segna quelle esecuzioni come non eseguite e dice come riprendere.

## [1.6.0] - 2026-10-08

### Aggiunto

- **La skill si installa anche in Codex**, e negli altri agenti che leggono le Agent Skills dalla cartella `.agents/skills`. L'installatore ha tre opzioni nuove: `--codex` (in `~/.agents/skills`, o in `./.agents/skills` con `--project`), `--tutti` (Claude Code e Codex insieme) e `--claude`, che resta il comportamento predefinito. Valgono anche per `rimuovi`, `configura` e `dove`.
- `agents/openai.yaml`, con il nome e la descrizione breve che Codex mostra nell'elenco delle skill.

### Modificato

- **Niente nella skill dipende più da un agente.** La configurazione di tono e pubblico si cerca nella cartella `.claude/` oppure `.agents/`, del progetto o della home. `SKILL.md` e i riferimenti non nominano comandi di un agente in particolare, e il README dice «l'agente» dove diceva «Claude».
- In `CONTRIBUTING.md`, il criterio corrispondente per chi contribuisce.

### Limiti noti

- L'installazione è stata provata copiando la skill in una cartella `.agents/skills` e verificando la struttura sulla documentazione di Codex. I casi di prova girano ancora solo con Claude Code: la qualità dei testi prodotti dalla skill dentro Codex non è stata misurata.

## [1.5.4] - 2026-10-08

### Modificato

- Nello stesso esempio il nome della disciplina è quello che usa l'autore, «UI design e UX».

## [1.5.3] - 2026-10-08

### Modificato

- In `descrivere-e-raccontare.md`, la correzione di «Le interfacce sono arrivate nel 2017» è quella dell'autore: il mestiere si nomina con il nome della disciplina («mi occupo anche di UI design e UX») e l'oggetto viene dopo, a precisare. La versione di prima, «progetto interfacce», era chiara e non era il modo in cui un designer parla del proprio lavoro.

## [1.5.2] - 2026-10-08

### Aggiunto

- In `descrivere-e-raccontare.md`, **le cose che arrivano da sole**: «Le interfacce sono arrivate nel 2017», in una presentazione di sé, non dice che cosa ha fatto chi scrive. La segnalazione viene da una frase finita sul sito dell'autore della skill. Lo script la segnala tra le cose da guardare.

## [1.5.1] - 2026-10-08

`grammatica.md` e `punteggiatura-tipografia.md` riletti sulle risposte della consulenza della Crusca e sulle pagine di Treccani.

### Modificato

- **Quattro regole erano più rigide della norma**, e avrebbero fatto correggere forme che non sono errori: «mia mamma» e «mio papà» (comuni fuori dalla Toscana, dove vale «la mia mamma»), il partitivo dopo una preposizione («con degli amici», sconsigliato ma ammesso), «anche se» con il congiuntivo quando introduce un'ipotesi («anche se piovesse»), e il condizionale dopo «se», che è corretto in più casi della sola interrogativa indiretta.
- **La lineetta lunga.** `punteggiatura-tipografia.md` diceva che in italiano non si usa. La norma distingue solo il trattino dalla lineetta, e alcuni editori usano quella lunga, con gli spazi, per incisi e dialoghi. Quello che in italiano non esiste è la lineetta lunga attaccata alle parole e messa a ogni pausa. Nei testi scritti dalla skill la regola pratica non cambia.
- Il punto fermo dopo le virgolette è la norma prevalente, e l'uso di alcuni editori di metterlo dentro non si corregge.

### Aggiunto

- In `grammatica.md`: l'accordo con il lei rivolto a un uomo («lei è stato gentile», ma «l'ho vista ieri»), l'articolo davanti alle cifre («l'8 marzo», «l'11», «l'80%»), «ce l'ho» e «gliel'ho», «sia… sia» e «sia… che», i verbi di moto usati con un oggetto («scendi il cane»), i saluti scritti uniti e alcune locuzioni che si scrivono staccate.
- In `controlla.py`: «c'è l'ho» e l'articolo non eliso davanti a 8, 11 e 80.
- In `fonti.md`, le voci consultate per la revisione.

## [1.5.0] - 2026-10-08

### Aggiunto

- **`newsletter.md`**: come sono fatte tredici newsletter italiane d'autore e di redazione (136 numeri, circa trecentomila parole). Copre il titolo e il sottotitolo, i quattro modi di cominciare un numero, la persona, il corpo con le rubriche fisse, il blocco di chiusura, e una sezione su come le stesse forme si applicano alla newsletter di un negozio o di uno studio, con i difetti dei numeri generati.
- In `registri.md`, una nota sui **canali di enti e aziende**, da tredici canali pubblici di messaggistica: metà scrive testo piano, metà mette un'emoji in quasi ogni post.

### Modificato

- **L'emoji a inizio riga non è più indicata come sempre sbagliata**: in cinque canali su tredici è l'uso normale. Si guarda che cosa fa il canale.
- In `titoli.md`, la frase sugli oggetti delle newsletter d'autore ha ora le misure.

### Limiti noti

- Le newsletter di negozi, studi e piccole aziende non hanno archivi pubblici da leggere in serie: la sezione che le riguarda applica le forme osservate nelle altre.
- I post di LinkedIn e di Instagram richiedono l'accesso e non sono stati letti. Le indicazioni su quelle piattaforme restano quelle di prima, non misurate.

## [1.4.0] - 2026-10-08

### Aggiunto

- **`microcopy.md`**: i testi delle interfacce. Parte dalle stringhe di otto applicazioni a codice aperto, tre nate in italiano e cinque tradotte (circa quindicimila stringhe e centomila parole), e da due guide di stile pubbliche. Copre la persona, i pulsanti, i messaggi di errore, le conferme, gli stati vuoti, la punteggiatura, il lessico su cui le applicazioni sono d'accordo e i calchi che nelle interfacce vere non compaiono, con un esempio di riscrittura.
- Un caso di prova sui testi di una schermata, che passa in due esecuzioni su due.

### Modificato

- **Il tu anche nelle interfacce dei servizi pubblici.** `registri.md` indicava il lei per banche, sanità e pubblica amministrazione. Nelle otto applicazioni lette il lei non compare, comprese le tre dei servizi pubblici, e le linee guida per i servizi digitali della pubblica amministrazione chiedono la seconda persona. Il lei resta nelle lettere e nei documenti.
- In `calchi.md`, le alternative a «Sei sicuro di voler eliminare?» e a «Ops! Qualcosa è andato storto» sono quelle che le applicazioni italiane usano.
- «Assicurati di» nelle istruzioni di un'interfaccia non è più indicato come calco: si trova in sei applicazioni su otto, dove c'è una condizione da verificare.

## [1.3.1] - 2026-10-08

### Aggiunto

- In `SKILL.md`, **tre regole in testa alla pagina**: nel testo entrano solo i fatti forniti, prima di scrivere si apre il riferimento del genere, si consegna il testo con poche righe sotto. Sono le indicazioni che nelle prove si perdevano più spesso quando stavano in mezzo alle altre.
- **Il commento al fatto** tra i segnali dello slop gonfio: la frase che dopo ogni dato ne spiega il significato («segno che in tanti ci tenevano», «una cifra che racconta da sola…»), e che compare quando c'è una lunghezza da raggiungere e i fatti sono finiti. È descritto in `ai-slop.md`, e `descrivere-e-raccontare.md` dice che cosa fare quando i fatti non bastano per la misura richiesta.
- In `slop-asciutto.md`, il primo passo per uscirne: **separare i fatti dalle sentenze** prima di unire le frasi, perché una sentenza fusa in un periodo continua a non dire niente.
- In `calchi.md`, le formule di entusiasmo e di congedo dei post tradotti: «non potevamo essere più contenti», «restate con noi», «siamo entusiasti di annunciare».
- In `controlla.py`, la categoria «Commento al fatto», i tre calchi qui sopra e la riga di annuncio («Ecco il testo riscritto:»).
- In `evals/esegui.py`, l'opzione `--ripeti`, che esegue lo stesso caso più volte e dice quante volte passa.

### Modificato

- **Chi scrive dice «io» oppure «noi»**, e non passa dall'uno all'altro nella stessa lettera.
- **Date, ore, prezzi e misure sempre in cifre**: nelle prove uscivano «centoventi euro» e «dalle nove all'una».
- Lo script si lancia sulla risposta intera, note comprese.

### Limiti noti

- Le prove sono fatte con Sonnet, un'esecuzione per caso o tre per i casi più difficili, e lo stesso caso passa in un'esecuzione e fallisce in quella dopo. Con la 1.3.0 passano i controlli automatici otto o nove casi su tredici, e con questa versione il numero non è cresciuto in modo misurabile. Della 1.2.0 non c'è una misura pulita, perché il primo giro è stato eseguito dentro la repo e le sessioni di prova ne leggevano la memoria.
- Negli articoli scritti da appunti il commento ai fatti è sparito e il testo esce più corto della misura richiesta, dichiarandolo, in tre esecuzioni su tre. Restano due difetti che le modifiche di questa versione non hanno tolto: la lineetta lunga nelle note per l'utente, in circa metà delle esecuzioni, e qualche circostanza inventata negli stessi articoli, più piccola di prima ma presente in quasi tutte.

## [1.3.0] - 2026-10-08

### Aggiunto

- **`evals/esegui.py`**: esegue i casi di prova, ciascuno in una sessione nuova di Claude Code con la skill caricata dalla repo, e valuta le risposte. Controlla se la skill si è attivata, quali riferimenti ha aperto, le segnalazioni di `controlla.py` e i controlli dichiarati in ogni caso (che cosa deve esserci, che cosa non deve esserci, le misure del passo). Le risposte restano in `evals/risultati/`, perché i controlli automatici dicono se un testo è sbagliato e non se è buono.
- **Sette casi di prova nuovi**, che coprono le parti aggiunte nella 1.2.0: l'avviso ai clienti chiesto alla buona, la spiegazione per una bambina, l'attacco di un racconto fantastico, la pagina di un'agenzia, la configurazione del progetto, la riscrittura di un testo a frasette, la guida per chi non è del mestiere. I casi sono ora tredici, e tutti hanno i loro controlli.
- In `SKILL.md`, la sezione **«Come si consegna»**. Nelle prove quasi tutte le risposte cominciavano con «Ecco la mail» o «Ecco il testo», e le note per l'utente avevano le lineette lunghe e le etichette in grassetto che la skill toglie dai testi. Ora il testo viene per primo, e le righe che lo accompagnano seguono le stesse regole.

### Modificato

- **«Non inventare» comprende le circostanze.** Nelle prove i numeri venivano rispettati, ma tra un fatto e l'altro comparivano dettagli che nessuno aveva fornito: come si era svolto un lavoro, chi aveva promosso una raccolta, entro quando pagare una fattura. `SKILL.md` e `descrivere-e-raccontare.md` ora li nominano, dicono che un dato si può ricavare da quelli forniti se il conto torna, e che il dato indispensabile che manca diventa un segnaposto segnalato. `corrispondenza-formale.md` lo ripete per le scadenze.
- **Nelle revisioni resta la persona dell'originale.** Un testo che dava del tu non passa al lei se nessuno lo chiede. E una sentenza dello slop asciutto allungata in un periodo resta una sentenza: al suo posto vanno i fatti forniti dall'utente.
- La descrizione della skill nomina le correzioni di bozze di poche righe, per le quali nelle prove non si attivava.

## [1.2.0] - 2026-10-08

### Aggiunto

- **`tono-accogliente.md`**: come accompagnare lettori non esperti. Parte dal confronto tra dodici siti italiani di guide, divulgazione e servizi e un sito di divulgazione generato, che dà del tu una volta ogni mille parole contro le sette-diciannove dei primi. Copre l'attacco dalla situazione del lettore, la voce di chi spiega, le domande anticipate, i paragoni con le cose di casa, il termine tecnico dopo la spiegazione, i titoli che si direbbero a voce e gli eccessi da evitare.
- In `descrivere-e-raccontare.md`, i titoli calcati dall'inglese.
- **Dieci libri di saggistica letti su Liber Liber** (Gobetti, Croce, Panzini, Mantegazza, Savinio, Brancati, circa 425.000 parole), che con i siti delle agenzie portano il campione a quasi un milione di parole. In `modelli.md` ci sono tre pagine nuove: il ritratto di una persona (Gobetti), la spiegazione di un'idea (Croce), il diario di chi divaga (Panzini). In `periodo.md` e in `connettivi.md` ci sono le misure della prosa saggistica.
- In `controlla.py`, due controlli nuovi: la fila di frasi che cominciano con un verbo in «-iamo» e le formule «risultati concreti e misurabili» e «ciò che conta davvero».
- **Tono e pubblico li decide chi usa la skill.** Un file `italian-master.md`, nella cartella `.claude/` del progetto o in quella personale, dice chi legge, quanto ne sa, quale tono usare (formale, cordiale, accogliente, giornalistico, tecnico, commerciale) e come rivolgersi al lettore. La skill lo legge prima di scrivere. Il modello si crea con `npx italian-master configura`, e il nuovo riferimento `tono-e-pubblico.md` descrive i sei toni con lo stesso avviso scritto in ciascuno.
- **`narrativa-fantastica.md`**: fantasy, fiaba e fantastico quotidiano. Parte da ventisei racconti italiani contemporanei e da quattro raccolte di fiabe e novelle (Capuana, Perodi, Boito), e copre le misure del racconto, gli attacchi, il mondo mostrato dalle cose, i nomi, il dialogo, i tempi, con quattro attacchi di esempio e gli stampi da evitare.
- **`scrivere-per-bambini.md`**: come si scrive per chi ha tra i sei e gli undici anni. Le regole sul periodo si rovesciano (una frase, un'idea), e il file dà le misure ricavate da tre lezioni per un bambino di otto anni, le indicazioni su parole, spiegazioni e voce, lo stesso capoverso scritto per due età e un esempio intero. «Bambini» entra tra i pubblici della configurazione.
- In `controlla.py`, l'indice di leggibilità Gulpease.
- **`corrispondenza-formale.md`**: avvisi, lettere e comunicazioni a clienti, fornitori, pazienti e utenti. Distingue il formale sobrio da quello gonfio e da quello tolto, descrive la struttura di una comunicazione, dà le formule per funzione e sei lettere modello (chiusura, cambio di sede, listino, sollecito, reclamo, nuovi orari).
- In `controlla.py`, l'opzione `--bambini`.
- **`agenzie-digitali.md`**: come scrivono dodici agenzie digitali e di marketing italiane, estratte a caso e lette nelle pagine di presentazione, nei casi studio e nel blog (circa 78.000 parole). Copre la fila di frasi in «-iamo», le parole che promettono concretezza, i difetti dei casi studio, i due tipi di articolo dei blog, i titoli e l'inglese del mestiere, con un esempio di riscrittura.

### Modificato

- **Il registro formale non è più trattato come un difetto.** Nelle comunicazioni a clienti, fornitori e utenti le formule di cortesia e forme come «al fine di» sono indicate come normali, e il difetto da evitare è gonfiarle. Cambiano `registri.md`, `sintassi-stile.md`, `ai-slop.md` e il suggerimento dello script.
- **Nuovo esempio di riscrittura**: una mail di chiusura estiva al posto della presentazione del bar, nel README, in `ai-slop.md` e in `slop-asciutto.md`.
- **«AI slop» al posto di «sbobba artificiale».** La skill usa ora il termine originale in tutti i file. Di conseguenza `sbobba.md` è diventato `ai-slop.md` e `sbobba-asciutta.md` è diventato `slop-asciutto.md`: chi aveva un link ai vecchi nomi deve aggiornarlo.
- **Due segnali ridimensionati.** «Soltanto» e il numero basso di «che» non bastano da soli: Gobetti usa il primo quasi quanto i testi generati e ha pochi «che» in frasi di trenta parole. `connettivi.md` e `impronte.md` ora lo dicono.

## [1.1.0] - 2026-10-07

### Aggiunto

- **Installazione con npx.** `npx github:micheledalsanto/italian-master` copia la skill nella cartella delle skill di Claude Code (`~/.claude/skills`, oppure `.claude/skills` del progetto con `--project`), la aggiorna se c'è già e la toglie con `rimuovi`. Lo script non ha dipendenze e non sovrascrive una cartella che non riconosce come questa skill, a meno di `--force`.
- `package.json`, con i metadati per un'eventuale pubblicazione su npm.

## [1.0.0] - 2026-10-07

Prima versione pubblica.

### Che cosa contiene

- **`SKILL.md`**: i principi per scrivere in italiano naturale, tre liste di segnali da rileggere (slop gonfio, slop asciutto, impronte grammaticali) e il metodo per scrivere da zero, rivedere, correggere le bozze, titolare, tradurre e imparare una voce.
- **Diciotto riferimenti**, che Claude apre solo quando servono:
  - sulla frase e sul testo: `periodo.md`, `connettivi.md`, `sintassi-stile.md`, `attacchi-e-chiusure.md`, `descrivere-e-raccontare.md`
  - sui difetti della scrittura generata: `ai-slop.md`, `slop-asciutto.md`, `impronte.md`, `calchi.md`
  - sulla norma: `grammatica.md`, `punteggiatura-tipografia.md`
  - sui generi: `registri.md`, `siti.md`, `titoli.md`, `modi-di-dire.md`
  - sui modelli e sul metodo: `modelli.md`, `imparare-una-voce.md`, `fonti.md`
- **`scripts/controlla.py`**: uno script senza dipendenze che segnala formule, errori di ortografia e segnali tipografici, e misura il passo delle frasi e alcune impronte grammaticali confrontandoli con quelli dei giornali.
- **Sei casi di prova** in `evals/evals.json`.
- **Manifest del plugin e del marketplace** per l'installazione in Claude Code.

### Su che cosa si basa

- Circa mezzo milione di parole lette e contate: 86 articoli di otto testate italiane online, le *Lettere dal carcere* di Gramsci e opere d'autore di pubblico dominio (Pavese, Svevo, Pirandello, Verga, Serao, Deledda, Tozzi, De Amicis, Vamba, Collodi, Artusi).
- Dieci siti di aziende ed enti italiani di settori diversi, estratti a caso da un elenco di venti settori.
- Un campione di testi generati, usato per il confronto.
- Le indicazioni dell'Accademia della Crusca e di Treccani per la norma, e la tradizione della scrittura chiara (Calvino, Eco, Serianni, Sabatini, Castellani Pollidori, Carrada) per lo stile.
- Le correzioni di un lettore madrelingua ai testi prodotti durante lo sviluppo.

### Le scelte principali, e che cosa è cambiato durante lo sviluppo

- **Periodi al posto delle frasette.** La prima stesura raccomandava una prosa breve e «asciutta», secondo i manuali di scrittura inglesi. Il confronto con i giornali ha mostrato che la prosa italiana da leggere ha frasi di venti o trenta parole, e la skill ora insegna a costruirle.
- **Due tipi di AI slop.** Oltre a quello gonfio, la skill descrive lo stile a frasi corte, due punti a effetto e sentenze finali che un modello produce quando gli si chiede di evitare il primo.
- **Meno divieti.** Molte forme indicate all'inizio come segnali di scrittura artificiale («sempre più», il passivo, i gerundi, gli avverbi in -mente, i possessivi) nei giornali sono comuni. Sono state tolte dalle liste e raccolte tra i falsi allarmi.
- **Misure per genere.** I controlli su connettivi e relative valgono per articoli e saggi, e non per le pagine di un sito, dove i connettivi quasi non compaiono.
- **Il gergo di mestiere resta.** I termini che chi fa un lavoro dice in inglese non vengono tradotti quando il testo è rivolto a chi quel lavoro lo conosce.
- **Descrivere e raccontare.** Un riferimento dedicato alla scrittura da zero: coerenza dei tempi verbali, grado di precisione adatto al genere, accostamenti di parole che esistono davvero, frasi che si capiscono da sole.

### Che cosa non contiene

- Nessuna frase presa da giornali o siti, che non sono nominati. Gli esempi di quel tipo sono scritti apposta, con fatti inventati.
- Le sole citazioni testuali sono brevi passi di opere uscite prima del 1930.

### Limiti noti

- È italiano d'Italia, e non copre le varietà regionali se non per cenni.
- Il campione di testi generati è piccolo (circa 16.600 parole, da due fonti), quindi le misure che lo riguardano valgono come indizio.
- Lo script segnala indizi e non giudica: un testo senza segnalazioni può essere mediocre.
- I casi di prova sono scritti ma non ancora eseguiti in modo sistematico con e senza la skill.

[1.1.0]: https://github.com/micheledalsanto/italian-master/releases/tag/v1.1.0
[1.0.0]: https://github.com/micheledalsanto/italian-master/releases/tag/v1.0.0
