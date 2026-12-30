import { describe, it, expect } from 'vitest'
import { readFileSync, readdirSync } from 'node:fs'
import { passoCorrente, gareFinita, raggruppaPerSquadra, prossimoInElenco, prossimoDopo, precedenteDi, tonoAvatar } from '../src/utils/gareFlusso.js'

describe('passoCorrente: dove si continua nel «passo per passo»', () => {
  it('senza persone si aggiungono persone', () => expect(passoCorrente({})).toBe(1))
  it('con le persone ma senza sorteggio si fa il sorteggio', () => expect(passoCorrente({ persone: 24 })).toBe(2))
  it('dopo il sorteggio si pesa', () => expect(passoCorrente({ persone: 24, sorteggiata: true })).toBe(3))
  it('pesati tutti: classifica', () => expect(passoCorrente({ persone: 24, sorteggiata: true, tuttiPesati: true })).toBe(4))
  it('«tutti pesati» senza sorteggio non salta il sorteggio', () => expect(passoCorrente({ persone: 3, tuttiPesati: true })).toBe(2))
})

describe('gareFinita', () => {
  it('il giorno stesso non è finita', () => expect(gareFinita('2026-12-29', '2026-12-29')).toBe(false))
  it('il giorno dopo sì', () => expect(gareFinita('2026-12-28', '2026-12-29')).toBe(true))
  it('accetta date complete', () => expect(gareFinita('2027-01-17T00:00:00.000Z', '2026-12-29T12:00:00Z')).toBe(false))
})

const P = (id, cognome, societa, squadra, nome = '') => ({ _id: id, cognome, nome, societa, squadra })
describe('raggruppaPerSquadra', () => {
  const lista = [P('1', 'Rossi', 'Molo', 'B', 'Mario'), P('2', 'Bianchi', 'Molo', 'A', 'Anna'), P('3', 'Verdi', 'Lenza', 'A'), P('4', 'Neri', '', '*'), P('5', 'Gialli', 'Molo', 'A')]
  it('una squadra per società e lettera, in ordine, con «Da soli» in fondo', () => {
    const g = raggruppaPerSquadra(lista)
    expect(g.map((x) => x.titolo)).toEqual(['Lenza, squadra A', 'Molo, squadra A', 'Molo, squadra B', 'Da soli'])
    expect(g[1].righe.map((r) => r._id)).toEqual(['2', '5'])
  })
  it('il filtro cerca in cognome, nome e società', () => {
    expect(raggruppaPerSquadra(lista, 'mario').flatMap((g) => g.righe).map((r) => r._id)).toEqual(['1'])
    expect(raggruppaPerSquadra(lista, 'LENZA').flatMap((g) => g.righe).map((r) => r._id)).toEqual(['3'])
    expect(raggruppaPerSquadra(lista, 'zzz')).toEqual([])
  })
  it('i titoli si traducono', () => {
    const g = raggruppaPerSquadra(lista, '', { daSoli: 'Alone', squadra: (s, q) => `${q}/${s}` })
    expect(g.map((x) => x.titolo)).toEqual(['A/Lenza', 'A/Molo', 'B/Molo', 'Alone'])
  })
})

describe('chi pesare dopo', () => {
  const R = (id, stato = 'presente', pesato = false) => ({ id, stato, pesato })
  const righe = [R('a', 'presente', true), R('b', 'assente'), R('c'), R('d', 'presente', true), R('e')]
  it('il prossimo è il primo presente senza pesata (gli assenti non contano)', () => expect(prossimoInElenco(righe)).toBe('c'))
  it('tutti pesati: nessuno', () => expect(prossimoInElenco([R('a', 'presente', true), R('b', 'escluso')])).toBeNull())
  it('dopo aver salvato c si va a e, poi si riparte dall\'inizio', () => {
    expect(prossimoDopo(righe, 'c')).toBe('e')
    expect(prossimoDopo(righe, 'e')).toBe('c')
  })
  it('se resta solo la persona appena salvata non si resta lì: si torna all\'elenco', () => {
    expect(prossimoDopo([R('a', 'presente', true), R('b', 'presente', true), R('c', 'presente', false)], 'c')).toBeNull()
  })
  it('«Torna alla persona prima» salta gli assenti e manca alla prima', () => {
    expect(precedenteDi(righe, 'c')).toBe('a')
    expect(precedenteDi(righe, 'a')).toBeNull()
  })
})

describe('tonoAvatar', () => {
  it('è sempre lo stesso per lo stesso nome ed è tra 0 e 5', () => {
    expect(tonoAvatar('Giulia')).toBe(tonoAvatar('Giulia'))
    for (const n of ['Giulia', 'Paola', 'Anna', 'Z', '']) expect(tonoAvatar(n)).toBeGreaterThanOrEqual(0), expect(tonoAvatar(n)).toBeLessThanOrEqual(5)
  })
})

describe('testi delle pagine Gare', () => {
  const it_ = JSON.parse(readFileSync(new URL('../src/i18n/locales/it.json', import.meta.url), 'utf8'))
  const cerca = (k) => k.split('.').reduce((o, p) => (o && typeof o === 'object' ? o[p] : undefined), it_)
  const dirs = ['../src/views/fipsas/', '../src/components/fipsas/']
  const file = dirs.flatMap((d) => readdirSync(new URL(d, import.meta.url)).filter((f) => f.endsWith('.vue')).map((f) => readFileSync(new URL(d + f, import.meta.url), 'utf8')))
  const chiavi = [...new Set(file.flatMap((s) => [...s.matchAll(/\bt\('((?:gare|common)\.[\w.-]+)'/g)].map((m) => m[1])))]
  it('ogni testo usato dalle pagine Gare esiste in it.json', () => {
    expect(chiavi.length).toBeGreaterThan(100)
    expect(chiavi.filter((k) => typeof cerca(k) !== 'string')).toEqual([])
  })
  it('i testi che cambiano con lo stato esistono per ogni stato', () => {
    for (const s of ['presente', 'assente', 'retrocesso', 'escluso']) { expect(typeof cerca(`gare.stato.${s}`)).toBe('string'); expect(typeof cerca(`gare.statoDesc.${s}`)).toBe('string') }
    for (const v of ['giornata', 'settore', 'progressiva', 'squadre']) expect(typeof cerca(`gare.class.tip.${v}`)).toBe('string')
    for (const r of ['organizer', 'judge']) expect(typeof cerca(`gare.ruolo.${r}`)).toBe('string')
    for (const k of ['bonus-per-catture-valide', 'conversione-da-tabella-cm', 'cappotto-con-assenti', 'settore-tecnico', 'riserve-di-squadra', 'scarti-nelle-selettive', 'spareggio-squadre-per-prova']) expect(typeof cerca(`gare.daConfermare.${k}`)).toBe('string')
  })
  it('le regole FIPSAS e le regole da confermare restano com\'erano (non si riscrivono)', () => {
    expect(cerca('gare.prova.rAssente')).toBe('Assente: settore più grande + 1. Retrocesso: + 5. Escluso: non classificato nel settore.')
    expect(cerca('gare.daConfermare.cappotto-con-assenti')).toMatch(/ambiguo/)
  })
})
