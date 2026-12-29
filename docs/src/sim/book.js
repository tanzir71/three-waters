// What the fish book knows about a kind: your best one at once, what it likes after three of them. A fish that goes back tells you everything the first time.
import { FISH, BAIT } from './species.js'; import { PLACES } from './places.js'; import { MONTHS, date } from './calendar.js';
const WATER = { open: 'open water', deep: 'deep holes', edge: 'the edge of the bank', stumps: 'drowned trees', weed: 'weed', ghat: 'the steps of a landing', river: 'the river', bar: 'sand bars', reef: 'stones', mangrove: 'mangrove roots', stakes: 'stake nets', birds: 'the water under birds', buoy: 'buoys', surf: 'the surf', far: 'the far water', sea: 'the open sea' };
const SHEET = { lake: 'on the lake', kuakata: 'off Kuakata', chars: 'between the chars', coxs: 'off Cox\u2019s Bazar' }, list = (L, and = 'and') => L.length < 2 ? L.join('') : L.slice(0, -1).join(', ') + ' ' + and + ' ' + L.at(-1), up = (s) => s[0].toUpperCase() + s.slice(1);
/** where you caught it: 'lake:Balukhali' -> at Balukhali */
export const spotOf = (at) => { if (!at) return ''; const [id, k] = at.split(':'), p = k && PLACES[id]?.[k]; return p ? 'near ' + p.name.replace(/^The /, 'the ') : SHEET[id] || ''; };
const how = (h) => BAIT[h] ? 'with ' + (h === 'dough' ? 'dough' : h === 'worm' ? 'a worm' : 'a ' + BAIT[h].name.toLowerCase()) : h === 'throw' ? 'in the throw net' : h === 'long' ? 'in the long net' : '';
/** the best one: where, when and with what */
export const best = (L) => up([spotOf(L.bestAt), L.bestWeek != null ? 'on ' + date(L.bestWeek).text : '', how(L.how)].filter(Boolean).join(', '));
export const known = (k, L) => (L?.n || 0) >= (FISH[k].free ? 1 : 3);
/** what it likes, once you know. Else how many more it takes */
export function likes(k, L) { const F = FISH[k]; if (!known(k, L)) { const n = 3 - (L?.n || 0); return `Catch ${n === 1 ? 'one more' : n === 2 ? 'two more' : 'three more'}, and you know what it likes.`; }
  const W = Object.entries(F.where).sort((a, b) => b[1] - a[1]).slice(0, 2).map((q) => WATER[q[0]] || q[0]), B = Object.entries(F.bait || {}).filter((q) => q[1] >= .5).sort((a, b) => b[1] - a[1]).map((q) => BAIT[q[0]].name.toLowerCase()), M = F.months;
  return `Likes ${list(W)}. ${F.net ? 'Only nets catch it.' : `Takes ${list(B, 'or')}.`} ${M ? `Best from ${MONTHS[M[0] - 1]} to ${MONTHS[M[1] - 1]}.` : 'Here all year.'}`; }
