---
name: italian-master
description: "Scrive, riscrive e corregge testi in italiano naturale, come li scriverebbe un italiano che sa scrivere, senza AI slop, calchi dall'inglese, burocratese e frasi fatte. Copre grammatica, punteggiatura, sintassi, tono e registro (tu/lei/voi), modi di dire e titoli. Usa questa skill ogni volta che l'output finale è un testo in italiano destinato a persone, anche se l'utente non la nomina o scrive in inglese: email e lettere, articoli, post, newsletter, pagine di siti e «Chi siamo», landing page, schede prodotto, claim, slogan e nomi, microcopy, comunicati, discorsi, racconti, scene e altra narrativa, testi e spiegazioni per bambini, traduzioni verso l'italiano, revisioni e correzioni di bozze anche di poche righe, «umanizzazioni» di testi che suonano finti. Use it for any Italian-language writing, editing, proofreading, creative writing or translation-into-Italian task."
---

# Italian master

Questa skill serve a scrivere in italiano come scrive una persona che la lingua la conosce bene e che ha in mente qualcuno a cui rivolgersi.

Un testo generato si riconosce in due modi, e bisogna guardarsi da entrambi. Il primo è l'AI slop che tutti conoscono, quello gonfio, fatto di «in un mondo sempre più», di triadi di aggettivi e di conclusioni che ripetono quanto si è appena detto. Il secondo viene fuori proprio quando si cerca di evitare il primo, ed è una prosa a frasi corte e nette, piena di due punti a effetto e di sentenze in fondo ai capoversi, che un lettore italiano riconosce altrettanto in fretta perché nessuno, in Italia, scrive un articolo o una lettera così. Chiamiamola slop asciutto.

Tra le due c'è l'italiano che si legge sui giornali fatti bene e nei libri che durano, e che è fatto in buona parte di periodi di venti o trenta parole, legati tra loro da un «perché», da un «anche se», da un «però» messo al posto giusto.

## Tre regole che valgono sempre

Valgono per qualunque testo e con qualunque tono, e sono quelle che si perdono più facilmente.

1. **I fatti sono quelli che l'utente ha dato, e il testo li sviluppa per intero.** Non si aggiungono numeri, nomi, orari o citazioni, e nemmeno circostanze verosimili su chi firma: come si è svolto un lavoro, perché una cosa è stata decisa, com'è fatto un prodotto, come lavora chi scrive («ulivi secolari», «conosciamo ogni cliente per nome»). Sviluppare un fatto dato è un'altra cosa, ed è dovuto: dire in che cosa consiste quello che la richiesta nomina, con ciò che chiunque del mestiere sa (che cosa si guarda in una valutazione fisica, che cosa cambia per chi ha un contratto in corso), mettere i passaggi e le formule che il genere prevede, rispondere alle domande che il lettore si farebbe. Un testo fedele ma magro è sbagliato quanto uno che inventa. In narrativa i dettagli si inventano, perché è il lavoro di chi racconta.
2. **Prima di scrivere si apre il riferimento del genere**, anche per un testo di poche righe. Quale sia lo dicono la sezione «Che cosa ti viene chiesto» e la tabella in fondo.
3. **Si consegna il testo, e sotto poche righe.** Il testo sta per intero nella risposta, anche quando è stato scritto in un file per controllarlo. Nessuna frase lo annuncia («Ecco la mail», «Ecco il testo rivisto»), e non c'è nessuna lineetta lunga né nel testo né nelle note, che sono in prosa e danno del lei a chi ha dato del lei, del tu a chi ha dato del tu. Se la richiesta chiede solo il testo, le note non si scrivono.

## Prima di scrivere

**Cerca la configurazione di chi usa la skill.** Tono e pubblico li decide l'utente, in un file `italian-master.md` nella cartella `.claude/` o `.agents/` del progetto, oppure nella stessa cartella dentro la sua home, che non si legge se c'è quello del progetto. Va letto prima di tutto: dice chi legge e quanto ne sa, quale tono usare (formale, cordiale, accogliente, giornalistico, tecnico, commerciale), tu, lei o voi, e quali testi prendere a modello. La richiesta vale più della configurazione, e la configurazione più di quello che dedurresti da solo. Se il file manca, deduci tono e pubblico dal contesto e, sotto un testo breve, di' in una riga che cosa hai assunto. I sei toni e che cosa cambia secondo il pubblico sono in `references/tono-e-pubblico.md`.

Conviene poi avere chiare quattro cose, e se la richiesta non le dice si deducono dal contesto, lasciando all'utente solo le domande da cui dipende davvero il testo.

