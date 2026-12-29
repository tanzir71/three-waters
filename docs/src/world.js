// A water and its land, with no graphics in it: heights, depth, places, what grows where. The physics, the fish and the map use this file too.
import { unpack, heights, trees as grown } from './unpack.js';
export const hash = (a, b = 0, c = 0) => { let h = Math.imul(a | 0, 374761393) ^ Math.imul(b | 0, 668265263) ^ Math.imul(c | 0, 2147483647 ^ 0x5bd1e995); h = Math.imul(h ^ (h >>> 13), 1274126177); return ((h ^ (h >>> 16)) >>> 0)/4294967296; };
export const clamp = (x, a, b) => Math.min(b, Math.max(a, x)), ss = (a, b, x) => { const t = clamp((x - a)/(b - a), 0, 1); return t*t*(3 - 2*t); }, mix = (a, b, t) => a + (b - a)*t;
const get = async (u, k) => { const r = await fetch(u); if (!r.ok) throw Error('Missing ' + u); return r[k](); };
export async function fetchWorld(dir) {
  const [J, hb, tb, fb, sb, mb] = await Promise.all([get(dir + 'world.json', 'json'), unpack(dir + 'height.bin'), unpack(dir + 'trees.bin'), unpack(dir + 'far.bin'), unpack(dir + 'shore.bin'), get(dir + 'mask.png', 'blob')]);
  const bmp = await createImageBitmap(mb, { colorSpaceConversion: 'none' }), cv = new OffscreenCanvas(bmp.width, bmp.height), cx = cv.getContext('2d', { willReadFrequently: true }); cx.drawImage(bmp, 0, 0); return [J, heights(hb), grown(tb), new Float32Array(fb), new Int8Array(sb), cx.getImageData(0, 0, bmp.width, bmp.height)];
}
/** Only the shape, for the map, the ways and far waters: 130 KB instead of 2 MB. The same places have the same heights. */
export async function fetchSmall(dir) { const [J, hb, sb] = await Promise.all([get(dir + 'world.json', 'json'), unpack(dir + 'small.bin'), unpack(dir + 'shore.bin')]), s = heights(hb, 257), h = new Uint16Array(1025*1025); for (let j = 0; j < 1025; j++) { const v = Math.min(255.999, j/4), b = v | 0, q = v - b; for (let i = 0; i < 1025; i++) { const u = Math.min(255.999, i/4), a = u | 0, p = u - a, k = b*257 + a; h[j*1025 + i] = i === 1024 || j === 1024 ? s[Math.min(256, j >> 2)*257 + Math.min(256, i >> 2)] : (s[k]*(1 - p) + s[k + 1]*p)*(1 - q) + (s[k + 257]*(1 - p) + s[k + 258]*p)*q; } } return new World(J, h, null, null, new Int8Array(sb), null); }
export class World {
  constructor(J, h16, trees, far, shore, mask, lazy) { Object.assign(this, { J, far, shore, mask, name: J.name, E: J.extent, N: 1025, cell: 2*J.extent/1024, water: 0, nodes: J.nodes, coast: J.kind === 'coast', solids: [] }); this.cs = 64; this.cw = Math.ceil(2*J.extent/this.cs) + 1; const g = this.build(h16, trees); if (lazy) this.steps = g; else for (const _ of g); }
  *build(h16, trees) { const [lo, hi] = this.J.height, n = h16.length; this.h = new Float32Array(n); for (let i = 0; i < n; i++) { this.h[i] = lo + h16[i]/65535*(hi - lo); if (i % 262144 === 262143) yield; }
    if (!trees) return; const c = trees.n, T = this.trees = { n: c, x: new Float32Array(c), y: new Float32Array(c), z: new Float32Array(c), t: new Uint8Array(c), s: new Float32Array(c), r: new Float32Array(c), c: new Float32Array(c) }; this.cells = new Map();
    for (let i = 0; i < c; i++) { T.x[i] = trees.x[i]/65535*2*this.E - this.E; T.z[i] = trees.z[i]/65535*2*this.E - this.E; T.t[i] = trees.t[i]; T.s[i] = trees.s[i]/100; T.r[i] = hash(i, 11); T.c[i] = hash(i, 12); T.y[i] = this.height(T.x[i], T.z[i]); const k = Math.floor((T.z[i] + this.E)/this.cs)*this.cw + Math.floor((T.x[i] + this.E)/this.cs), q = this.cells.get(k); if (q) q[1] = i + 1; else this.cells.set(k, [i, i + 1]); if (i % 16384 === 16383) yield; } }
  /** height of the land, or of the bed under the water. Outside the sheet there is only deep sea, or hills. */
  height(x, z) { const E = this.E; if (this.coast && (x < -E || x > E || z > E || z < -E)) return -11; const u = clamp((x + E)/this.cell, 0, 1023.999), v = clamp((z + E)/this.cell, 0, 1023.999), i = u | 0, j = v | 0, a = u - i, b = v - j, k = j*1025 + i, h = this.h; return (h[k]*(1 - a) + h[k + 1]*a)*(1 - b) + (h[k + 1025]*(1 - a) + h[k + 1026]*a)*b; }
  /** the still water there: the river below the dam lies lower than the lake */
  level(x, z) { const d = this.J.dam; return d && (z > d[1] || (x < -380 && z > 2700) || (x < -270 && z > 3285)) ? this.J.drop : 0; }
  depth(x, z) { return this.level(x, z) - this.height(x, z); }
  /** metres to the shore, + on water, - on land. Coarse: 1 m steps of 8, good to 1000 m */
  toShore(x, z) { const n = 256, s = this.shore, u = clamp((x + this.E)/(2*this.E)*n, 0, n - .001), v = clamp((z + this.E)/(2*this.E)*n, 0, n - .001), i = u | 0, j = v | 0, a = u - i, b = v - j, k = j*257 + i; return ((s[k]*(1 - a) + s[k + 1]*a)*(1 - b) + (s[k + 257]*(1 - a) + s[k + 258]*a)*b)*8; }
  land(x, z, ch) { const n = this.mask.width - 1, u = clamp((x + this.E)/(2*this.E)*n, 0, n - .001), v = clamp((z + this.E)/(2*this.E)*n, 0, n - .001), i = u | 0, j = v | 0, a = u - i, b = v - j, d = this.mask.data, w = this.mask.width, q = (y, x) => d[(y*w + x)*4 + ch]; return ((q(j, i)*(1 - a) + q(j, i + 1)*a)*(1 - b) + (q(j + 1, i)*(1 - a) + q(j + 1, i + 1)*a)*b)/255; }
  nearest(x, z) { let b = null, bd = 1e9; for (const [n, p] of Object.entries(this.nodes)) { const d = Math.hypot(p.boat[0] - x, p.boat[1] - z); if (d < bd) { bd = d; b = n; } } return { name: b, d: bd }; }
}
