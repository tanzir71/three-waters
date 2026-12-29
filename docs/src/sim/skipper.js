// Everything you are between two casts: money, boats, what lies in the ice, orders, the log, the map you have drawn, and the save. No graphics, no engine.
import { FISH, length } from './species.js'; import { RODS } from './fight.js'; import { THROW, LONG } from './nets.js'; import { board, Load } from './jobs.js'; import { date } from './calendar.js'; import { PLACES } from './places.js'; import { clamp } from './rng.js'; import { toWorld } from './voyage.js';
export const V = 1, KEY = 'three-waters';
export const BOATCOST = { dingi: 0, sampan: 18000, nouka: 42000, bara: 70000, moon: 140000, trawler: 360000 }, HOLD = { dingi: 60, bara: 260, nouka: 160, moon: 300, sampan: 120, trawler: 900 };
export const ICE = { none: { name: 'A wet sack', bn: 'ভেজা বস্তা', cost: 0, spoil: 1500 }, box: { name: 'Ice box', bn: 'বরফের বাক্স', cost: 3000, spoil: 3600 }, big: { name: 'Fish room', bn: 'বরফ ঘর', cost: 24000, spoil: 8000 } };
export const EXTRAS = { roof: { name: 'Bamboo roof', bn: 'ছই', cost: 2600, say: 'Rain stays off what you carry' }, flags: { name: 'Two tall flags', bn: 'নিশান', cost: 400, say: 'So they see you behind a wave' }, lamp: { name: 'Lamp', bn: 'বাতি', cost: 700, say: 'Warm light in the rain' }, eyes: { name: 'Painted eyes', bn: 'আঁকা চোখ', cost: 500, say: 'So she can see where she goes' }, radio: { name: 'Radio', bn: 'রেডিও', cost: 900, say: 'Two stations and the sea' } };
const INK = 120;      // the map is drawn in pieces of 120 m
export const fresh = (seed = (Math.random()*1e9) | 0) => ({ v: V, seed, week: 0, t: 0, money: 0, name: 0, at: null, boat: 'dingi', boats: { dingi: { paint: null, words: '', prow: null, flags: [], extras: [] } }, rod: 'hand', rods: ['hand'], throw: 'small', throws: ['small'], long: 'short', longs: ['short'], ice: 'none', bait: { small: 0 }, hold: [], orders: [], load: null, taken: {}, places: [], ink: {}, seen: {}, log: {}, finds: [], flags: [], paints: [], prows: [], legends: {}, hints: {}, beaten: [], runs: {}, dry: 0, guide: 0, stats: { fish: 0, kg: 0, back: 0, lost: 0, jobs: 0, metres: 0, earned: 0, days: 0 } });
export class Skipper {
  constructor(S, ways) { this.S = S; this.ways = ways; this.load = S.load ? new Load(S.load.j, S.load) : null; }
  // ---- fish in the boat. One line for each catch, so freshness is honest
  get kg() { return this.S.hold.reduce((a, h) => a + h.kg, 0); } get room() { return HOLD[this.S.boat] - this.kg; } get full() { return clamp(this.kg/HOLD[this.S.boat], 0, 1); }
  fresh(h) { return clamp(1 - (this.S.t - h.t)/ICE[this.S.ice].spoil, .1, 1); }
  /** keep what you caught. Gives { ok, best, first } */
  keep(k, kg, n = 1) { const S = this.S; if (kg > this.room) return { ok: false, why: 'The boat is full' }; const e = this.write(k, kg, n); S.hold.push({ k, kg: +kg.toFixed(3), n, t: S.t }); return { ok: true, ...e }; }
  back(k, kg) { const e = this.write(k, kg, 1); this.S.stats.back++; return e; }
  write(k, kg, n) { const S = this.S, L = S.log[k] ||= { n: 0, best: 0, week: S.week, at: this.where || null }, first = !L.n, one = kg/n, best = one > L.best && !first; L.n += n; if (one > L.best) { L.best = +one.toFixed(3); L.cm = length(k, one); L.bestAt = this.where || null; L.bestWeek = S.week; L.how = this.how || null; } S.stats.fish += n; S.stats.kg += kg; if (one > FISH[k].kg[0]*2) S.dry = 0; else S.dry++; return { first, best }; }
  /** what a landing pays today. The fourth box of the same fish on one day fetches less: that sends you after other fish */
  price(k, at) { const [id, p] = at.split(':'), P = PLACES[id][p], sold = (this.S.sold ||= {}), n = sold.week === this.S.week ? sold[k] || 0 : 0; return FISH[k].tk*P.buys*Math.max(.55, 1 - n/(k === 'kalapoa' ? 1e9 : 40 + FISH[k].kg[0]*16)); }
  quote(at) { const M = {}; for (const h of this.S.hold) { const m = M[h.k] ||= { k: h.k, kg: 0, n: 0, tk: 0, f: 0 }; const f = this.fresh(h); m.kg += h.kg; m.n += h.n; m.f += f*h.kg; m.tk += h.kg*this.price(h.k, at)*(.5 + .5*f); } return Object.values(M).map((m) => ({ ...m, fresh: m.f/m.kg, tk: Math.round(m.tk) })).sort((a, b) => b.tk - a.tk); }
  sell(at, k = null) { const Q = this.quote(at).filter((q) => !k || q.k === k), S = this.S; let tk = 0; for (const q of Q) { tk += q.tk; if (S.sold.week !== S.week) S.sold = { week: S.week }; S.sold[q.k] = (S.sold[q.k] || 0) + q.kg; } S.hold = S.hold.filter((h) => k && h.k !== k); this.earn(tk); return tk; }
  earn(tk) { this.S.money += tk; this.S.stats.earned += tk; }
  // ---- work
  board(at) { return board(this.S, at, this.ways); }
  take(j) { const S = this.S; if (j.kind === 'order') { if (S.orders.length >= 3) return { ok: false, why: 'Three orders are enough' }; S.orders.push(j); } else { if (this.load || S.job) return { ok: false, why: 'One thing at a time' }; if (j.kind === 'carry' || j.kind === 'guests') this.load = new Load(j); else S.job = { ...j, done: 0 }; } S.taken[j.at] = (S.taken[j.at] || 0) + 1; return { ok: true }; }
  /** is this order ready to hand over? */
  ready(o) { const L = this.S.hold.filter((h) => h.k === o.fish && this.fresh(h) >= (o.fresh || 0)); return o.kg ? L.reduce((a, h) => a + h.kg, 0) >= o.kg : L.reduce((a, h) => a + h.n, 0) >= o.n; }
  hand(o) { const S = this.S; if (!this.ready(o)) return null; let n = o.n, kg = o.kg; const L = S.hold.filter((h) => h.k === o.fish && this.fresh(h) >= (o.fresh || 0)).sort((a, b) => o.kg ? a.kg - b.kg : b.kg - a.kg); let extra = 0; for (const h of L) { if (o.kg) { if (kg <= 0) break; const q = Math.min(kg, h.kg); h.kg -= q; kg -= q; } else { if (n <= 0) break; extra += Math.max(0, h.kg/h.n - FISH[o.fish].kg[0]*1.25)*FISH[o.fish].tk; n -= h.n; h.kg = 0; } } S.hold = S.hold.filter((h) => h.kg > .001); S.orders = S.orders.filter((q) => q.id !== o.id); const pay = Math.round((o.pay + extra)/10)*10; return this.done(o, pay); }
  arrive(at) { const S = this.S, o = this.load; if (o && o.j.to === at) { this.load = null; return this.done(o.j, o.pay(), o.good); } if (S.job && S.job.to === at && S.job.done) { const j = S.job; S.job = null; return this.done(j, j.pay); } return null; }
  done(j, pay, good = 1) { const S = this.S, id = j.to.split(':')[0]; this.earn(pay); S.name += j.name || 1; S.stats.jobs++; let flag = null; if (!S.flags.includes(id)) { S.flags.push(id); flag = id; } return { j, pay, good, flag }; }
  drop() { this.load = null; this.S.job = null; }
  // ---- the night: a week passes, and only when you say so
  night() { const S = this.S; S.week++; S.stats.days++; S.hold.forEach((h) => { h.t -= ICE[S.ice].spoil*.45; }); S.sold = { week: S.week }; return date(S.week); }
  // ---- buying
  buy(kind, k) { const S = this.S, T = { boat: [BOATCOST[k], () => { S.boats[k] = { paint: null, words: '', prow: null, flags: [], extras: [] }; }], rod: [RODS[k]?.cost, () => { S.rods.push(k); S.rod = k; }], throw: [THROW[k]?.cost, () => { S.throws.push(k); S.throw = k; }], long: [LONG[k]?.cost, () => { S.longs.push(k); S.long = k; }], ice: [ICE[k]?.cost, () => { S.ice = k; }], extra: [EXTRAS[k]?.cost, () => { S.boats[S.boat].extras.push(k); }] }[kind]; if (T[0] == null) return { ok: false }; if (S.money < T[0]) return { ok: false, why: `${T[0] - S.money} ৳ short` }; S.money -= T[0]; T[1](); return { ok: true }; }
  // ---- the map you draw by going there
  look(id, x, z) { const [gx, gz] = toWorld(id, x, z), k = Math.floor(gx/INK) + ',' + Math.floor(gz/INK); if (this.S.ink[k]) return false; this.S.ink[k] = 1; return true; }
  visit(at) { if (this.S.places.includes(at)) return false; this.S.places.push(at); return true; }
  /** Go there at once: to any landing you know. The fish in the ice get as old as the trip would have made them, and nothing that is being carried can come. */
  canGo(at) { return this.S.places.includes(at) && !this.load && !this.S.job; }
  go(from, at, speed) { const w = this.ways.from(from.id, [from.x, from.z], at); const sec = w ? w.len/speed : 0; this.S.t += sec; return sec; }
  gift(g) { const S = this.S, [a, b] = g.split(':'); if (a === 'money') this.earn(600); else if (a === 'paint') S.paints.push(b); else S.prows.push(b); return a; }
  // ---- save. Written beside the old one first, so a closed laptop never costs a boat
  pack() { const S = { ...this.S, t: Math.round(this.S.t), ink: Object.keys(this.S.ink).join(' '), load: this.load ? { j: this.load.j, ...this.load.saved } : null }; return JSON.stringify(S); }
  static open(text) { const S = JSON.parse(text); if (!S || S.v > V) throw Error('newer save'); return { ...fresh(S.seed), ...S, ink: Object.fromEntries((S.ink || '').split(' ').filter(Boolean).map((k) => [k, 1])) }; }
}
/** a browser that blocks storage throws as soon as you ask for it. Then nothing is kept, and the game runs */
const shelf = () => { try { return globalThis.localStorage; } catch { return null; } };
export function store(text, box = shelf()) { try { const old = box.getItem(KEY); if (old) box.setItem(KEY + ':before', old); box.setItem(KEY, text); return true; } catch { return false; } }
export function restore(box = shelf()) { for (const k of [KEY, KEY + ':before']) { try { const t = box.getItem(k); if (t) return Skipper.open(t); } catch { /* try the older one */ } } return null; }
