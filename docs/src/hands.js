// Your hands: keys, two thumbs on a phone, or a gamepad. All three press the same keys, so the rest of the game only knows keys.
// kind says what you used last, and the page shows the right names for it: keys, touch or pad.
import { DEV } from '../ui/kit.js';
/** gamepad button -> key. A strikes, B goes back, X changes what you fish with, Y ties up */
const BUTTON = ['Space', 'Escape', 'KeyR', 'KeyE', 'KeyB', 'KeyC', null, null, 'KeyM', 'KeyP', null, null, 'ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight'], EAT = ['Space', 'ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'Tab'];
const curve = (v, dead = .14) => { const a = Math.abs(v); return a < dead ? 0 : Math.sign(v)*Math.pow((a - dead)/(1 - dead), 1.4); };
export class Hands {
  constructor(hud) { this.keys = new Set; this.hit = new Set; this.pad = new Set; this.fingers = new Map; this.stick = 0; this.pull = 0; this.look = [0, 0]; this.changed = null; this.set(matchMedia('(hover: none) and (pointer: coarse)').matches ? 'touch' : 'keys');
    addEventListener('keydown', (e) => { if (!e.repeat) this.hit.add(e.code); this.keys.add(e.code); this.set('keys'); if (EAT.includes(e.code)) e.preventDefault(); }); addEventListener('keyup', (e) => this.keys.delete(e.code)); addEventListener('blur', () => this.drop());
    const at = (e) => document.elementFromPoint(e.clientX, e.clientY)?.closest?.('[data-name^="Pad / "]')?.dataset.name.slice(6) || null;
    addEventListener('pointerdown', (e) => { if (e.pointerType !== 'mouse') this.set('touch'); const c = at(e); if (c) { this.fingers.set(e.pointerId, c); this.hit.add(c); e.preventDefault(); } }, { passive: false });
    // a thumb that slides from left to right changes over without being lifted
    addEventListener('pointermove', (e) => { if (!this.fingers.has(e.pointerId)) return; const c = at(e); if (c && c !== this.fingers.get(e.pointerId)) { this.fingers.set(e.pointerId, c); this.hit.add(c); } }); for (const n of ['pointerup', 'pointercancel']) addEventListener(n, (e) => this.fingers.delete(e.pointerId)); addEventListener('contextmenu', (e) => e.preventDefault()); document.addEventListener('touchmove', (e) => e.preventDefault(), { passive: false }); }
  set(kind) { if (kind !== this.kind) { this.kind = DEV.kind = kind; this.changed?.(); } }
  drop() { this.keys.clear(); this.fingers.clear(); this.pad.clear(); this.stick = this.pull = 0; }
  is(...c) { for (const k of c) { if (this.keys.has(k) || this.pad.has(k)) return true; for (const f of this.fingers.values()) if (f === k) return true; } return false; }
  was(...c) { return c.some((k) => this.hit.has(k)); }
  get turn() { return (this.is('ArrowRight', 'KeyD') ? 1 : 0) - (this.is('ArrowLeft', 'KeyA') ? 1 : 0) || this.stick; }
  get gas() { return (this.is('ArrowUp', 'KeyW') ? 1 : 0) - (this.is('ArrowDown', 'KeyS') ? 1 : 0) || this.pull; }
  /** the gamepad, once a frame. page: a page is open, so the stick walks through it */
  poll(page, now = performance.now()) { const g = [...(navigator.getGamepads?.() || [])].find((p) => p?.connected); this.g = g; if (!g) { if (this.pad.size) this.pad.clear(); this.stick = this.pull = 0; return; } const X = g.axes[0] || 0, Y = g.axes[1] || 0, rt = g.buttons[7]?.value || 0, lt = g.buttons[6]?.value || 0; g.buttons.forEach((b, i) => { const k = BUTTON[i]; if (!k) return; const arrow = k.startsWith('Arrow'); if (b.pressed && !this.pad.has(k)) { this.set('pad'); this.hit.add(k); } if (b.pressed && !(arrow && !page && i > 11 && i < 14)) this.pad.add(k); else this.pad.delete(k); });
    this.stick = page ? 0 : curve(X); this.pull = page ? 0 : rt > .08 || lt > .08 ? rt - lt : 0; this.look = page ? [0, 0] : [curve(g.axes[2] || 0, .2), curve(g.axes[3] || 0, .2)]; if (Math.abs(X) > .3 || Math.abs(Y) > .3 || rt > .3 || lt > .3) this.set('pad');
    if (page) { const k = Math.abs(X) > .55 ? (X > 0 ? 'ArrowRight' : 'ArrowLeft') : Math.abs(Y) > .55 ? (Y > 0 ? 'ArrowDown' : 'ArrowUp') : null; if (!k) this.step = null; else if (this.step?.k !== k || now > this.step.t) { this.hit.add(k); this.step = { k, t: now + (this.step?.k === k ? 130 : 380) }; } } }
  /** weak and strong: 0..1, ms */
  shake(weak, strong, ms) { if (this.kind === 'pad') this.g?.vibrationActuator?.playEffect?.('dual-rumble', { duration: ms, weakMagnitude: weak, strongMagnitude: strong })?.catch?.(() => 0); else if (this.kind === 'touch') navigator.vibrate?.(ms); }
}
