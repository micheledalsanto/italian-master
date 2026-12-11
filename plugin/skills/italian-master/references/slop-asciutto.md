# Lo slop asciutto

Un modello a cui si chiede di evitare le formule della scrittura artificiale non comincia a scrivere come una persona: passa a un secondo stile, altrettanto riconoscibile. Frasi corte e nette, due punti a effetto, un dettaglio concreto per riga, una sentenza in fondo a ogni capoverso. Ha l'aria della prosa «pulita» dei manuali americani e del copywriting minimalista, e un lettore italiano la fiuta, perché nessuno in Italia scrive così un articolo o una lettera.

Molti esempi vengono dalla prima versione di questa skill e dai testi che aveva prodotto.

## Indice

1. I segnali
2. Perché succede
3. Come uscirne
4. Un esempio

## 1. I segnali

**Frasette in fila.** Soggetto, verbo, complemento, punto, per tutto il testo: una dozzina di parole per frase contro le ventisei di un giornale, e quasi nessuna oltre le trenta (`periodo.md`).

> Lo studio chiude l'11 agosto. Riapre il 25. Per le urgenze c'è Paola.

**I due punti a effetto.** Creano una piccola attesa prima della seconda metà della frase, dove basterebbe una virgola o un «perché»: sette o otto ogni mille parole nei giornali, venticinque nella prosa asciutta.

> Il criterio non è abbassare il registro: è scegliere la parola più precisa.

**La sentenza a fine capoverso.** Ogni paragrafo si chiude con una frase breve che suona come una massima e che si potrebbe ricamare su un cuscino.

> «Andare» non è meno elegante di «recarsi»: è solo più onesto.
>
> Un buon finale è spesso solo il punto in cui hai smesso di avere cose da dire.

**La negazione che corregge, in formato ridotto.** Il «non è X, è Y» dello slop classico sopravvive accorciato, e spesso proprio nella sentenza finale.

> Non è un errore, è un modo di legare.
>
> È un tic, non uno stile.

**Il dettaglio concreto di fabbrica.** Un orario, un indirizzo, un ingrediente, una cifra tonda, perché «il concreto funziona». Inventati sono falsi, veri ma messi per colore danno il tono di uno spot.

> Li facciamo noi, ogni mattina, con il burro. Alle sei e mezza sono pronti.

**L'elenco di tre cose concrete.** La triade di aggettivi è stata sostituita da una triade di oggetti, che è la stessa triade.

> Proviamo gli strumenti su lavori di tutti i giorni: una mail, un verbale, due preventivi da confrontare.

**L'imperativo secco e il tu da istruttore.** Ordini di una o due parole rivolti al lettore, uno dopo l'altro.

> Taglia. Di' la cosa. Parti dal fatto.

**L'etichetta in grassetto seguita dalla spiegazione.** Ogni capoverso comincia con tre parole in neretto e un punto. In una guida da consultare ha senso, e questo file lo fa. In un articolo, una lettera o un report da leggere è l'impronta del generatore.

**Le simmetrie.** «Prima» e «Dopo», «Che cosa è cambiato», identici per ogni esempio, e capoversi tutti della stessa lunghezza.

**Le anafore pubblicitarie.** «Niente premesse. Niente commenti.» «Senza stress, senza sprechi.»

**Nessuna esitazione.** Niente «forse», «quasi», «un po'», «in genere», «mi pare», «del resto», niente incisi e parentesi, nessuno che dica «io». Ogni affermazione ha la massima sicurezza, e una persona non è mai così certa di tutto.

**Il vocabolario del pulito.** Le parole con cui il modello parla della buona scrittura: «la cosa», «il fatto», «davvero», «basta», «preciso», «concreto», «vero», «asciutto», «il lettore». In duemila parole «la cosa» può tornare venti volte.

## 2. Perché succede

Le istruzioni contro l'AI slop sono quasi tutte divieti, e un modello che le rispetta toglie: quello che resta è una prosa scarna che somiglia ai consigli da cui è partita. Quei consigli vengono poi dal *plain English*, che prescrive frasi brevi per una lingua in cui la subordinazione pesa più che in italiano. Applicati alla lettera danno un italiano con la sintassi dell'inglese, cioè un calco, più difficile da vedere perché non sta nelle parole.

