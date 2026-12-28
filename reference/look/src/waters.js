// How each water looks. Numbers only: change these before touching a shader. Colours are what you see on screen.
const h = (s) => [1, 3, 5].map((i) => parseInt(s.slice(i, i + 2), 16)/255);
const RAIN = { solar: .62, sun: h('#ffd2a0'), glow: .42, sky: [.86, .86, .84], hazeNear: h('#606a68'), hazeFar: h('#b0b2aa'), haze: .0036, hazeLow: .55, wet: 1, wind: 1.35, warmth: .10, skyTex: 'rain', skyTone: [1.0, .99, .96], skyGain: .95, sunHeight: 27, cool: 0 };
const WARM = { solar: .92, glow: .94, sun: h('#ffd096'), sky: [.63, .675, .725], hazeNear: h('#9d9c93'), hazeFar: h('#d9d1c1'), haze: .00042, hazeLow: .22, wet: 0, wind: .85, warmth: 1, sunHeight: 25, skyGain: 1, cool: 1 };
export const WATERS = {
  lake: { title: 'Kaptai Lake', native: 'কাপ্তাই হ্রদ', town: 'Rangamati', ...WARM, skyTex: 'lake', skyTone: [.97, 1, 1.02], sunAz: 212, haze: .00050, hazeLow: .55, hazeNear: h('#92978f'), hazeFar: h('#d2cbbd'),
    A: 'litter', tA: h('#57502f'), B: 'grass', tB: h('#566232'), rock: 'redmud', tC: h('#8a5a3c'), rockAt: .30, crop: 0, farA: h('#5f7a56'), farB: h('#6d7c62'), leaf: [.84, .92, .78],
    shoreTex: 'redmud', tS: h('#8c6548'), beach: [2.3, .8, .25], deep: h('#264f4d'), shore: h('#5b7b63'), murk: .42, surf: 0, sea: .055, long: .55, chop: .62, waveDir: .5, open: 0,
    cover: [['grass', .62, 0, .95, 30], ['fern', 1.9, 1, .9, 36], ['shrub', 2.6, 8, .7, 46], ['hyacinth', 1.5, 4, .8, 70]] },
  kuakata: { title: 'Kuakata', native: 'কুয়াকাটা', town: 'Kuakata', ...WARM, skyTex: 'delta', skyTone: [.98, 1, 1.0], sunAz: 232, haze: .00060, hazeNear: h('#a4a298'), hazeFar: h('#ddd4c4'),
    A: 'litter', tA: h('#6a5a3c'), B: 'grass', tB: h('#6c7440'), rock: 'clay', tC: h('#8d7d63'), rockAt: .7, crop: 1, farA: h('#7f9574'), farB: h('#8a9a78'), leaf: [.92, .97, .82],
    shoreTex: 'sand', tS: h('#9d8a6c'), beach: [1.75, 1, .8], deep: h('#426361'), shore: h('#918c6d'), murk: .95, surf: 1, sea: .24, long: .9, chop: .95, waveDir: .15, open: 1,
    cover: [['grass', .62, 0, .95, 30], ['drygrass', .8, 7, .6, 34], ['shrub', 3.6, 8, .4, 46], ['paddy', .9, 3, .8, 42]] },
  chars: { title: 'The chars', native: 'চর', town: 'Nijhum Dwip', ...WARM, skyTex: 'char', skyTone: [1.0, .99, .94], sunAz: 228, haze: .00070, hazeNear: h('#a4a298'), hazeFar: h('#ddd4c3'),
    A: 'litter', tA: h('#64573b'), B: 'grass', tB: h('#6f7842'), rock: 'clay', tC: h('#8d7d63'), rockAt: .8, crop: 0, farA: h('#7f9574'), farB: h('#8a9a78'), leaf: [.88, .96, .80],
    shoreTex: 'clay', tS: h('#8c7c60'), beach: [1.6, 1, .5], deep: h('#406463'), shore: h('#8c8a6b'), murk: .85, surf: .7, sea: .26, long: 1, chop: 1, waveDir: .1, open: 1,
    cover: [['grass', .62, 0, .95, 30], ['drygrass', .8, 7, .7, 34], ['shrub', 3.6, 8, .4, 46]] },
  coxs: { title: "Cox's Bazar", native: 'কক্সবাজার', town: "Cox's Bazar", ...WARM, skyTex: 'sea', skyTone: [1, 1, 1], sunAz: 246, haze: .00045, hazeNear: h('#999d98'), hazeFar: h('#d8d1c4'),
    A: 'litter', tA: h('#5f5233'), B: 'grass', tB: h('#626d38'), rock: 'laterite', tC: h('#8f684a'), rockAt: .34, crop: 0, farA: h('#647e56'), farB: h('#7a8560'), leaf: [.86, 1.02, .80],
    shoreTex: 'sand', tS: h('#b59f7d'), beach: [1.9, 1, 1], deep: h('#2a5a66'), shore: h('#759a86'), murk: .30, surf: 1, sea: .34, long: 1.15, chop: 1, waveDir: 1.35, open: 1,
    cover: [['grass', .62, 0, .9, 30], ['drygrass', .8, 7, .6, 34], ['shrub', 3.2, 8, .5, 46]] } };