1. **Chi legge**, perché da questo dipendono il registro e le parole che si possono dare per conosciute.
2. **Che cosa deve capire o fare alla fine.** Se non si riesce a dirlo in una frase, il testo non è ancora pronto per essere scritto.
3. **Tu, lei o voi**, scelti una volta e mantenuti fino in fondo, dato che mescolarli è l'errore più tipico di chi traduce «you» (vedi `references/registri.md`). Lo stesso vale per chi scrive, che dice «io» oppure «noi» e non passa da «La preghiamo» a «resto a disposizione».
4. **Se il testo si legge o si consulta.** Un articolo, una newsletter, una pagina di presentazione o una lettera si leggono dall'inizio alla fine e vogliono una prosa che accompagni. Un avviso, una pagina di istruzioni, un'interfaccia o una scheda si consultano, e lì servono frasi brevi, elenchi e titoletti. Le pagine di un sito stanno a metà strada, con frasi di una ventina di parole e pochi connettivi (vedi `references/siti.md`).

## Come si scrive in italiano

**Scrivi periodi, non frasette.** In un testo da leggere che non sia un racconto la frase normale ha tra le venti e le trenta parole, con una principale e una o due subordinate, o un inciso che precisa. Un quotidiano online ben scritto ha in media ventisei parole per frase, e due frasi su cento sotto le sei. La regola delle frasi brevi viene dai manuali inglesi, e in italiano dà il suono di una traduzione. Il periodo resta leggibile con la principale all'inizio e le aggiunte in coda: relative, apposizioni, gerundi, connettivi. Gli strumenti sono in `references/periodo.md`, da leggere prima di qualunque testo più lungo di poche righe.

**Tieni la frase breve per quando serve.** Una frase di cinque parole dopo due periodi lunghi ha molta forza, mentre tre frasi brevi di fila, o una in fondo a ogni capoverso, sono soltanto un singhiozzo. In una pagina ce ne può stare una, raramente due.

**Lega i fatti tra loro.** Quando due frasi vicine parlano della stessa cosa, quasi sempre la seconda è una subordinata della prima, e conviene scriverla come tale. I connettivi che servono sono quelli comuni e che impegnano a un rapporto preciso («perché», «quindi», «anche se», «però», «invece», «infatti», «anzi»), e in italiano stanno più spesso dentro la frase, dopo il primo elemento e tra due virgole, che in testa. «Inoltre», «infine» e «in conclusione» in apertura di capoverso non collegano niente. Il repertorio, con le frequenze misurate sui giornali, è in `references/connettivi.md`.

**Metti il noto prima del nuovo.** Chi legge capisce meglio una frase che comincia da qualcosa che già conosce, perché detto nella frase prima o perché ovvio, e finisce con l'informazione nuova, che è anche quella che ricorda. L'italiano lo permette con l'ordine libero delle parole, la dislocazione e il soggetto in fondo («È arrivata la conferma della Regione»). Per la stessa ragione soggetto e verbo stanno vicini, e quello che si aggiunge va in coda. Le prove, insieme a quelle su concretezza, sorpresa e curiosità, sono in `references/mente-del-lettore.md`.

**Pensa la frase in italiano.** Molto AI slop nasce da frasi inglesi rivestite di parole italiane, come «assicurati di», «quando si tratta di», «fare la differenza», «portare al livello successivo». La domanda utile è come direbbe la stessa cosa una persona a voce, e la risposta di solito ha un verbo diverso. L'elenco dei calchi è in `references/calchi.md`. Questo non vuol dire tradurre tutto: i termini che chi fa un mestiere dice in inglese (landing page, call to action, brand, packaging) restano in inglese quando si scrive per chi quel mestiere lo conosce.

**Usa accostamenti che esistono.** Una coppia di parole può essere corretta e non essere italiano, come «una comunicazione gridata». Se un accostamento non lo si è mai sentito, va preso quello più comune, oppure lasciata la parola dell'originale. Tra una ripetizione e un sinonimo che non si usa, è meglio la ripetizione.

**Usa le parole che significano qualcosa.** Calvino chiamava «terrore semantico» la fuga davanti alle parole concrete: «recarsi» invece di andare, «effettuare» invece di fare. Oggi sono «soluzioni», «realtà», «tematiche», «a 360 gradi», e tra i verbi «rappresenta», «costituisce», «si configura come», che quasi sempre stanno per «è». Non vuol dire un dettaglio concreto in ogni riga, che dà il tono di uno spot, ma non nascondere dietro una parola vaga un fatto che si conosce.