E c'è un equivoco sul concreto. Calvino chiedeva parole che significassero qualcosa, non un orario e un nome di via in ogni frase. Il dettaglio serve quando il lettore vuole saperlo, e in un testo normale la maggior parte delle frasi non ne ha.

## 3. Come uscirne

**Separare i fatti dalle sentenze.** Per ogni frase ci si chiede se dice un fatto o un'opinione generale che starebbe in qualunque testo sull'argomento, come «Le aziende che controllano perdono». Queste non migliorano fondendole: danno un periodo che scorre e continua a non dire niente, e il «non è X, è Y» sopravvive come «non X, ma Y». Si tolgono, o si sostituiscono con i fatti di chi firma. In una revisione si dice all'utente quali frasi erano vuote e che informazione servirebbe, e senza quell'informazione il testo esce più corto.

**Unire.** Le coppie di frasi brevi si fondono con un «che», un «perché», un «anche se», un «e». Se due frasi parlano della stessa cosa, la seconda era quasi sempre una subordinata della prima.

**Togliere i due punti** che non introducono un elenco, una citazione o una conseguenza: al loro posto una virgola, un connettivo, o la frase rifatta.

**Cancellare l'ultima frase del capoverso** quando è breve e sentenziosa. Di solito il capoverso finisce meglio una frase prima.

**Rimettere le misure.** Dove si è scritto più netto di quanto si sa, tornano «di solito», «in buona parte», «mi sembra», «per quanto ne so»: chi legge si fida di più di chi distingue quello che sa da quello che pensa.

**Rimettere qualcuno.** Una persona o una redazione, che dice «io» o «noi», ha una preferenza, ricorda un caso, ammette di non essere sicura.

**Rompere la simmetria.** Di tre esempi con la stessa forma, uno si racconta diversamente. Le etichette di ogni paragrafo si tolgono, e la prima frase dice di che cosa si parla.

**Contare.** Lo script `scripts/controlla.py` misura parole per frase, frasi brevi, periodi lunghi, virgole e due punti, e li confronta con i testi veri. In un testo da leggere la media sta sopra le diciotto parole, e le frasi sotto le sei sono poche.

Uscire dalla prosa asciutta non vuol dire tornare al periodo gonfio dei «inoltre» e dei «svolge un ruolo fondamentale». La frase lunga che serve lega dei fatti, sul modello di un buon articolo di giornale, non di una circolare.

## 4. Un esempio

L'avviso con cui uno studio comunica ai clienti la chiusura estiva. I dati dello studio: chiusura dall'11 al 24 agosto compresi, riapertura il 25, chi ha adempimenti in quel periodo si fa sentire entro il 31 luglio, per le urgenze risponde Paola al cellulare in firma.

Versione asciutta:

> **Oggetto: Ad agosto chiudiamo. Ecco cosa cambia.**
>
> Chiudiamo. Due settimane. Dall'11 al 24 agosto.
>
> Hai una scadenza in quei giorni? Scrivici entro il 31 luglio: ci pensiamo noi.
>
> Niente panico: per le urgenze c'è Paola. Il resto può aspettare. Il 25 siamo di nuovo qui.

La versione scritta come la scriverebbe lo studio è l'«Avviso di chiusura» della sezione 7 di `corrispondenza-formale.md`, che comincia così:

> desideriamo informarvi che lo Studio resterà **chiuso per la pausa estiva dall'11 al 24 agosto compresi**. Le attività riprenderanno regolarmente a partire dal **25 agosto**.
>
> Al fine di garantire una corretta gestione delle pratiche e il rispetto delle relative scadenze, invitiamo coloro che hanno adempimenti previsti durante il periodo di chiusura a **contattarci entro il 31 luglio**, così da consentirci di provvedere con il necessario anticipo.

Stesse informazioni e nessuna in più, nel registro che un cliente si aspetta da uno studio: fatti legati tra loro («Al fine di garantire… invitiamo… così da consentirci»), il voi con le formule del genere, la scadenza con la sua ragione.

La prima somiglia alla notifica di un'applicazione: dà del tu a clienti che lo studio non conosce tutti, fa dell'avviso uno slogan e liquida con una battuta («Niente panico») la preoccupazione di chi ha una scadenza. Togliere le formule non l'ha resa più naturale, l'ha portata fuori registro.
