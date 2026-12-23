# pagina-web
Repository web page

## Test automatici dei link Flowais (Cypress)

Per ogni concessionaria e per ogni argomento (i.1–i.4 informazioni, r.1–r.4 reclami) il test
fa gli stessi click di un utente e confronta il link finale con quello scritto negli Excel.
Nessun modulo viene inviato.

1. `npm install`
2. `pip install openpyxl`
3. `python3 scripts/excel_to_fixture.py <cartella-con-gli-excel>` crea `cypress/fixtures/link-attesi.json`
4. `CYPRESS_BASE_URL=https://<ambiente-flowais> npm run test:percorso`
5. `CYPRESS_BASE_URL=https://<ambiente-flowais> npm run test:destinazioni`
6. `python3 scripts/report.py report.xlsx` crea il report Excel dai risultati

Su Windows (PowerShell) la variabile si imposta prima: `$env:CYPRESS_BASE_URL="https://<ambiente-flowais>"`.

Solo alcuni argomenti: `npm run test:percorso -- --expose argomenti=i.1:r.1`.

Excel, link attesi, risultati e indirizzo dell'ambiente non vanno in Git: il repository è pubblico.
Prima di una nuova esecuzione cancellare `cypress/results`.
