"""Draws the maps the interface uses, from the baked waters: one square picture for each water (map_<id>.jpg) and the whole world (map_world.jpg), and the outline of the water as data.
python draw_maps.py <world folder> <picture folder>"""
import json, os, sys, numpy as np, cv2
AT = dict(lake=(3817.5, -7320), coxs=(0, 0), chars=(-3700, -1000), kuakata=(-8700, 0)); BOX = (-19260, -11240, 7760, 3960)      # the same places as in sim/voyage.js
hexc = lambda s: np.array([int(s[i:i+2], 16) for i in (5, 3, 1)], np.float32)
def sheet(d, name):
    J = json.load(open(f'{d}/{name}/world.json')); h = np.fromfile(f'{d}/{name}/height.bin', np.uint16).reshape(1025, 1025); lo, hi = J['height']; h = lo+h/65535*(hi-lo); E = J['extent']; t = np.linspace(-E, E, 1025); x, z = np.meshgrid(t, t); lv = np.zeros_like(h)
    if name == 'lake': lv = np.where((z > J['dam'][1]) | ((x < -380) & (z > 2700)) | ((x < -270) & (z > 3285)), J['drop'], 0)
    return J, h-lv, E
def paint(d, E, size, coast):
    n = size*2; u = np.linspace(0, 1024, n).astype(np.float32); D = cv2.remap(d.astype(np.float32), *np.meshgrid(u, u), cv2.INTER_CUBIC); px = 2*E/n
    gy, gx = np.gradient(cv2.GaussianBlur(np.maximum(D, 0), (0, 0), 2.0/px*6), px); lit = np.clip(.74+(-gx*.8-gy*.8)*(.9 if not coast else 2.2), .42, 1.25)[..., None]
    k = np.clip(D/(90 if not coast else 26), 0, 1)[..., None]; land = (hexc('#2f4034')*(1-k)+hexc('#5a6650')*k)*lit; q = np.clip(-D/(12 if not coast else 9), 0, 1)[..., None]**.7; water = hexc('#2f7f80')*(1-q)+hexc('#103d49')*q
    a = cv2.GaussianBlur((D < 0).astype(np.float32), (0, 0), 1.1)[..., None]; img = land*(1-a)+water*a; edge = np.exp(-(np.abs(D)/np.maximum(.02, np.hypot(*np.gradient(D, px)))/(px*1.6))**2)[..., None]; img = img*(1-edge*.65)+hexc('#d9e2cf')*edge*.65
    return cv2.resize(np.clip(img, 0, 255).astype(np.uint8), (size, size), interpolation=cv2.INTER_AREA)
if __name__ == '__main__':
    src, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True); W = {}
    for n in AT: J, d, E = sheet(src, n); W[n] = (J, d, E); cv2.imwrite(f'{out}/map_{n}.jpg', paint(d, E, 1024, n != 'lake'), [1, 86])
    x0, z0, x1, z1 = BOX; H = 1800; Wd = round(H*(x1-x0)/(z1-z0)); gx, gz = np.meshgrid(x0+(np.arange(Wd)+.5)/Wd*(x1-x0), z0+(np.arange(H)+.5)/H*(z1-z0)); img = np.zeros((H, Wd, 3), np.float32); img[:] = hexc('#103d49'); 
    zone = np.where((gz < -3660) & (gx > -200), 0, np.where(gx < -5400, 3, np.where(gx < -2200, 2, 1))); land = (gz < -3500) | (gx > 3700) | ((zone == 2) & (gz < -2750)) | (zone == 0); img[land] = hexc('#2c3b31'); rng = np.random.default_rng(3); nz = cv2.resize(cv2.GaussianBlur(rng.random((90, 120)).astype(np.float32), (0, 0), 1.6), (Wd, H), interpolation=cv2.INTER_CUBIC); img *= (1+(nz-.5)[..., None]*.3*land[..., None]); img = cv2.GaussianBlur(img, (0, 0), 16)
    hills = sum(cv2.resize(cv2.GaussianBlur(rng.random((H//k, Wd//k)).astype(np.float32), (0, 0), 1.3), (Wd, H), interpolation=cv2.INTER_CUBIC)*w for k, w in ((60, 9.), (28, 5.), (13, 2.4))); hy, hx = np.gradient(cv2.GaussianBlur(hills, (0, 0), 2)); east = np.clip((gx+3500)/6000, 0, 1)*cv2.GaussianBlur(land.astype(np.float32), (0, 0), 16)      # made-up hills under everything beyond the sheets, so no sheet ends in a straight line
    img = img*(1+np.clip(-hx-hy, -.5, .5)*1.5*east)[..., None]+hexc('#1a2417')*(east*.55)[..., None]
    for i, n in ((3, 'kuakata'), (2, 'chars'), (1, 'coxs'), (0, 'lake')):
        J, d, E = W[n]; P = cv2.imread(f'{out}/map_{n}.jpg').astype(np.float32); mx = ((gx-AT[n][0]+E)/(2*E)*1024-.5).astype(np.float32); mz = ((gz-AT[n][1]+E)/(2*E)*1024-.5).astype(np.float32); q = cv2.remap(P, mx, mz, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); near = np.maximum(np.abs(gx-AT[n][0]), np.abs(gz-AT[n][1]))-E; f = np.clip(-near/(1500 if i == 0 else 900), 0, 1); a = f*f*(3-2*f)*cv2.GaussianBlur((zone == i).astype(np.float32), (0, 0), 9); a = np.clip(a, 0, 1)[..., None]*1.0; img = img*(1-a)+q*a
    cv2.imwrite(f'{out}/map_world.jpg', np.clip(img, 0, 255).astype(np.uint8), [1, 88]); json.dump(dict(box=BOX, at=AT, E={n: W[n][2] for n in W}, nodes={n: {k: [v['x'], v['z']] for k, v in W[n][0]['nodes'].items()} for n in W}, dam=W['lake'][0]['dam']), open(f'{out}/maps.json', 'w')); print('maps drawn', Wd, H)
