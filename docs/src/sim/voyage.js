// One world out of four sheets. No graphics in here. The engine asks: which sheet am I on, how thick is the air, is it time to load, is it time to swap.
// Two kinds of join, and neither is a loading screen:
//   the open sea   Kuakata, the chars and Cox's Bazar share one sea. When there is only water to see, the sheet under you is exchanged between two frames.
//   the gorge      the river below Kaptai and the sea north of Cox's Bazar both hold the same 360 m of misty water between the same two banks.
// A place is written in two ways: on its sheet (x, z) and in the world (gx, gz). Saves, the map, waves and rain use the world. Everything else uses the sheet.
export const SHEETS = { lake: { at: [3817.5, -7320], up: 13, E: 3840 }, coxs: { at: [0, 0], up: 0, E: 3840 }, chars: { at: [-3700, -1000], up: 0, E: 1920 }, kuakata: { at: [-8700, 0], up: 0, E: 3840 } };
export const SEAM = [{ x: -5400, west: 'kuakata', east: 'chars' }, { x: -2200, west: 'chars', east: 'coxs' }];
export const GORGE = { lake: { x: -2805, z: 3660 }, coxs: { x: 1012.5, z: -3660 }, half: 180, repeat: 60 };       // z is the middle of the pass, where the swap happens
export const RULE = { haze: [620, 140], see: 420, clear: 380, preload: 2400, forget: 3600, slack: 30, edge: 420 };
export const DAM = { top: [-175, 3310], low: [-175, 3374], crown: 3342, drop: -13, seconds: 16 };
const clamp = (x, a, b) => Math.min(b, Math.max(a, x)), ss = (a, b, x) => { const t = clamp((x - a)/(b - a), 0, 1); return t*t*(3 - 2*t); };
export const toWorld = (id, x, z) => [x + SHEETS[id].at[0], z + SHEETS[id].at[1]], toSheet = (id, gx, gz) => [gx - SHEETS[id].at[0], gz - SHEETS[id].at[1]];
/** What to add to a place on `a` to get the same place on `b`: [dx, dy, dz] */
export const step = (a, b) => { const p = SHEETS[a], q = SHEETS[b]; return [p.at[0] - q.at[0], a === 'lake' ? q.up + 13 : b === 'lake' ? -13 : 0, p.at[1] - q.at[1]]; };
/** The world has no wall. Out here the weather closes in and turns you round. 0 inside, 1 at the end. */
export function edge(gx, gz) { const w = -8700 - 3840 + 500, s = 3840 - 300; return Math.max(ss(0, RULE.edge, w - gx), gz > -2600 || gx < 0 ? ss(0, RULE.edge, gz - s) : 0); }

/** Call once a frame. d: { id, x, z, y, heading, v }. shore(id, x, z): metres to land there. ready(id), load(id), drop(id) speak to the engine.
 *  Returns { k: how thick the air is 0..1, skin: 'sea' | 'gorge' | 'edge' | null, moved: [dx, dy, dz] or null, from, to, turn: -1..1 a push on the rudder at the end of the world } */
export function sail(d, { shore, ready, load, drop }) {
  const [gx, gz] = toWorld(d.id, d.x, d.z), o = { k: 0, skin: null, moved: null, turn: 0 };
  const swap = (to) => { const m = step(d.id, to), from = d.id; d.x += m[0]; d.y += m[1]; d.z += m[2]; d.id = to; return Object.assign(o, { moved: m, from, to }); };
  // ---- the gorge
  const g = GORGE[d.id]; if (g) { const into = d.id === 'lake' ? 1 : -1, s = (d.z - g.z)*into, near = Math.hypot(d.x - g.x, d.z - g.z), to = d.id === 'lake' ? 'coxs' : 'lake'; if (near < RULE.preload) load(to); else if (near > RULE.forget && (d.id === 'lake' || SEAM.every((q) => true))) drop(to);
    if (Math.abs(d.x - g.x) < 90 && s > -GORGE.half - 260) { o.k = ss(-GORGE.half - 250, -40, s); o.skin = 'gorge'; if (s >= 0) { if (ready(to)) return swap(to); if (s >= 20) { d.z -= into*GORGE.repeat; o.moved = [0, 0, -into*GORGE.repeat]; o.waiting = true; } } return o; } }
  // ---- the open sea
  if (d.id !== 'lake') { for (const q of SEAM) { const mine = d.id === q.west || d.id === q.east; if (!mine) continue; const e = gx - q.x, to = d.id === q.west ? q.east : q.west, past = d.id === q.west ? e > RULE.slack : e < -RULE.slack, far = Math.abs(e);
      if (far < RULE.preload) load(to); else if (far > RULE.forget) drop(to);
      const k = ss(RULE.haze[0], RULE.haze[1], far); if (k > o.k) { o.k = k; o.skin = 'sea'; }
      if (past && ready(to)) { const [x2, z2] = toSheet(to, gx, gz); if (shore(d.id, d.x, d.z) > RULE.clear && shore(to, x2, z2) > RULE.clear) { const k0 = o.k; swap(to); o.k = k0; return o; } } }
    const w = edge(gx, gz); if (w > 0) { o.k = Math.max(o.k, w*.9); o.skin = 'edge'; const home = Math.atan2(-9000*.5 - gx, -600 - gz), e = Math.atan2(Math.sin(home - d.heading), Math.cos(home - d.heading)); o.turn = -clamp(e*1.6, -1, 1)*w; } }
  return o;
}
/** Which sheet a place in the world lies on. For saves and for the map. */
export function sheetAt(gx, gz) { if (gz < GORGE.coxs.z && gx > -200) return 'lake'; return gx < SEAM[0].x ? 'kuakata' : gx < SEAM[1].x ? 'chars' : 'coxs'; }

/** The boat trolley over the Kaptai dam. Real cradles on rails carry goods and boats over this dam. `down` true: lake to river. at(t): where the boat is, t in seconds. */
export class Lift { constructor(down) { this.down = down; this.t = 0; }
  static near(x, z) { for (const [n, p] of [['top', DAM.top], ['low', DAM.low]]) if (Math.hypot(x - p[0], z - p[1]) < 16) return n; return null; }
  step(dt) { this.t += dt; return this.t < DAM.seconds; }
  /** w: the lake. The wheels follow the slope of the dam, and the water at both ends */
  at(w) { const u = ss(0, 1, clamp(this.t/DAM.seconds, 0, 1)), k = this.down ? u : 1 - u, z = DAM.top[1] + (DAM.low[1] - DAM.top[1])*k, x = DAM.top[0]; const ground = (q) => { let s = 0; for (let i = -4; i <= 4; i++) s += Math.max(w.height(x, q + i*1.1) + .30, w.level(x, q + i*1.1) - .62); return s/9; }, y = ground(z) + (DAM.wet ?? 0), slope = (ground(z + 1.6) - ground(z - 1.6))/3.2; return { x, y, z, heading: this.down ? 0 : Math.PI, pitch: Math.atan(this.down ? -slope : slope) }; } }
