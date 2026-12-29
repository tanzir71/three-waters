// One set of waves for the picture and for the boat. The shader gets the same numbers, so the hull sits in the water you see.
// Long waves move the surface. Everything shorter than about 4 m is only light on the water (see tiles in sea.js).
import { ss } from './world.js';
const TAU = Math.PI*2, G = 9.81;
// share of the height, length in metres, turn away from the wind (radians), start
export const SET = [[1, 38, .10, .3], [.72, 26, -.38, 1.9], [.50, 17.5, .55, 4.1], [.34, 11.3, -.16, 2.2], [.22, 7.4, .82, 5.3], [.14, 5.1, -.95, .8]];
export class Waves {
  constructor() { this.t = 0; this.sea = .1; this.long = 1; this.wind = [.92, .39]; this.a = SET.map(() => [0, 0, 0, 0]); this.b = SET.map(() => [0, 0]); this.set(.1, 1, .4); }
  /** sea: height of the biggest single wave in metres (.04 lake, .3 fair sea, .85 storm). long: stretches all of them. dir: where the wind blows to, radians, 0 = +z */
  set(sea, long, dir) { this.sea = sea; this.long = long; this.dir = dir; this.wind = [Math.sin(dir), Math.cos(dir)]; SET.forEach(([h, L, turn, ph], i) => { const l = L*long, k = TAU/l, a = dir + turn; this.a[i] = [Math.sin(a)*k, Math.cos(a)*k, h*sea, Math.min(.8, 3.4*h*sea*k)/(6*k*k*Math.max(.0005, h*sea))]; this.b[i] = [Math.sqrt(G*k), ph]; }); }
  /** how much of the waves is left near the shore and in narrow water */
  calm(world, x, z) { const d = world.depth(x, z); return ss(.1, 3.2, d)*(world.coast ? 1 : ss(6, 90, world.toShore(x, z))*.9 + .1); }
  /** height and slope of the surface at a place. sx, sz: added to the place first (the game may have moved you to another sheet) */
  at(x, z, k = 1, sx = 0, sz = 0) { const X = x + sx, Z = z + sz; let px = X, pz = Z; for (let n = 0; n < 2; n++) { let dx = 0, dz = 0; for (let i = 0; i < 6; i++) { const [kx, kz, h, q] = this.a[i], [w, ph] = this.b[i], c = Math.cos(kx*px + kz*pz - w*this.t + ph)*h*q*k; dx += c*kx; dz += c*kz; } px = X - dx; pz = Z - dz; }
    let y = 0, gx = 0, gz = 0; for (let i = 0; i < 6; i++) { const [kx, kz, h] = this.a[i], [w, ph] = this.b[i], f = kx*px + kz*pz - w*this.t + ph, c = Math.cos(f)*h*k; y += Math.sin(f)*h*k; gx += c*kx; gz += c*kz; } return [y, gx, gz]; }
}
/** the same in GLSL. wA: direction times wave number, height, steepness. wB: speed, start */
export const WAVES = /* glsl */`
uniform vec4 wA[6]; uniform vec2 wB[6]; uniform float coast;
vec3 swell(vec2 p, float k, float skip){ vec3 o = vec3(0.); for(int i = 0; i < 6; i++){ float f = dot(wA[i].xy, p) - wB[i].x*T + wB[i].y, h = wA[i].z*k*ss(skip, skip*.55, length(wA[i].xy)); o += vec3(wA[i].xy*(wA[i].w*h*cos(f)), h*sin(f)).xzy; } return o; }
vec4 swellN(vec2 p, float k, float skip){ vec4 o = vec4(0.); for(int i = 0; i < 6; i++){ float l = length(wA[i].xy), f = dot(wA[i].xy, p) - wB[i].x*T + wB[i].y, h = wA[i].z*k*ss(skip, skip*.55, l); o += vec4(wA[i].xy*h*cos(f), h*sin(f), wA[i].w*h*l*l*sin(f)); } return o; }`;
