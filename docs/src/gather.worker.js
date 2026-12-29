// The gardener: works out what grows near the boat, in its own thread, so the picture never waits for it.
import { gather } from './gather.js'; import { World } from './world.js';
const places = new Map;
onmessage = ({ data: d }) => { if (d.drop) return void places.delete(d.drop); if (d.place) { const w = Object.assign(Object.create(World.prototype), d.w), out = {}; for (const [k, cap] of d.caps) out[k] = { P: new Float32Array(cap*4), R: new Float32Array(cap*4), cap, n: 0 }; places.set(d.place, { data: { w, kinds: d.kinds, cover: d.cover }, out }); return; }
  const p = places.get(d.id); if (!p) return; gather(p.data, d.q, d.x, d.z, d.fx, d.fz, p.out); const L = [], T = []; for (const k in p.out) { const o = p.out[k], P = o.P.slice(0, o.n*4), R = o.R.slice(0, o.n*4); L.push([k, o.n, o.front, P, R]); T.push(P.buffer, R.buffer); } postMessage({ id: d.id, seq: d.seq, L }, T); };
