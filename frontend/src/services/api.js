const BASE = '/api/v1'
const post = (path, body) =>
  fetch(BASE + path, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) }).then(r => r.json())

export const understand = (text, lang) => post('/conversation/understand', { text, lang })
export const getPlan = (facts) => post('/plan', facts)
export const simulate = (plan) => post('/simulation/regret', plan)
export const dipMessage = (plan) => post('/nudges/dip-message', plan)
export const startAutoPay = (plan, consent) => post('/autopay/mandate', { plan, consent })