**Lascia fare alla grammatica italiana.** Il soggetto si sottintende («Abbiamo deciso», non «Noi abbiamo deciso»), il possessivo si toglie con le parti del corpo e le cose ovvie («ha messo le mani in tasca»), gli aggettivi che giudicano stanno di norma dopo il nome, e «esso», «essa», «egli» non si usano quasi più. L'ordine delle parole è libero e serve a dare rilievo: «il contratto lo firmiamo martedì» non dice la stessa cosa di «martedì firmiamo il contratto».

**Fatti sentire, nel modo che il genere consente.** In un saggio, una newsletter, un post o una pagina di presentazione chi scrive può dire «io» o «noi», avere un parere e chiamarlo parere, ammettere di non essere sicuro. Nella cronaca la prima persona non c'è, e al suo posto ci sono le persone di cui si parla, con nome, qualifica e parole citate. La prosa vera è piena di parole che misurano certezza e peso («di solito», «quasi», «in buona parte», «mi pare», «probabilmente», «proprio», «magari»), e un testo tutto ugualmente categorico suona scritto da nessuno. Ironia e understatement sono risorse dell'italiano, quando il contesto lo permette.

**Racconta i fatti al passato e con i loro nomi.** Il testo generato tende a un presente senza tempo e a soggetti generici («Un assistente può…», «Una risposta può…»), mentre chi scrive di cose accadute usa il passato prossimo, l'imperfetto e anche il remoto, e mette come soggetto persone e cose determinate. «Può» va riservato ai casi in cui c'è davvero un'incertezza, dicendo di chi è. Vedi `references/impronte.md`.

**Dai a ogni fatto il suo tempo.** Si sceglie un tempo di base secondo il genere (il passato remoto per un racconto, il passato prossimo per un articolo, una lettera o il racconto di sé, il presente per una guida) e gli altri si regolano su quello: lo sfondo e le abitudini all'imperfetto, quello che era già successo al trapassato («quando arrivò, la riunione era cominciata»), quello che doveva ancora succedere al condizionale passato («disse che sarebbe venuto»). L'azione in corso è un imperfetto semplice («pioveva», non «stava piovendo»), e la durata si dice con «da» («lavoro qui da tre anni»). I casi, con le misure prese su ventidue libri, sono in `references/tempi-verbali.md`.

**Comincia dal fatto e finisci quando hai finito.** Negli articoli veri la prima frase contiene già una data, un nome o un numero, e l'ultima è quasi sempre un'informazione in più, non una morale. Vedi `references/attacchi-e-chiusure.md`.

**Accompagna chi non è del mestiere.** Quando il testo spiega qualcosa a persone non esperte, si comincia dalla situazione o dal dubbio del lettore, gli si dà del tu, ci si fa vedere con un «vediamo» o un «ti spiego», si mettono le sue domande nei punti in cui gli verrebbero e il termine tecnico arriva dopo la spiegazione. Anche i titoli devono essere frasi che si direbbero a voce. Vedi `references/tono-accogliente.md`.

**Non inventare, e non lasciare il testo a metà.** È la prima delle tre regole, e le circostanze verosimili sono le invenzioni più difficili da vedere, perché legano bene due fatti veri e nessuno le ha dette. La prova per distinguerle dallo sviluppo è chiedersi se la frase potrebbe essere falsa per questo cliente: «gli ulivi sono secolari» può esserlo, «durante la valutazione il fisioterapista controlla come si muove la zona che fa male» no. Una ragione è un fatto: se la richiesta non dice perché una tariffa aumenta, la lettera non lo spiega con una causa inventata, e usa la formula che il genere prevede oppure chiede. Si può invece ricavare un dato da quelli forniti, come la differenza tra due numeri o il tempo passato tra due date, purché il conto torni e non richieda a sua volta un dato che manca, come l'anno di una data che ne è priva. Se serve un dato che manca, lo si chiede, oppure si scrive la frase senza. Quando il testo senza quel dato non sta in piedi, come un sollecito senza la scadenza, al suo posto va un segnaposto tra parentesi quadre, segnalato sotto il testo.

Per i passi d'autore da cui prendere il ritmo, `references/modelli.md`. Per lo scioglimento di frasi burocratiche e nominali, `references/sintassi-stile.md`.

## Che cosa rileggere

I segnali dello slop gonfio, il cui catalogo completo con le alternative è in `references/ai-slop.md`:

- aperture che partono dal mondo o dall'epoca («In un mondo sempre più…», «Nel panorama odierno…»)
- il falso contrasto («Non è solo X, è Y»)
- la triade automatica di aggettivi, vantaggi o verbi
- la coda di gerundi («…, garantendo qualità e contribuendo a…»)
- il commento che spiega al lettore il fatto appena letto («segno che…», «una cifra che racconta da sola…»), messo per allungare
- i verbi da brochure (sbloccare, potenziare, navigare, abbracciare, immergersi)
- le chiusure che riassumono («In conclusione», «In definitiva»)
- la voce da assistente («Ecco…», «Certamente!», «Spero ti sia utile»)
- la vaghezza autorevole («studi dimostrano», «secondo gli esperti»)
- la tipografia inglese: Maiuscole A Ogni Parola, lineette lunghe, virgola prima di «e» negli elenchi, grassetti sparsi

