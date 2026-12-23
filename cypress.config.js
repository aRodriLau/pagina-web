const { defineConfig } = require('cypress')
const fs = require('fs')
const path = require('path')

const RISULTATI = path.join(__dirname, 'cypress/results')

module.exports = defineConfig({
  e2e: {
    // Indirizzo dell'ambiente Flowais: CYPRESS_BASE_URL=https://... npm test
    baseUrl: process.env.CYPRESS_BASE_URL,
    supportFile: false,
    includeShadowDom: true,
    viewportWidth: 1400,
    viewportHeight: 1300,
    defaultCommandTimeout: 15000,
    pageLoadTimeout: 60000,
    // argomenti da provare, es: --expose argomenti=i.1:i.2
    expose: { argomenti: 'i.1:i.2:i.3:i.4:r.1:r.2:r.3:r.4' },
    setupNodeEvents(on) {
      on('task', {
        registra({ file, riga }) {
          fs.mkdirSync(RISULTATI, { recursive: true })
          fs.appendFileSync(path.join(RISULTATI, file), JSON.stringify(riga) + '\n')
          return null
        },
      })
    },
  },
})
