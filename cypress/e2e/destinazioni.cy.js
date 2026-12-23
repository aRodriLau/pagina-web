// Ogni link degli Excel deve rispondere, e l'eventuale #ancora deve esistere nella pagina.
const concessionarie = require('../fixtures/link-attesi.json')

const link = [...new Set(concessionarie.flatMap((c) => Object.values(c.attesi)))]

describe('pagine di destinazione', () => {
  link.forEach((url) => {
    it(url, () => {
      cy.request({ url, failOnStatusCode: false, timeout: 40000 }).then(({ status, body }) => {
        const ancora = url.includes('/callus/') ? '' : new URL(url).hash.slice(1)
        const ancoraOk = !ancora || String(body).includes(`id="${ancora}"`)
        cy.task('registra', { file: 'destinazioni.jsonl', riga: { url, status, ancoraOk } }, { log: false }).then(() => {
          // 403 = il sito blocca le richieste automatiche: nel report resta "DA VERIFICARE" a mano
          if (status === 403) return
          expect(status, 'risposta della pagina').to.be.lessThan(400)
          expect(ancoraOk, `sezione #${ancora} presente`).to.eq(true)
        })
      })
    })
  })
})