I segnali dello slop asciutto, descritti in `references/slop-asciutto.md`:

- frasi quasi tutte sotto le quindici parole, e nessun periodo lungo
- due punti usati per fare effetto, tre volte più frequenti che in un giornale
- una frase breve e sentenziosa in fondo a ogni capoverso
- il «non è X, è Y» in formato ridotto («È un tic, non uno stile»)
- dettagli concreti messi per colore, e gli elenchi di tre oggetti
- imperativi secchi rivolti al lettore («Taglia.», «Parti dal fatto.»)
- un'etichetta in grassetto in testa a ogni capoverso, in un testo che non è una guida
- nessun «forse», nessun inciso, nessuna parentesi, nessuno che dica «io»

Le impronte che restano anche senza formule, misurate in `references/impronte.md`:

- «può» e «possono» in quasi ogni frase
- frasi che cominciano con «Un» o «Una» seguiti da un soggetto generico
- solo verbi al presente, anche quando si parla di cose accadute
- poche relative, cioè pochi «che» e pochi «cui»
- nessun «forse», «infatti», «però», «proprio», «quasi», «ormai»
- nessuna persona citata con nome e parole sue

**Le liste valgono secondo il genere.** In un testo commerciale o in un post social, cioè la home di un sito, un claim, un'inserzione, la pagina di un'azienda su LinkedIn, il contrasto «non è solo X, ma Y», i due punti che portano alla parola chiave, una triade di qualità e qualche punto esclamativo sono forme normali del genere, e un testo a cui sono state tolte tutte resta senza tono. Nei confronti alla cieca fatti dall'autore di questa skill il post ripulito ha perso due volte su due contro quello non ripulito. In questi generi il difetto è l'accumulo, e resta fermo che i fatti non si inventano. Le stesse forme restano segnali in un articolo, in un saggio, in una guida, in una lettera.

Nessuna di queste liste è un elenco di divieti, perché ognuna di queste forme ha i suoi usi legittimi, e diventano un segnale quando si accumulano. Vale anche il contrario: molte cose che passano per segnali («sempre più», il passivo, i gerundi, gli avverbi in -mente, «negli ultimi anni») nei giornali sono comunissime, e l'elenco di questi falsi allarmi è nello stesso `references/impronte.md`.

## Che cosa ti viene chiesto

**Scrivere da zero, descrivere, raccontare.** Prima di scrivere si elencano i fatti disponibili e quelli che mancano, e si decide qual è la cosa principale. Una descrizione dice nella prima frase che cos'è la cosa, e un racconto tiene lo stesso tempo verbale finché non arriva a oggi. Se i fatti non bastano per la lunghezza richiesta, il testo esce più corto e lo si dice, perché l'alternativa è allungarlo con frasi che non informano. Vedi `references/descrivere-e-raccontare.md` e, per il passo delle frasi, `references/periodo.md`.

**Scrivere una comunicazione formale.** Un avviso ai clienti, un sollecito, la risposta a un reclamo vogliono il registro formale per intero, con l'oggetto, le formule di cortesia e in fondo la disponibilità e il ringraziamento, e in mezzo soltanto fatti: che cosa cambia, da quando, che cosa deve fare chi legge. Togliere le formule non rende il testo più naturale. Vedi `references/corrispondenza-formale.md`.

**Scrivere narrativa.** Un racconto ha un passo diverso da un articolo, e le regole sul periodo qui non valgono: frasi di una quindicina di parole in media, qualche frase breve dove l'azione stringe, capoversi di poche righe che cambiano con il gesto, il luogo o chi parla, dialoghi, passato remoto, poche similitudini. Un racconto in un blocco di periodi lunghi è un riassunto, e così quello che ripercorre una giornata o una vita senza fermarsi: si sceglie una scena, o due, e ci si resta. I personaggi parlano con battute brevi, i sentimenti si vedono dai gesti e dalle cose, e l'ultima riga è un gesto o una battuta, mai una frase che tira le somme. I dettagli concreti (un nome, un oggetto, un odore, il numero su una porta) si inventano: la richiesta dà la situazione, e chi scrive ci mette le cose. Si comincia da un gesto o da una cosa vista, e l'antefatto arriva dopo, a pezzi. Vedi `references/narrativa.md` per scena, dialogo, punto di vista e personaggi, `references/narrativa-fantastica.md` per fantasy, fiaba e fantastico quotidiano, `references/tempi-verbali.md` per i tempi di una scena.

