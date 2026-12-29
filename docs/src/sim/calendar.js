// The year of a fisher. Dates are the real ones of 2026 (handover/research). Correct them here when a new year is announced.
export const RULES = { lake: { from: [4, 25], to: [8, 10], name: 'Kaptai Lake is closed', why: 'The carp are breeding' }, sea: { from: [4, 15], to: [6, 11], name: 'The sea is closed', why: 'Everything is breeding' }, ilish: { from: [10, 8], to: [10, 29], name: 'No ilish', why: 'The mothers are going up the rivers' }, jatka: { from: [11, 1], to: [6, 30], name: 'No young ilish', why: 'Under 25 cm goes back' } };
export const START = [9, 14], DAYS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31], MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'], BN = ['জানুয়ারি', 'ফেব্রুয়ারি', 'মার্চ', 'এপ্রিল', 'মে', 'জুন', 'জুলাই', 'আগস্ট', 'সেপ্টেম্বর', 'অক্টোবর', 'নভেম্বর', 'ডিসেম্বর'];
const num = ([m, d]) => DAYS.slice(0, m - 1).reduce((a, b) => a + b, 0) + d;
/** weeks since the beginning -> { month 1..12, day, year 0.., week } */
export function date(week) { let n = num(START) + week*7; const year = Math.floor((n - 1)/365); n = ((n - 1) % 365) + 1; let m = 0; while (n > DAYS[m]) n -= DAYS[m++]; return { month: m + 1, day: n, year, week, text: `${n} ${MONTHS[m]}` }; }
export const inside = (r, d) => { const a = num(r.from), b = num(r.to), n = num([d.month, d.day]); return a <= b ? n >= a && n <= b : n >= a || n <= b; };
/** is rod and net work allowed on this water now? null, or the rule that closes it */
export const closed = (id, d) => id === 'lake' ? (inside(RULES.lake, d) ? RULES.lake : null) : (inside(RULES.sea, d) ? RULES.sea : null);
/** the last closed day, as people say it and as the board at a landing says it */
export const until = (r) => `${r.to[1]} ${MONTHS[r.to[0] - 1]}`, untilBn = (r) => `${String(r.to[1]).replace(/\d/g, (c) => '০১২৩৪৫৬৭৮৯'[c])} ${BN[r.to[0] - 1]}`;
export const banned = (k, d) => (k === 'ilish' && inside(RULES.ilish, d) ? RULES.ilish : null);
/** on the sea: 'run' while the ilish come in from the deep, 'ban' while their mothers are let through, else null */
export const ilish = (id, d) => id === 'lake' ? null : inside(RULES.ilish, d) ? 'ban' : d.month >= 7 && d.month <= 10 && !closed(id, d) && !(d.month === 10 && d.day > 7) ? 'run' : null;
/** how far the lake lies below its September height, in metres. The power station uses the water through the dry months, and the rain gives it back. At 2 m Bilaichhari is cut off, so 1.5 is the end */
export const lakeLow = (d) => { const n = d.month*100 + d.day; return n < 201 ? .5 : n < 316 ? 1 : n < 621 ? 1.5 : n < 716 ? 1 : n < 825 ? .5 : n < 1216 ? 0 : .5; };
/** what the next nights bring: [{ weeks, rule, opens }], for the page of a landing */
export function ahead(week, far = 6) { const L = []; let was = ['lake', 'coxs'].map((i) => !!closed(i, date(week))); for (let w = 1; w <= far; w++) { const d = date(week + w); ['lake', 'coxs'].forEach((id, i) => { const c = !!closed(id, d); if (c !== was[i]) { L.push({ weeks: w, id: id === 'lake' ? 'lake' : 'sea', opens: !c }); was[i] = c; } }); } return L; }
