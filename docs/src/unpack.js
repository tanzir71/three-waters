// The packed files of the game: plain deflate, which every browser and Node can open. handover/tools/pack.mjs writes them. No graphics in here.
export async function inflate(buf) { return (await new Response(new Blob([buf]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).arrayBuffer()); }
export const get = async (u) => { const r = await fetch(u); if (!r.ok) throw Error('Missing ' + u); return r.arrayBuffer(); };
export const unpack = async (u) => inflate(await get(u));
/** Heights, n by n, 16 bits. Each one is stored as how far it lies from what its three neighbours promise, low bytes first, then high bytes. */
export function heights(buf, n = 1025) { const b = new Uint8Array(buf), c = n*n, h = new Uint16Array(c); for (let j = 0, i = 0; j < n; j++) for (let k = 0; k < n; k++, i++) { const z = b[i] | b[c + i] << 8, d = (z >>> 1) ^ -(z & 1), a = k ? h[i - 1] : 0, u = j ? h[i - n] : 0, q = k && j ? h[i - n - 1] : 0; h[i] = (k && j ? a + u - q : a + u) + d; } return h; }
/** What grows where: columns of x and z (each as the step from the one before), kind and size. Turn and colour are chance, so they are made here and not stored. */
export function trees(buf) { const b = new Uint8Array(buf), c = b.length/6, x = new Uint16Array(c), z = new Uint16Array(c), col = (o, to) => { let v = 0; for (let i = 0; i < c; i++) { const q = b[o + i] | b[o + c + i] << 8; v = (v + ((q >>> 1) ^ -(q & 1))) & 65535; to[i] = v; } }; col(0, x); col(c*2, z); return { n: c, x, z, t: b.slice(c*4, c*5), s: b.slice(c*5, c*6) }; }