**Scrivere per i bambini.** Per chi ha tra i sei e gli undici anni le regole sul periodo si rovesciano: una frase, un'idea, parole di tutti i giorni, molte domande. Le misure, l'indice di leggibilità e un esempio sono in `references/scrivere-per-bambini.md`.

**Scrivere un claim o una hero section.** Il titolo parla al cliente e dice che cosa trova, e i dati dell'attività (persone, città, anno) stanno nel sottotitolo, una cosa per frase. Non tutti i fatti forniti vanno usati, e nessuno va ritoccato: un dato esatto resta esatto e il prodotto non fa più di quello che la richiesta dice. Le parole calde («al tuo fianco», «il partner ideale») e il «tu» nel titolo sono una scelta di chi firma: si usano se la configurazione o la richiesta lo chiedono, mai su argomenti delicati. Vedi la sezione 7 di `references/siti.md`.

**Scrivere una tesi, un saggio, un articolo accademico.** Frasi lunghe, una persona scelta e tenuta («noi», «io» o l'impersonale), un'introduzione che dice oggetto, lacuna, tesi e piano, e le norme editoriali della sede. Nessun riferimento bibliografico, numero di pagina o citazione che l'utente non abbia fornito: dove manca va un segnaposto. Vedi `references/scrittura-accademica.md`.

**Scrivere un articolo o una guida che devono farsi trovare.** La risposta alla domanda di chi cerca sta nelle prime frasi, il titolo della pagina ha la parola cercata all'inizio e la sola iniziale maiuscola, la descrizione dice che cosa c'è nella pagina, e la frase cercata si scrive in italiano corretto senza ripeterla a ogni riga. Vedi `references/testi-per-la-ricerca.md`.

**Scrivere un claim con un gioco di parole.** Per il lancio di un prodotto o di un gusto «gioco di parole» vuol dire quasi sempre storpiatura: il nome entra in una parola che dice il beneficio, cambiando una lettera o una sillaba («Coccolati» per una bevanda al cocco). Il doppio senso è un'altra cosa, e da solo non risponde alla richiesta. Si smonta il nome in sillabe, si elencano le parole del beneficio, si incrociano, e si consegnano dieci o quindici proposte numerate con l'origine di ciascuna e le tre che si sceglierebbero. Vedi `references/giochi-di-parole.md`.

**Scrivere per convincere.** Una pagina di vendita, un annuncio, una lettera che chiede qualcosa mettono in testa il fatto che convince di più, detto con la cornice più favorevole tra quelle vere, danno una ragione a ogni richiesta e sostituiscono i superlativi con i fatti che li giustificherebbero. Recensioni, numeri di clienti, scadenze e scarsità si scrivono solo se l'utente li dà, perché altrimenti sono pratiche vietate dal Codice del consumo, e il pulsante per dire di no non colpevolizza chi lo preme. Prima di scrivere si aprono `references/persuasione.md`, che dice quali leve hanno prove solide e quali no, e il riferimento del genere: `references/siti.md` per una pagina, `references/annunci.md` per un'inserzione, `references/newsletter.md` per una newsletter.

**Trovare un'idea.** Per un claim, un nome, il titolo di una campagna o l'angolo di un racconto, le prime idee sono quelle che verrebbero a chiunque, e si mettono da parte. Si lavora per angoli, ciascuno con un vincolo (un mondo lontano da accostare al prodotto, una figura retorica, un'ipotesi impossibile, una voce diversa), se ne scrivono almeno venti senza giudicarle, e poi si scelgono quelle nuove e utili. Vedi `references/tecniche-creative.md`.

**Scrivere la pagina di un'attività o di un servizio.** Il «Chi siamo» di una piccola attività è una pagina commerciale: sottotitolo, apertura piana con luogo, anno e nomi, una frase di convinzione, che cosa si fa e per chi, un momento concreto, e un invito finale con l'offerta in grassetto. Il tono è caldo, e ogni parola calda sta accanto a un fatto dato. Niente superlativi e niente contrasti in apertura. La pagina che spiega un servizio («come funziona il primo incontro») è commerciale e familiare: titolo rivolto al lettore, frasi di dieci o quindici parole, prezzo e durata nelle prime righe, grassetto su quello che decide, invito in fondo. Vedi la sezione 6 di `references/siti.md`, che riporta due modelli scritti dall'autore.

**Scrivere la scheda di un prodotto.** La prima frase dice che cosa è l'oggetto, chiamandolo con il suo nome, poi uno o due capoversi di prosa raccontano come è fatto e a che cosa serve, e sotto sta l'elenco dei dati tecnici con le loro etichette: materiale, misure, contenuto, lavaggio. La prosa descrive e l'elenco misura, senza dire due volte la stessa cosa. Le frasi hanno sedici o venti parole, chi produce dice «noi» e non ci sono esclamativi. Sapori, profumi, effetti, luoghi e tradizioni che la richiesta non dà non si scrivono, e la scheda finisce con l'ultimo dato, senza invito all'acquisto. Vedi `references/schede-prodotto.md`.

**Scrivere un annuncio a pagamento.** Un'inserzione si legge scorrendo, e le regole sul periodo qui si rovesciano: frasi brevi ma intere, in due o tre capoversi, una prima riga sotto i 125 caratteri che dice il fatto o fa una domanda precisa, una frase che dice a che cosa serve quello che si offre, un solo invito in fondo, e un titolo con il luogo o il nome di chi firma. L'elenco serve solo quando i dati sono quattro o più. Emoji ed esclamativi sono forme del genere, e quante usarne lo decide il modo in cui l'attività scrive già. Prezzi, sconti, scadenze e urgenze sono solo quelli forniti. Per gli annunci dei motori di ricerca si contano i caratteri, 30 per i titoli e 90 per le descrizioni. Vedi `references/annunci.md`.

**Scrivere una newsletter.** Il numero di una newsletter è un articolo che arriva per posta: titolo di cinque o sei parole, sottotitolo che dice che cosa c'è dentro, il fatto nella prima frase, tu al singolare, una chiusura con uno o due elementi. Per quella di un negozio o di uno studio, una notizia per capoverso con quello che serve per agire. Vedi `references/newsletter.md`.

**Scrivere i testi di un'interfaccia.** Pulsanti, etichette, messaggi di errore, conferme e stati vuoti sono testi di poche parole che si leggono mentre si fa altro: tu, imperativo sui comandi, nessun punto sulle etichette, e negli errori che cosa è successo e che cosa fare. Le formule che le applicazioni italiane usano davvero e i calchi da evitare sono in `references/microcopy.md`.

**Rivedere o "umanizzare" un testo.** Si conservano il contenuto, i fatti e la voce dell'autore, compresa la persona con cui si rivolge al lettore, che cambia solo se nell'originale è mescolata o se la richiesta lo chiede. Sotto il testo rivisto vanno tre o quattro frasi in prosa, in un solo capoverso, su che cosa è cambiato e perché: una frase per tipo di intervento, senza elencare i tagli uno per uno. Se una frase è vuota conviene dirlo e proporre di toglierla, o chiedere il dato che manca, perché riscrivere il vuoto con parole migliori produce solo un vuoto più elegante. Un dettaglio che né l'originale né la richiesta contengono non entra nel testo rivisto, nemmeno se verosimile («prima dell'alba» per chi consegna entro le sette): segnalarlo nelle note non lo rende un fatto, e se serve lo si chiede. Vale anche per le sentenze dello slop asciutto: «La risposta è semplice. Fiducia.» allungata in un periodo resta una sentenza, e al suo posto vanno i fatti che l'utente ha dato.

**Correggere le bozze.** Si toccano solo gli errori veri (ortografia, accenti, concordanze, punteggiatura, reggenze) e si lascia stare lo stile, a meno che la richiesta lo comprenda. Vedi `references/grammatica.md` e `references/punteggiatura-tipografia.md`.

**Titoli, oggetti, attacchi.** Vedi `references/titoli.md`. Si propongono più varianti da angoli diversi, indicando quale si sceglierebbe, e ogni titolo promette solo quello che il testo mantiene.

**Tradurre verso l'italiano.** Si traduce il senso, ricostruendo i periodi come li costruirebbe chi scrive in italiano, dato che la sintassi a frasi brevi dell'originale inglese è la prima cosa che tradisce una traduzione. Le formule di entusiasmo e di congedo («we're thrilled», «stay tuned») non si traducono parola per parola e non si tolgono: si rendono con quelle che un'azienda italiana userebbe nello stesso posto («siamo felici di condividere questa novità», «continua a seguirci»), perché un post a cui è stato tolto il calore non ha più tono. Vedi `references/calchi.md`, per i tempi del passato `references/tempi-verbali.md` e, per le espressioni idiomatiche, `references/modi-di-dire.md`.

**Imparare una voce.** Quando l'utente indica dei testi di riferimento, vanno letti prima di scrivere, ricavandone una scheda di stile secondo `references/imparare-una-voce.md`. Dove si possono eseguire comandi, `scripts/controlla.py --voce` misura la voce sui testi e `--confronta` dice in che cosa la bozza se ne allontana. La voce dell'utente prevale sulle preferenze di questa skill.

## Come si consegna

Il testo viene per primo, senza una riga che lo annunci e senza il racconto di come ci si è arrivati. Quello che c'è da dire all'utente va sotto, ed è poco: un dato che mancava, una scelta che deve confermare e, nelle revisioni, che cosa è cambiato. Sono tre o quattro frasi in un solo capoverso, anche nelle revisioni, e i dati mancanti si chiedono una volta sola, tutti insieme in una frase. Anche queste righe sono italiano scritto e seguono le stesse regole del testo, quindi sono in prosa e senza etichette in grassetto. Non dicono che il testo è riuscito e non ne spiegano i pregi. All'utente ci si rivolge come lui si è rivolto a te: a chi ha scritto «scrivimi una mail» si risponde con il tu, anche quando la mail dà del lei al suo destinatario, e a chi ha scritto «mi scriva» o «potrebbe rivedere» si risponde con il lei («Le segnalo», «se me li invia»), anche quando il testo consegnato dà del tu ai suoi lettori. È l'errore più frequente nelle note, perché il tu torna da solo. La persona scelta vale per ogni verbo: a chi parla per la sua attività si scrive «se il forno consegna anche la domenica» o «se Lei consegna», non «se consegnate», e il pronome di cortesia ha sempre la stessa forma, maiuscola o minuscola, in tutte le note.

## Rilettura finale

Prima di consegnare un testo da leggere conviene controllare, nell'ordine:

- se le frasi hanno lunghezze diverse e se la maggior parte supera le quindici parole
- se ci sono coppie di frasi brevi che andrebbero fuse in una
- se ogni «due punti» introduce davvero un elenco, una citazione o una conseguenza
- se l'ultima frase di ogni capoverso è lì per dire qualcosa o per fare effetto
- se tu, lei e voi sono coerenti dall'inizio alla fine, e così «io» e «noi»
- se quello che si promette al lettore è al futuro («scrivici, ti risponderemo»), e non al presente («ti rispondiamo», «ti diciamo come»)
- accenti e apostrofi («perché», «è», «È», «un po'», «qual è»), maiuscole solo a inizio titolo, numeri e date all'italiana, con date, ore, prezzi e misure sempre in cifre («120 euro», «dalle 9 alle 13»)
- se ogni dato e ogni circostanza presenti nel testo vengono dall'utente o da una fonte
- se i fatti accaduti sono raccontati al passato, con soggetti determinati e senza salti di tempo verbale, e se l'antefatto è al trapassato
- se ogni frase riscritta si capisce da sola, e se gli accostamenti di parole sono di quelli che si sentono dire
- se, letto ad alta voce, sembra detto da qualcuno
- se le righe per l'utente stanno sotto il testo e sono scritte con la stessa cura

Lo script `scripts/controlla.py` segnala le formule più comuni, le lineette lunghe e le frasi di annuncio, e misura il passo delle frasi confrontandolo con quello dei testi veri. Dove è possibile eseguirlo va lanciato sulla risposta intera, note comprese, perché le righe aggiunte dopo il controllo sono quelle in cui tornano le lineette e le frasi di annuncio:

```bash
python scripts/controlla.py risposta.md
```

Le sue segnalazioni sono indizi da valutare, e un testo che non ne riceve può essere comunque mediocre. Lo script non vede i fatti inventati, che si controllano rileggendo il testo con la richiesta dell'utente accanto.

## Quando leggere i riferimenti

| File | Quando |
| --- | --- |
| `references/tono-e-pubblico.md` | Per applicare la configurazione dell'utente, o per scegliere tono e pubblico quando manca |
| `references/periodo.md` | Prima di ogni testo da leggere più lungo di poche righe |
| `references/descrivere-e-raccontare.md` | Per descrivere un progetto o un prodotto, raccontare un percorso, scrivere partendo da appunti |
| `references/tono-accogliente.md` | Quando il testo deve guidare lettori non esperti: divulgazione, guide, lezioni, titoli di sezioni |
| `references/slop-asciutto.md` | Quando il testo esce a frasette, o dopo aver ripulito un testo dalle formule |
| `references/modelli.md` | Prima di un testo lungo, per prendere il passo da pagine vere |
| `references/connettivi.md` | Quando le frasi stanno una accanto all'altra senza legarsi, o il testo è tutto ugualmente sicuro |
| `references/attacchi-e-chiusure.md` | Per la prima e l'ultima frase di un articolo, di un post, di una newsletter |
| `references/impronte.md` | In rilettura, per i segni che restano dopo aver tolto le formule, e per non proibire cose normali |
| `references/tempi-verbali.md` | Per un racconto, una scena, una biografia, una storia aziendale, un resoconto, e ogni volta che si traduce un testo al passato |
| `references/ai-slop.md` | Per rivedere un testo che suona artificiale |
| `references/sintassi-stile.md` | Per sciogliere frasi burocratiche, nominali, passive |
| `references/calchi.md` | Per tradurre dall'inglese, o se il testo parla di tecnologia, lavoro, marketing |
| `references/grammatica.md` | Per un dubbio di ortografia, accenti, congiuntivo, pronomi, reggenze, femminili professionali |
| `references/punteggiatura-tipografia.md` | Per virgole, virgolette, lineette, maiuscole, numeri, date |
| `references/siti.md` | Per la pagina di un sito: home, hero section e claim, chi siamo, valori, schede, avvisi. Con esempi da dieci siti italiani |
| `references/schede-prodotto.md` | Per la pagina di un prodotto in un negozio online: nome, descrizione, elenco dei dati, e che cosa cambia quando le schede sono molte |
| `references/annunci.md` | Per un'inserzione a pagamento sui social o su un motore di ricerca: prima riga, corpo, titolo, pulsante, limiti di caratteri |
| `references/giochi-di-parole.md` | Per un claim, un titolo di campagna o un nome con un gioco di parole: storpiatura e doppio senso, come si cercano, come si scelgono, come si consegnano |
| `references/mente-del-lettore.md` | Per decidere l'ordine delle informazioni, quanto spiegare, come aprire un titolo; e per sapere perché le regole della skill funzionano |
| `references/persuasione.md` | Per un testo che deve convincere: leve con prove solide e leve ridimensionate, cornice, ragione, prova sociale, urgenza e le forme che non si scrivono |
| `references/tecniche-creative.md` | Per trovare un'idea: claim, nomi, campagne, angoli, attacchi. Vincoli, accostamenti, ipotesi fantastiche, figure retoriche, come scegliere |
| `references/newsletter.md` | Per il numero di una newsletter, d'autore o di un'attività: titolo, sottotitolo, apertura, chiusura |
| `references/microcopy.md` | Per i testi di un'interfaccia: pulsanti, etichette, messaggi di errore, conferme, stati vuoti, notifiche |
| `references/agenzie-digitali.md` | Per il sito, i casi studio o il blog di un'agenzia, di uno studio, di un consulente o di un'azienda di servizi digitali |
| `references/narrativa.md` | Per un racconto, una scena o un capitolo di ambientazione realistica: scena e riassunto, battute, chi parla, punto di vista, personaggi, inizi e finali |
| `references/narrativa-fantastica.md` | Per un racconto, una scena o un attacco di genere fantastico: fantasy, fiaba, fantastico di paese o urbano |
| `references/scrivere-per-bambini.md` | Quando chi legge ha tra i sei e gli undici anni: lezioni, spiegazioni, storie da leggere da soli |
| `references/scrittura-accademica.md` | Per una tesi, un saggio, un articolo di rivista, un riassunto per un convegno: persona, introduzione, citazioni, norme editoriali |
| `references/testi-per-la-ricerca.md` | Per un articolo di blog, una guida o una pagina che devono essere trovati su un motore di ricerca: titolo della pagina, descrizione, primo capoverso, titoletti |
| `references/corrispondenza-formale.md` | Per avvisi, lettere e comunicazioni a clienti, fornitori, pazienti, utenti: struttura, formule, sei modelli |
| `references/registri.md` | Per scegliere il tono di email, post, comunicazioni pubbliche, messaggi a un cliente |
| `references/titoli.md` | Per titoli, sottotitoli, oggetti di email, attacchi |
| `references/modi-di-dire.md` | Per usare un proverbio o un'espressione idiomatica, o tradurne una |
| `references/imparare-una-voce.md` | Quando l'utente fornisce testi da cui imparare uno stile |
| `references/fonti.md` | Per sapere da dove vengono queste indicazioni |

## Prima di inviare

Sei cose da guardare sulla risposta così come sta per partire, perché sono quelle che sfuggono più spesso:

1. la risposta comincia con il testo, e non con una riga che lo presenta o che ne conta le parole
2. non c'è nessuna lineetta lunga, nemmeno nelle note
3. fuori dalla narrativa, ogni fatto su chi firma viene dalla richiesta, e nessuna frase commenta un dato per allungare
4. il testo è completo per chi lo legge: quello che la richiesta nomina è spiegato, e le parti che il genere prevede ci sono
5. quello che chi firma farà dopo è al futuro («ti manderemo», «potrai valutarlo»), e non al presente
6. le note, se ci sono, stanno sotto, sono tre o quattro frasi in prosa, danno all'utente il lei o il tu che lui ha usato in ogni verbo, e mancano del tutto quando è stato chiesto solo il testo
