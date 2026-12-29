// Rain is a place, as in Baich: one shower over each water, travelling on a fixed ring. Where it is follows from the seed and the clock alone, so it can be forecast, drawn on the map and saved as one number.
// Drops change by place. The light changes by time: 3 seconds, 25 m inside the edge, and then it stays at least 20 s. That is why there is never a grey in-between.
import { ss, clamp } from './rng.js'; import { SHEETS } from './voyage.js';
export const RING = { lake: [1500, 1300, 6], coxs: [1500, 1500, 7], chars: [1100, 1000, 7], kuakata: [1700, 1300, 7] };       // half width, half height of the ring, metres a second
/** radius of the shower by month, 1..12. In the dry months it hardly comes */
export const WIDE = [0, 0, 380, 640, 800, 960, 1060, 1060, 1000, 880, 520, 0];
export const LIGHT = { inn: 25, out: 90, stay: 20, turn: 3 };
export const at = (id, seed, t) => { const [a, b, v] = RING[id], u = ((seed*.618034 + id.length*.37) % 1)*6.2832 + t*v/((a + b)*.5), k = 1 + .16*Math.sin(u*3 + seed); return [Math.cos(u)*a*k, Math.sin(u)*b*k]; };
export class Shower { constructor(id, seed, month) { this.set(id, seed, month); this.wet = false; this.k = 0; this.drops = 0; this.since = 99; }
  set(id, seed, month) { this.id = id; this.seed = seed; this.r = WIDE[month - 1]; this.month = month; }
  /** metres to the edge, negative inside */
  gap(x, z, t) { if (!this.r) return 1e6; const [a, b] = at(this.id, this.seed, t); return Math.hypot(x - a, z - b) - this.r; }
  /** k: 0 sun .. 1 rain, for the light. drops: 0..1 by place */
  step(dt, x, z, t) { this.since += dt; const g = this.gap(x, z, t), want = g < (this.wet ? LIGHT.out : -LIGHT.inn); if (want !== this.wet && this.since > LIGHT.stay) { this.wet = want; this.since = 0; } this.k = clamp(this.k + (this.wet ? dt : -dt)/LIGHT.turn, 0, 1); this.g = g; this.drops = ss(30, -20, g); return this; }
  /** seconds until it rains at a place that does not move. -1: not within `far` */
  due(x, z, t, far = 420) { if (this.gap(x, z, t) <= 0) return 0; for (let s = 5; s < far; s += 5) if (this.gap(x, z, t + s) < 0) return s; return -1; }
  over(x, z, t, far = 900) { for (let s = 0; s < far; s += 5) if (this.gap(x, z, t + s) > 0) return s; return -1; }
  /** the wind blows out of the shower long before the rain: that is the first thing you notice. [x, z] metres a second */
  wind(x, z, t) { const a = this.seed*1.7 + t*.004, sp = 3.6 + 1.6*Math.sin(t*.021 + this.seed); if (!this.r) return [Math.cos(a)*sp, Math.sin(a)*sp]; const [p, q] = at(this.id, this.seed, t), d = Math.hypot(x - p, z - q) || 1, g = d - this.r, k = g > 0 ? ss(620, 60, g) : 1, f = sp + (9.5 - sp)*k, c = [Math.cos(a), Math.sin(a)], o = [(x - p)/d, (z - q)/d], u = c[0] + (o[0] - c[0])*k, v = c[1] + (o[1] - c[1])*k, n = Math.hypot(u, v) || 1; return [u/n*f, v/n*f]; }
  /** for the sky: where the dark cloud stands, seen from here. [heading, half width in radians, how strong] */
  seen(x, z, t) { if (!this.r) return [0, 0, 0]; const [a, b] = at(this.id, this.seed, t), d = Math.hypot(a - x, b - z); return [Math.atan2(a - x, b - z), Math.asin(clamp(this.r*1.1/Math.max(d, this.r*1.12), 0, 1)), 1 - this.k]; }
}
