# Contribuire

Questa skill migliora se chi scrive in italiano per mestiere ci mette le mani.

## Che cosa serve di più

- **Nuovi segnali di AI slop.** Formule che vedi comparire nei testi generati e che qui mancano. Cambiano a ogni generazione di modelli.
- **Calchi e falsi amici** non ancora elencati.
- **Correzioni.** Se una regola è sbagliata, troppo rigida o superata dall'uso, segnalalo con una fonte.
- **Casi di prova.** Richieste reali in cui la skill ha prodotto un testo debole.
- **Registri e generi poco coperti:** scrittura scientifica, legale, per la scuola, per il teatro, sottotitoli, doppiaggio.

## Come proporre una modifica

1. Apri una issue per discutere le modifiche grandi. Per le piccole basta una pull request, aperta verso il ramo `completo`: il ramo `main` è costruito da lì a ogni versione, e le modifiche fatte direttamente su `main` andrebbero perse.
2. Modifica i file in `skills/italian-master/` del ramo `completo`.
3. Descrivi nella pull request che cosa hai cambiato e perché.
4. Aggiungi una riga al `CHANGELOG.md`, sotto la prossima versione.
5. Se cambi il `README.md`, riporta la modifica anche in `README.en.md`, che è la sua versione inglese.

## Criteri

**Una regola ha bisogno di una fonte o di un'evidenza.** Per la norma: Crusca, Treccani, una grammatica di riferimento, un dizionario dell'uso. Per i segnali di scrittura generata: più esempi reali, non un'impressione. Aggiungi la fonte in `references/fonti.md`, nel ramo `completo`, se è nuova.

**Descrivi, non proibire.** Quasi nessuna parola è sbagliata in sé. Spiega quando diventa un problema e che cosa fare al suo posto. Le liste di parole vietate producono testi contorti.

**Ogni segnale ha un'alternativa.** Non basta dire «evita»: di' che cosa scrivere, o che la cosa giusta è tagliare.

**Solo esempi scritti apposta.** Non si incollano frasi di giornali, siti, libri sotto diritti o testi di altri, nemmeno brevi, e non si nominano le testate o le aziende da cui viene un'osservazione. Di quello che si è letto si descrive la forma, e l'esempio si costruisce con fatti inventati. Fanno eccezione i passi di opere uscite prima del 1930, che sono libere ovunque.

**Niente dati inventati negli esempi presentati come veri.** Se un esempio contiene un numero o un nome di fantasia, deve essere chiaro che è un esempio.

**Niente che valga per un solo agente.** `SKILL.md` e i riferimenti non nominano Claude, Codex o i loro comandi, e i percorsi sono relativi alla cartella della skill. Quello che cambia da un agente all'altro (dove si installa, come si chiama) sta nel README e nell'installatore.

**La skill deve fare quello che predica.** I file sono scritti in italiano chiaro: titoli con la sola iniziale maiuscola, niente lineette lunghe, niente grassetti a pioggia, niente triadi automatiche. Prima di aprire la pull request conviene passare il testo al correttore del ramo `completo`.

**Tieni `SKILL.md` corto.** È il file che l'agente legge ogni volta. I dettagli vanno nei riferimenti, e `SKILL.md` dice quando aprirli.

## Struttura, prove e correttore

La struttura della repo, le prove automatiche, il correttore e i casi di prova sono descritti nel [CONTRIBUTING completo](https://github.com/micheledalsanto/italian-master/blob/completo/CONTRIBUTING.md) del ramo `completo`, dove si lavora.
