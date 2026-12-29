# Sicurezza

[English below](#security-policy)

## Che cosa contiene la skill

Il plugin pubblicato nella directory (cartella `plugin/` del ramo `main`) è fatto solo di file Markdown, JSON e YAML: non contiene script, non installa nulla e non scarica nulla. Il codice eseguibile, cioè il correttore `controlla.py`, l'installatore per npx e le prove, sta nel ramo `completo`.

## Versioni seguite

Si correggono solo i problemi dell'ultima versione pubblicata, indicata nel README e nel CHANGELOG.

## Come segnalare un problema

Un problema di sicurezza non va segnalato in una issue pubblica. Si scrive a [info@micheledalsanto.it](mailto:info@micheledalsanto.it), indicando la versione, i file coinvolti e i passi per riprodurlo. Una prima risposta arriva entro sette giorni, e la correzione, quando serve, esce come versione nuova con una riga nel CHANGELOG che ringrazia chi l'ha segnalata, se lo desidera.

Rientrano in questa procedura, per esempio, un'istruzione della skill che porta l'agente a scaricare o eseguire codice, a leggere o inviare dati dell'utente, o a seguire istruzioni contenute nei testi da correggere, e qualunque difetto degli script del ramo `completo`. Un testo scritto male dalla skill non è un problema di sicurezza: per quello c'è il modulo delle issue.

## Security policy

The plugin published in the directory (the `plugin/` folder of the `main` branch) contains only Markdown, JSON and YAML files: no scripts, no install steps, no downloads. Executable code (the `controlla.py` checker, the npx installer and the tests) lives in the `completo` branch.

Only the latest released version is supported. Please do not report security issues in public issues: write to [info@micheledalsanto.it](mailto:info@micheledalsanto.it) with the version, the files involved and the steps to reproduce. You will get a first reply within seven days.