/** Two skies and nothing in between: full light at about four, or real rain. Rain also makes the sea. */
export const weather = (id, rain) => { const L = WATERS[id]; if (!rain) return L; const low = h(id === 'lake' ? '#1f3f3c' : id === 'coxs' ? '#2f4c50' : '#3b534c'), sh = L.shore.map((v, i) => v*[.72, .78, .84][i]); return { ...L, ...RAIN, haze: id === 'lake' ? .0042 : .0030, sunAz: L.sunAz, deep: low, shore: sh, sea: id === 'lake' ? .13 : L.sea*2.5, chop: id === 'lake' ? 1.05 : 1.45, rain: true }; };
/** The boats. top: metres a second. grip: how fast it answers the rudder. hold: kilograms of fish. draught in metres. */
/** Between sun and rain: every number on its way from one to the other. Three seconds, never a place to stay in. The length and direction of the waves never change here, only their height, or the sea would slide away under the boat */
export const between = (a, b, k) => { if (k <= 0) return a; if (k >= 1) return b; const L = { ...a }; for (const n in b) { if (typeof b[n] === 'number' && typeof a[n] === 'number') L[n] = a[n] + (b[n] - a[n])*k; else if (Array.isArray(b[n]) && typeof b[n][0] === 'number' && a[n]) L[n] = b[n].map((v, i) => a[n][i] + (v - a[n][i])*k); } L.long = a.long; L.waveDir = a.waveDir; L.skyTex = k < .5 ? a.skyTex : b.skyTex; L.veil = Math.max(0, 1 - Math.abs(k - .5)*2.4); return L; };
export const BOATS = {
  dingi: { name: 'Dingi', native: 'ডিঙি', from: 'Kaptai Lake', top: 7.6, pull: 1.5, grip: 1.15, mass: 340, draught: .34, hold: 60, hull: [.56, 3.45, .5], sail: .5, line: 'Light, narrow, first to turn', snd: [.5, 74, .55], pose: 'sit' },
  bara: { name: 'Bara nouka', native: 'বড় নৌকা', from: 'Kaptai Lake', top: 8.4, pull: 1.0, grip: .62, mass: 1500, draught: .48, hold: 260, hull: [.92, 5.3, .7], sail: 1.1, line: 'Long, steady, a roof for the rain', snd: [.5, 58, .70], pose: 'sit' },
  nouka: { name: 'Beach nouka', native: 'নৌকা', from: 'Kuakata', top: 9.4, pull: 1.35, grip: .92, mass: 900, draught: .42, hold: 160, hull: [.86, 3.6, .8], sail: .9, line: 'Goes out through the surf', snd: [.5, 66, .65], pose: 'stand' },
  moon: { name: 'Moon boat', native: 'চাঁদ নৌকা', from: "Cox's Bazar", top: 10.2, pull: 1.25, grip: .80, mass: 2700, draught: .50, hold: 300, hull: [1.16, 3.45, 1.1], sail: 1.6, line: 'Rides over what others go through', snd: [.5, 62, .72], pose: 'sit' },
  sampan: { name: 'Sampan', native: 'সাম্পান', from: 'The south-east', top: 8.8, pull: 1.4, grip: 1.0, mass: 760, draught: .38, hold: 120, hull: [.80, 3.55, .8], sail: .9, line: 'High bow, easy in a harbour', snd: [.5, 70, .60], pose: 'stand' },
  trawler: { name: 'Sea trawler', native: 'ট্রলার', from: 'Fishery Ghat', top: 11.6, pull: .85, grip: .46, mass: 9000, draught: .95, hold: 900, hull: [1.58, 6.6, 1.5], sail: 2.2, line: 'Slow to turn, hard to stop, home in any sea', snd: [.5, 48, .95], pose: 'stand' } };
