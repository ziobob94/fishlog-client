import { describe, it, expect } from 'vitest'
import { fishyPhase, PHASES, doneCount, PHASE_FACE, canListen } from '../src/utils/fishyScreen.js'

const row = state => ({ state })
describe('Fishy a schermo intero: in che stato è', () => {
  it('ci sono tutti gli undici stati', () => { expect(PHASES).toHaveLength(11); expect(Object.keys(PHASE_FACE).sort()).toEqual([...PHASES].sort()) })
  it('mentre pensa e mentre ascolta', () => {
    expect(fishyPhase({ busy: true, listening: true })).toBe('pensa')
    expect(fishyPhase({ listening: true })).toBe('ascolto')
    expect(fishyPhase({})).toBe('ascolto')
  })
  it('fatto, con più azioni insieme, e annullato quando le ha tolte tutte', () => {
    expect(fishyPhase({ rows: [row('done'), row('done')] })).toBe('fatto')
    expect(doneCount([row('done'), row('undoing'), row('done')])).toBe(2)
    expect(fishyPhase({ rows: [row('done'), row('undoing')] })).toBe('fatto')
    expect(fishyPhase({ rows: [row('undoing')] })).toBe('annullato')
    expect(fishyPhase({ rows: [row('undone'), row('undoing')] })).toBe('annullato')
  })
  it('domande: dove peschi, quale pesce, non ho capito', () => {
    expect(fishyPhase({ notices: [{ reason: 'place_missing' }] })).toBe('dove')
    expect(fishyPhase({ notices: [{ reason: 'species_unknown' }] })).toBe('quale')
    expect(fishyPhase({ notices: [{ reason: 'not_understood' }] })).toBe('non_capito')
  })
  it('senza internet con la frase in coda, e stanco con troppe richieste', () => {
    expect(fishyPhase({ issue: 'offline', queued: 1 })).toBe('senza_internet')
    expect(fishyPhase({ queued: 2 })).toBe('senza_internet')
    expect(fishyPhase({ issue: 'rate_limit', queued: 1 })).toBe('stanco')
    expect(fishyPhase({ issue: 'ai_down', queued: 1 })).toBe('stanco')
  })
  it('annuncio pronto da confermare', () => { expect(fishyPhase({ listings: [{ state: 'draft' }] })).toBe('annuncio') })
  it('microfono negato o assente: si scrive', () => {
    expect(fishyPhase({ noMic: true, issue: 'mic_denied' })).toBe('scrivo')
    expect(fishyPhase({ typing: true })).toBe('scrivo')
    expect(canListen({ supported: true, issue: 'mic_denied' })).toBe(false)
    expect(canListen({ supported: true })).toBe(true)
  })
  it('un errore dà «non ho capito», non una schermata vuota', () => { expect(fishyPhase({ issue: 'error' })).toBe('non_capito') })
})
