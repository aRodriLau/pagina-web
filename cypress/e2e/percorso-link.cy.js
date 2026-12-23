// Percorso: sezione -> argomento -> cerca concessionaria -> Seleziona -> link finale.
// Il link del pulsante deve essere identico a quello scritto nell'Excel.
const concessionarie = require('../fixtures/link-attesi.json')

const SCHEDE = { i: 'informazioni', r: 'reclami' }
const argomenti = Cypress.expose('argomenti').split(':')
const CAMBIA_ARGOMENTO = /Cambia argomento|Change topic/
const CAMBIA_LUOGO = /Cambia luogo|Change place/
const pulisci = (t) => t.replace(/\s+/g, ' ').trim()

const apriArgomento = (codice) => {
  cy.visit(`/testreclami?scheda=${SCHEDE[codice[0]]}`, {
    // il portale sceglie la lingua dal browser: gli Excel sono in italiano
    headers: { 'Accept-Language': 'it-IT,it;q=0.9' },
    onBeforeLoad(win) {
      Object.defineProperty(win.navigator, 'language', { value: 'it-IT' })
      Object.defineProperty(win.navigator, 'languages', { value: ['it-IT', 'it'] })
    },
  })
  cy.get(`.sln-wz-cat[data-code="${codice}"]`).filter(':visible').click()
}

// Riparte dalla ricerca del luogo; ricarica la pagina solo se serve (primo test o test fallito).
const tornaAllaRicerca = (codice) =>
  cy.get('button').then(($bottoni) => {
    const pronto = $bottoni.filter((_, b) => CAMBIA_LUOGO.test(b.textContent))
    if (pronto.length) cy.wrap(pronto.first(), { log: false }).click()
    else if (!$bottoni.filter((_, b) => CAMBIA_ARGOMENTO.test(b.textContent)).length) apriArgomento(codice)
  })

// Righe dei risultati il cui nome è ESATTAMENTE quello cercato:
// cercando "S.A.T." il portale mostra anche "S.A.T.A.P.".
const righeDi = ($righe, nome) =>
  $righe.filter((_, r) => pulisci(r.querySelector('small').textContent).split(' · ').pop() === nome)

const scegli = (nome, quale) => {
  cy.get('input[placeholder]').filter(':visible').first().clear()
  cy.get('input[placeholder]').filter(':visible').first().type(nome, { delay: 0 })
  return cy
    .get('.sln-wz-item')
    .should(($el) => expect(righeDi($el, nome).length, `risultati per ${nome}`).to.be.greaterThan(0))
    .then(($el) => {
      const righe = righeDi($el, nome)
      const riga = quale === 'ultimo' ? righe.last() : righe.first()
      const luogo = pulisci(riga.find('b').text() + ' ' + riga.find('small').text())
      cy.wrap(riga, { log: false }).click()
      return cy
        .get('a.sln-wz-btn.cta')
        .filter(':visible')
        .first()
        .then(($a) => ({ luogo, href: $a.attr('href'), testo: pulisci($a.text()) }))
    })
}

argomenti.forEach((codice) => {
  describe(`${SCHEDE[codice[0]]} ${codice}`, { testIsolation: false }, () => {
    before(() => apriArgomento(codice))

    concessionarie.forEach(({ concessionaria, file, attesi }) => {
      it(concessionaria, () => {
        const atteso = attesi[codice] || null
        tornaAllaRicerca(codice)
        scegli(concessionaria, 'primo').then((primo) => {
          cy.contains('button', CAMBIA_LUOGO).click()
          scegli(concessionaria, 'ultimo').then((ultimo) => {
            const riga = { codice, concessionaria, file, atteso, primo, ultimo }
            cy.task('registra', { file: 'percorso.jsonl', riga }, { log: false }).then(() => {
              if (atteso) {
                expect(primo.href, 'link del portale').to.eq(atteso)
                expect(ultimo.href, 'stesso link anche da un altro luogo').to.eq(atteso)
              } else {
                expect(primo.href, 'link presente (nessun Excel)').to.match(/^https?:/)
              }
            })
          })
        })
      })
    })
  })
})
