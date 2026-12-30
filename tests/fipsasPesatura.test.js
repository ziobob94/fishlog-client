import { describe, it, expect } from 'vitest'
import { classificaSettore, conversione, bonusSuggerito, REGOLE_DEFAULT } from '../src/shared/fipsas/calc.ts'

// Il motore di calcolo non cambia: qui si fissano i casi che la pagina «Pesatura di una persona» (H5) mostra mentre si scrive.
const R = (p, c, stato = 'presente') => ({ conversione: p, bonus: 0, catture: c, stato })
const regole = { ...REGOLE_DEFAULT, grammiPerPunto: 1, bonusPerCattura: 50, concorrentiPerSettore: 8 }

describe('anteprima della pesata', () => {
  it('conversione: un punto per grammo (o i grammi per punto della gara)', () => {
    expect(conversione(640, regole)).toBe(640)
    expect(conversione(640, { grammiPerPunto: 2 })).toBe(320)
  })
  it('il bonus segue i pesci che valgono: 50 per ciascuno', () => {
    expect(bonusSuggerito(3, regole)).toBe(150)
    expect(bonusSuggerito(0, regole)).toBe(0)
  })
  it('chi ha più punti è primo; con un solo pesato è 1°', () => {
    expect(classificaSettore([R(790, 3)], 8)[0].penalita).toBe(1)
    expect(classificaSettore([R(790, 3), R(500, 2)], 8).map((e) => e.penalita)).toEqual([1, 2])
  })
  it('stessi punti: vince chi ha più pesci, altrimenti si fa il posto medio (es. 2,5)', () => {
    expect(classificaSettore([R(500, 2), R(500, 3)], 8).map((e) => e.penalita)).toEqual([2, 1])
    expect(classificaSettore([R(900, 4), R(500, 2), R(500, 2)], 8).map((e) => e.penalita)).toEqual([1, 2.5, 2.5])
  })
  it('«Niente pesci» è cappotto: media dei posti rimasti', () => {
    const e = classificaSettore([R(790, 3), R(0, 0), R(0, 0)], 8)
    expect(e[1].cappotto).toBe(true)
    expect(e.map((x) => x.penalita)).toEqual([1, 2.5, 2.5])
  })
  it('assente: settore più grande + 1; retrocesso: + 5; escluso: fuori dal settore', () => {
    const e = classificaSettore([R(790, 3), R(0, 0, 'assente'), R(0, 0, 'retrocesso'), R(0, 0, 'escluso')], 8)
    expect(e.map((x) => x.penalita)).toEqual([1, 9, 13, null])
  })
})
