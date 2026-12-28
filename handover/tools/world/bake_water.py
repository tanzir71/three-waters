"""python3 bake_water.py <out folder> [names]   Real land and water -> the sheets the game loads. Needs numpy, scipy, opencv-python, rasterio and a network the first time (cached in ./cache).
Elevation: Terrain Tiles (Mapzen, AWS Open Data). Surface water: JRC Global Surface Water 2021. Ground type: ESA WorldCover 2021.
Per water: height.bin (1025 x 1025 uint16, bed and land in one), mask.png (513, R fields, G forest, B wet), trees.bin, far.bin (the hills outside), shore.bin (257 x 257 int8, 8 m a step: distance to the shore), world.json."""
import os, sys, json, math, tempfile, urllib.request, numpy as np, cv2
os.environ.setdefault('GDAL_DISABLE_READDIR_ON_OPEN', 'EMPTY_DIR')
from scipy.ndimage import map_coordinates, gaussian_filter, distance_transform_edt as edt, label
from waters import W
N = 1025; HERE = os.path.dirname(os.path.abspath(__file__)); CACHE = os.environ.get('BAKE_CACHE', HERE+'/cache'); os.makedirs(CACHE, exist_ok=True)
TREES = ['forest_a', 'forest_b', 'shade', 'bamboo', 'areca', 'banana', 'teak', 'hijal', 'acacia', 'euphorbia', 'eucalyptus', 'erica', 'prosopis', 'lobelia', 'coconut', 'fever', 'shrub', 'thorn', 'heath']
GSW = '/vsicurl/https://storage.googleapis.com/global-surface-water/downloads2021/occurrence/occurrence_90E_30Nv1_4_2021.tif'
WC = '/vsicurl/https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/map/ESA_WorldCover_10m_2021_v200_N21E090_Map.tif'
S = lambda a, b, x: (lambda t: t*t*(3-2*t))(np.clip((np.asarray(x, float)-a)/(b-a), 0, 1))
def tile(z, x, y):
    f = f'{CACHE}/{z}_{x}_{y}.png'
    if not os.path.exists(f): open(f, 'wb').write(urllib.request.urlopen(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png', timeout=60).read())
    a = cv2.imread(f)[..., ::-1].astype(np.float64); return a[..., 0]*256+a[..., 1]+a[..., 2]/256-32768
def dem(lat, lon, half, n, z):
    m = 40075016.686/2**z/256; r = math.radians(lat); cx = (lon+180)/360*2**z*256; cy = (1-math.asinh(math.tan(r))/math.pi)/2*2**z*256; k = half/(m*math.cos(r)); x0, x1, y0, y1 = [int(math.floor(v/256)) for v in (cx-k-2, cx+k+2, cy-k-2, cy+k+2)]
    A = np.vstack([np.hstack([tile(z, x, y) for x in range(x0, x1+1)]) for y in range(y0, y1+1)]); t = np.linspace(-k, k, n); yy, xx = np.meshgrid(cy-y0*256+t, cx-x0*256+t, indexing='ij'); return map_coordinates(A, [yy, xx], order=1, mode='nearest')
def raster(name, url, lat, lon, half, n, order):
    """n x n samples of a lat-lon raster over the square"""
    f = f'{CACHE}/{name}.npz'; dy = half*1.03/110700; dx = dy/math.cos(math.radians(lat))
    if not os.path.exists(f):
        import rasterio; from rasterio.windows import from_bounds
        ca = os.environ.get('CURL_CA_BUNDLE') or os.environ.get('SSL_CERT_FILE'); env = dict(GDAL_CURL_CA_BUNDLE=ca, CURL_CA_BUNDLE=ca) if ca else {}
        with rasterio.Env(**env), rasterio.open(url) as s: np.savez_compressed(f, a=s.read(1, window=from_bounds(lon-dx, lat-dy, lon+dx, lat+dy, s.transform), boundless=True, fill_value=0))
    a = np.load(f)['a']; t = (np.arange(n)+.5)/n*2*half-half; v = (1-(t/110700+dy)/(2*dy)); v = (dy+t/110700)/(2*dy)*a.shape[0]-.5; u = (dx+t/(110700*math.cos(math.radians(lat))))/(2*dx)*a.shape[1]-.5   # rows run north to south
    yy, xx = np.meshgrid(v, u, indexing='ij'); return map_coordinates(a.astype(np.float32), [yy, xx], order=order, mode='nearest')
def noise(n, E, wave, oct, rng):
    o = np.zeros((n, n), np.float32); a = 1
    for i in range(oct): k = max(3, int(2*E/wave*2**i)); o += a*cv2.resize(rng.normal(size=(k, k)).astype(np.float32), (n, n), interpolation=cv2.INTER_CUBIC); a *= .5
    return o/o.std()
def bake(name, out):
    r = W[name]; E = r['E']; C = 2*E/(N-1); half = r['half']; q = half/E; rng = np.random.default_rng(sum(map(ord, name))); d = f'{out}/{name}'; os.makedirs(d, exist_ok=True); hill = r['kind'] == 'hill'
    to = lambda la, lo: ((lo-r['lon'])*111320*math.cos(math.radians(r['lat']))/q, -(la-r['lat'])*110700/q)
    # ---- where the water is, four times finer than the height grid
    F = 4*(N-1); wc = np.round(raster(name+'_wc', WC, r['lat'], r['lon'], half, F, 0)).astype(np.uint8); g = raster(name+'_gsw', GSW, r['lat'], r['lon'], half, F, 1); g = np.where(g > 100, 100, g)
    water = (g > r['gsw']) | ((wc == 80) & (g > 12)) | (wc == 0)
    gx = (np.arange(F)+.5)/F*2*E-E; X4, Z4 = np.meshgrid(gx, gx); f4 = 2*E/F
    def line(pts, w):                                                   # a channel w metres wide
        m = np.zeros((F, F), np.uint8); p = np.round((np.asarray(pts, float)+E)/f4).astype(np.int32); cv2.polylines(m, [p.reshape(-1, 1, 2)], False, 1, max(1, int(w/f4)), cv2.LINE_8); return m > 0
    nodes = {n: (*to(v[0], v[1]), v[2]) for n, v in r['nodes'].items()}; nodes.update(r.get('fold', {})); extra = {}
    if name == 'lake':                                                  # the dam, and the river below it to the misty gorge
        dam = to(22.4950, 92.2250); below = Z4 > dam[1]-30; river = np.array([to(*p) for p in ((22.4925, 92.2215), (22.4955, 92.2165), (22.4990, 92.2050), (22.4960, 92.1960), (22.5010, 92.1880), (22.5055, 92.1760), (22.5080, 92.1650), (22.5030, 92.1560), (22.4985, 92.1510))]); extra['dam'] = [round(dam[0]), round(dam[1])]
    if not hill: water |= (X4 < -.6*E) & (Z4 > .6*E)                      # no data in that corner, only sea
    lab, k = label(water); size = np.bincount(lab.ravel()); water = water & (size[lab] > 900)                                              # ponds go
    lab, k = label(~water); size = np.bincount(lab.ravel()); water = water | (size[lab] < (110 if hill else 1500))                          # and specks that were boats
    if name == 'lake':
        # the river: from the real surface-water line, made at least 64 m wide, then led to the gate
        low = g.copy(); m = (np.abs(X4-dam[0]) < 60) & (Z4 > dam[1]-40) & (Z4 < dam[1]+60)
        riv = (g > 30) & (Z4 > 2650) & (X4 < dam[0]-20) & ~((X4 > -900) & (Z4 < 2950)); lab, k = label(riv); s = np.bincount(lab.ravel()); s[0] = 0; riv = lab == s.argmax(); skel = riv; w0 = edt(riv)*f4
        riv = edt(~riv)*f4 < 26; gate = r['gate']['x']; ends = np.argwhere(riv & (Z4 < 3400)); ends = ends[ends[:, 1].argsort()[:200]].mean(0); ex, ez = X4[0, int(ends[1])], Z4[int(ends[0]), 0]; zz = np.linspace(ez, E, 60); path = np.stack([ex+(gate-ex)*S(ez, 3470, zz), zz], 1)
        cut = (Z4 > ez) & (X4 < ex+260); riv = (riv & ~cut) | line(path[path[:, 1] > 3430], 64) | line(path[path[:, 1] < 3450], 88) | line([(dam[0]-34, dam[1]+44), (dam[0]-60, dam[1]+72), river[1], river[2]], 76); 
        extra['river'] = True; water = (water & ~((X4 < dam[0]+300) & (Z4 > dam[1]-14)) & ~((X4 < -700) & (Z4 > 2650))) ; lab, k = label(water); s = np.bincount(lab.ravel()); s[0] = 0; water = lab == s.argmax()
        # every named place can be reached: where the real passage is thinner than a boat needs, it is opened to 78 m along its own middle
        from skimage.graph import MCP_Geometric
        w8 = cv2.resize(water.astype(np.uint8), (N-1, N-1), interpolation=cv2.INTER_AREA) if False else cv2.resize(water.astype(np.float32), (N-1, N-1), interpolation=cv2.INTER_AREA) > .25; room = edt(w8)*C; mcp = MCP_Geometric(np.where(w8, 1+6*np.maximum(0, 1-room/45), 400.)); ij = lambda n: (int((nodes[n][1]+E)/C), int((nodes[n][0]+E)/C)); near = lambda q: tuple(np.argwhere(w8)[np.argmin(((np.argwhere(w8)-np.array(q))**2).sum(1))]); start = near(ij('ReserveBazar')); mcp.find_costs([start])
        for n in ('Shuvolong', 'ShuvolongFall', 'Berannye', 'Bilaichhari', 'IslandKitchen', 'Jibtali', 'KaptaiJetty', 'HangingBridge', 'Bargee', 'Balukhali', 'Tabalchhari'): water = water | line([(-E+(j+.5)*C, -E+(i+.5)*C) for i, j in mcp.traceback(near(ij(n)))], 78)
        water &= ~((X4 < dam[0]+300) & (Z4 > dam[1]-14))
        lakew = water.copy(); water = water | riv
        # the dam itself: 30 m thick, straight, right across
    if r.get('gate') and r['gate']['side'] == 'north':
        gx0 = r['gate']['x']; zz = np.linspace(-E, -E+520, 40); w = 64+(zz+E-360 > 0)*(zz+E-360)*2.2; keep = np.zeros_like(water); 
        for z, ww in zip(zz, w): keep |= (np.abs(Z4-z) < 8) & (np.abs(X4-gx0) < ww/2)
        water = np.where(Z4 < -E+505, keep, water)
    for pts in r.get('carve', ()): water = water | line(pts, 78)                 # channels that are thinner than the map can see
    if 'CharBijoy' in nodes: x, z = nodes['CharBijoy'][:2]; dd = np.hypot((X4-x)/330, (Z4-z)/120)+.22*cv2.resize(noise(65, E, 500, 2, rng), (F, F), interpolation=cv2.INTER_CUBIC)*.4; water &= dd > 1
    sd = (edt(water)-edt(~water))*f4; sd = cv2.GaussianBlur(sd.astype(np.float32), (0, 0), 2.2); sd = np.pad(sd, 2, mode='edge'); t = np.linspace(-E, E, N); u = (t+E)/f4+1.5; yy, xx = np.meshgrid(u, u, indexing='ij'); sd = map_coordinates(sd, [yy, xx], order=1).astype(np.float32)       # + water, - land, game metres
    x_, z_ = np.meshgrid(t, t); nz = noise(N, E, 60, 3, rng); nb = noise(N, E, 420, 3, rng)
    # ---- land
    H = (gaussian_filter(dem(r['lat'], r['lon'], half, N, 13), 1.0)-r['level'])*r['lift']; ld = np.maximum(0, -sd)
    if hill: land = .10+np.minimum(ld*.62, 3.2+ld*.05)*(1+.25*nz*S(4, 30, ld))+np.maximum(0, H-3)*S(6, 90, ld)+1.2*nb*S(20, 120, ld)
    else: land = .05+1.65*S(0, 34, ld)+.5*S(30, 70, ld)+.16*nz*S(20, 60, ld)+.35*nb*S(40, 140, ld)+np.maximum(0, H-3.4)*S(30, 150, ld)*1.0
    if not hill: land = np.where(land < .3+1.2*S(12, 50, ld), .3+1.2*S(12, 50, ld)*1.0+.05*nz, land)*1.0
    # ---- bed
    sl, dmax = r['deep']; wd = np.maximum(0, sd); bed = -(np.minimum(wd*sl, 1.2 if hill else .5)+(dmax*(1-np.exp(-np.maximum(0, wd-(1.2 if hill else .5)/sl)*sl/dmax))))*(1+.12*nb*S(20, 120, wd))
    if not hill: bed = np.minimum(-.15*S(0, 6, wd), bed+(.9 if name != 'coxs' else .5)*np.clip(nb-.4, 0, 1.2)*S(60, 200, wd)*S(9, 3, -bed))   # sandbars
    if not hill:                                                        # rivers and tidal creeks are deeper than the open shallows
        w2 = (sd > 0).astype(np.uint8); rr = int(130/C); op = cv2.morphologyEx(np.pad(w2, rr*2, mode='edge'), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (rr*2+1, rr*2+1)))[rr*2:-rr*2, rr*2:-rr*2]; ch = gaussian_filter((w2 & (1-op)).astype(np.float32), 2)
        bed = np.minimum(bed, -np.minimum(wd*.11, 3.2)*np.clip(ch*1.6, 0, 1))
    for pts in r.get('carve', ()):                                      # and deep enough to sail
        qd = np.full(sd.shape, 1e9)
        for (ax, az), (bx, bz) in zip(pts, pts[1:]): u = np.clip(((x_-ax)*(bx-ax)+(z_-az)*(bz-az))/((bx-ax)**2+(bz-az)**2), 0, 1); qd = np.minimum(qd, np.hypot(x_-ax-u*(bx-ax), z_-az-u*(bz-az)))
        bed = np.minimum(bed, -3.1*S(38, 16, qd))
    h = np.where(sd > 0, bed, land)
    lv = np.zeros_like(h)
    if name == 'lake':                                                  # the river lies 13 m lower than the lake
        drop = -13.0; dz = dam[1]; rs = cv2.resize(riv.astype(np.float32), (N, N), interpolation=cv2.INTER_AREA); rd = edt(rs < .5)*C; isr = (rd < 26) & (sd > 0) & river_side(x_, z_, dz-10); extra['drop'] = drop
        rdist = edt(~isr)*C; val = drop+.1+np.minimum(rdist*.75, 5+rdist*.10); w = S(330, 40, rdist)*(1-S(-6, 26, 0*rdist)*0); south = river_side(x_, z_, dz+8); h = np.where(isr, drop-np.minimum(6, 1+wd*.3), np.where(south & (sd <= 0), np.minimum(h, val*w+h*(1-w)), h))
        # embankment dam
        L = 95; on = (np.abs(x_-dam[0]) < L+40) & (np.abs(z_-dz) < 60); crest = 2.6; up = crest-np.maximum(0, np.abs(z_-dz)-5)*.55; h = np.where(on & (z_ > dz-26) & (z_ < dz+40), np.maximum(up, np.where(z_ > dz, drop-1, h)), h); extra['trolley'] = [round(dam[0]-34), round(dz-30), round(dam[0]-34), round(dz+34)]
        # tail water: from the dam foot into the river
        p = np.array([[dam[0]-34, dz+30], [dam[0]-60, dz+70], river[1]]); 
        for a, b in zip(p, p[1:]):
            for s_ in np.linspace(0, 1, 60): c = a+(b-a)*s_; m = np.hypot(x_-c[0], z_-c[1]); h = np.where((m < 30) & (z_ > dz+27), np.minimum(h, drop-3.2*S(30, 14, m)*S(dz+27, dz+38, z_)), h)
    if name == 'lake':                                                  # a ridge where a lake inlet comes within 60 m of the river, so the two levels never meet
        rg = np.maximum(S(-500, -455, x_)*S(-290, -330, x_)*S(3125, 3160, z_)*S(3304, 3284, z_), S(-500, -455, x_)*S(-250, -282, x_)*S(3252, 3270, z_)*S(3304, 3284, z_))*S(26, 52, rdist); h = np.where(rg > .001, np.maximum(h, -14+(17.5+1.2*nz)*rg), h)
    # the far side of every sheet that faces open sea goes down to the same depth, so sheets can lie side by side
    if not hill:
        edge = E-np.maximum(np.abs(x_), np.abs(z_)); open_ = S(120, 420, wd); h = np.where(sd > 0, h*(1-S(520, 60, edge)*open_)+(-11.0)*S(520, 60, edge)*open_, h)
    # straight, equal ends for the misty pass: 64 m of water between the same two banks
    if r.get('gate'):
        gd = r['gate']; side = gd['side']; s_ = (z_-(E-360)) if side == 'south' else (360-(z_+E))+0; s_ = (z_-(E-360)) if side == 'south' else (z_+E+0)   # metres along the pass, southwards
        a = np.abs(x_-gd['x']); qq = 2*np.pi*(z_ % 60)/60 if False else 2*np.pi*((z_-(E if side == 'south' else -E)) % 60)/60; wv = .5*np.sin(qq*2+np.sign(x_-gd['x']))+.3*np.sin(qq*5+a*.21); base = extra.get('drop', 0)
        prof = np.where(a < 32, base-3.4*S(32, 14, a), base+.1+np.minimum((a-32)*.55, 7+(a-32)*.08)*(1+.16*wv)); k = (S(E-420, E-330, z_) if side == 'south' else S(-E+420, -E+330, z_))*S(420, 130, a); h = h*(1-k)+prof*k; extra['gate'] = dict(side=side, x=gd['x'], y=base, skin=gd['skin'])
    # rim, so that nobody sees the end of the land
    if hill: edge = E-np.maximum(np.abs(x_), np.abs(z_)); h = h+np.where(sd < -10, 26*S(260, 30, edge)*S(10, 80, ld), 0)*(1-(k if r.get('gate') else 0))
    # ---- named places: to the nearest shore with room for a boat
    wl = lambda x, z: extra['drop'] if name == 'lake' and river_side(x, z, extra['dam'][1]) else 0
    at = lambda A, x, z: float(map_coordinates(A, [[(z+E)/C], [(x+E)/C]], order=1, mode='nearest')[0]); NN = {}
    G = np.stack(np.gradient(gaussian_filter(sd, 3), C), -1)            # points to deeper water
    big, k = label((h < -.9) & (sd > 6)); s = np.bincount(big.ravel()); s[0] = 0; main = big == s.argmax(); reach = edt(~main)*C < (40 if hill else 110)
    for n, (x, z, kind) in nodes.items():
        dd = np.hypot(x_-x, z_-z)+np.where((np.abs(sd) < 5) & (np.abs(x_) < E-150) & (np.abs(z_) < E-150) & reach, 0, 1e6); j, i = np.unravel_index(dd.argmin(), dd.shape); gv = G[j, i]/max(1e-6, np.hypot(*G[j, i])); X, Z = x_[j, i], z_[j, i]; b = [X, Z]
        along = (x_-X)*gv[1]+(z_-Z)*gv[0]; side_ = np.abs((x_-X)*gv[0]-(z_-Z)*gv[1]); want = -1.7*S(8, 26, along)*S(30, 12, side_)*S(330, 250, along); lvl = wl(X, Z)
        if kind not in ('mangrove', 'fall'): h = np.where((sd > 0) & (h > lvl+want), lvl+want, h)     # the boats keep their own way in open
        for s_ in range(6, 260, 4):                                       # out to where a boat floats
            b = [X+gv[1]*s_, Z+gv[0]*s_]
            if at(h, *b) < lvl-1.2: break
        moved = math.hypot(X-x, Z-z); NN[n] = dict(x=round(float(X), 1), z=round(float(Z), 1), kind=kind, face=round(math.atan2(gv[1], gv[0]), 3), boat=[round(float(b[0]), 1), round(float(b[1]), 1)]); print(f'   {n:15s} {kind:9s} moved {moved:5.0f} m, boat floats {s_} m out')
    # ---- masks
    c1 = cv2.resize((wc == 40).astype(np.float32), (513, 513), interpolation=cv2.INTER_AREA); c2 = cv2.resize(((wc == 10) | (wc == 95) | ((wc == 20)*hill)).astype(np.float32), (513, 513), interpolation=cv2.INTER_AREA); c3 = cv2.resize(((wc == 90) | (wc == 95)).astype(np.float32), (513, 513), interpolation=cv2.INTER_AREA); bl = cv2.resize((wc == 50).astype(np.float32), (513, 513), interpolation=cv2.INTER_AREA)
    if r.get('gate'): kk = cv2.resize(k_gate(z_, E, r['gate']['side']).astype(np.float32), (513, 513)); c2 = c2*(1-kk)+.6*kk; c1 = c1*(1-kk)
    shore = cv2.resize(sd, (513, 513)); c3 = np.maximum(c3, np.clip(1-np.abs(shore)/18, 0, 1)*.8); cv2.imwrite(f'{d}/mask.png', (np.stack([c3, c2, c1], -1)*255).clip(0, 255).astype(np.uint8))
    # ---- trees: thick by the water, thin far from it
    T = []; idx = {n: i for i, n in enumerate(TREES)}; samp = lambda A, x, z: map_coordinates(A, [(z+E)/C, (x+E)/C], order=1, mode='nearest'); m5 = lambda A, x, z: map_coordinates(A, [(z+E)/(2*E/512), (x+E)/(2*E/512)], order=1, mode='nearest'); mang = cv2.resize((wc == 95).astype(np.float32), (513, 513), interpolation=cv2.INTER_AREA)
    for step, d0, d1 in ((8.0, 0, 90), (12.5, 90, 230), (24, 230, 600)):
        a = np.arange(-E+step, E-step, step); gx_, gz_ = np.meshgrid(a, a); gx_ = (gx_+rng.uniform(-.46, .46, gx_.shape)*step).ravel(); gz_ = (gz_+rng.uniform(-.46, .46, gz_.shape)*step).ravel(); s = -samp(sd, gx_, gz_); ok = (s > d0+2.0) & (s <= d1); gx_, gz_, s = gx_[ok], gz_[ok], s[ok]
        if not hill or name == 'lake': ok = (gz_ < E-60) | True; 
        f_ = m5(c2, gx_, gz_); cr = m5(c1, gx_, gz_); mg = m5(mang, gx_, gz_); bu = m5(bl, gx_, gz_); ht = samp(h, gx_, gz_); u = rng.random(len(gx_)); v = rng.random(len(gx_)); nn = samp(nb, gx_, gz_)
        for x, z, s1, f1, c_, m_, b_, y, u1, v1, n1 in zip(gx_, gz_, s, f_, cr, mg, bu, ht, u, v, nn):
            if hill:
                if u1 > .62+.36*f1-.6*b_: continue
                kind, sz = ('forest_a', .55+.5*v1) if v1 < .34 else ('forest_b', .45+.45*v1) if v1 < .50 else ('bamboo', .7+.5*v1) if v1 < .66 else ('shade', .5+.4*v1) if v1 < .69 else ('banana', .8+.4*u1) if v1 < .84 and s1 < 60 else ('teak', .5+.35*v1) if v1 < .93 else ('shrub', .8+.8*u1)
                if s1 < 9 and kind in ('forest_a', 'forest_b', 'shade', 'teak'): kind, sz = ('shrub', .9+.9*u1) if v1 < .4 else ('bamboo', .6+.4*u1) if v1 < .55 else (kind, sz*.62)
            else:
                if m_ > .35:                                              # mangrove stands in the water's edge
                    if u1 > .92: continue
                    kind, sz = ('hijal', .55+.55*v1) if v1 < .86 else ('forest_a', .30+.2*u1)
                elif name == 'coxs' and y > 5: 
                    if u1 > .2+.7*f1: continue
                    kind, sz = ('forest_a', .45+.45*v1) if v1 < .5 else ('forest_b', .36+.35*u1) if v1 < .72 else ('shrub', .9+.8*u1)
                elif s1 < 95 and n1 > -.35:                                # a belt of jhau and coconut behind the sand
                    if s1 < 26 or u1 > .42: continue
                    kind, sz = ('erica', 1.5+1.0*v1) if (n1 > .35) else ('coconut', .75+.4*v1)
                else:
                    if u1 > .10+.55*f1: continue
                    kind, sz = ('coconut', .75+.4*u1) if v1 < .34 else ('banana', .8+.5*u1) if v1 < .5 else ('forest_a', .38+.4*u1) if v1 < .74 else ('areca', .7+.4*u1) if v1 < .84 else ('shrub', .8+.7*u1)
            T.append((x, z, idx[kind], sz))
    clear = np.array([[v['x'], v['z']] for v in NN.values()]); T = [t for t in T if np.hypot(clear[:, 0]-t[0], clear[:, 1]-t[1]).min() > 34 or t[2] == 14]
    if name == 'lake': T = [t for t in T if not (abs(t[0]-dam[0]) < 150 and abs(t[1]-dam[1]) < 90)]
    A = np.array(T); o = np.lexsort((np.floor((A[:, 0]+E)/64), np.floor((A[:, 1]+E)/64))); A = A[o]; b = bytearray(); import struct
    for x, z, k, s in A: b += struct.pack('<HHBBBB', int((x+E)/(2*E)*65535), int((z+E)/(2*E)*65535), int(k), int(np.clip(s*100, 1, 255)) if s < 2.55 else 255, int(rng.integers(256)), int(rng.integers(256)))
    open(f'{d}/trees.bin', 'wb').write(b)
    # ---- houses: where people really live, near the water
    pts = np.argwhere(bl > .22); rng.shuffle(pts); HS = []
    for j, i in pts:
        x, z = i*2*E/512-E+rng.uniform(-6, 6), j*2*E/512-E+rng.uniform(-6, 6); s = -at(sd, x, z)
        if 16 < s < 300 and all((x-p[0])**2+(z-p[1])**2 > (13 if hill else 15)**2 for p in HS[-400:]) and len(HS) < 420: gv = np.array([at(G[..., 1], x, z), at(G[..., 0], x, z)]); HS.append((round(x, 1), round(z, 1), round(math.atan2(gv[0], gv[1])+rng.uniform(-.25, .25), 2), int(rng.integers(100))))
    # ---- the hills outside
    fh = E*2.3; far = (gaussian_filter(dem(r['lat'], r['lon'], fh*q, 129, 11), .7)-r['level'])*r['lift']; far = far.astype(np.float32)
    lo, hi = float(h.min()), float(h.max()); H16 = ((h-lo)/(hi-lo)*65535).round().astype('<u2'); H16.tofile(f'{d}/height.bin'); H16[::4, ::4].copy().tofile(f'{d}/small.bin'); far.astype('<f4').tofile(f'{d}/far.bin'); np.clip(cv2.resize(sd, (257, 257), interpolation=cv2.INTER_AREA)/8, -127, 127).round().astype(np.int8).tofile(f'{d}/shore.bin')
    sanc = [dict(x=round(to(a, b)[0]), z=round(to(a, b)[1]), r=130, name=n) for a, b, n in r.get('sanctuary', ())]
    json.dump(dict(name=name, extent=E, height=[lo, hi], far=dict(half=fh, n=129), water=0.0, scale=round(q, 3), kind=r['kind'], trees=TREES, tree_count=len(A), nodes=NN, houses=HS, sanctuary=sanc, **extra), open(f'{d}/world.json', 'w'), separators=(',', ':'))
    print(name, 'heights %.1f to %.1f' % (lo, hi), 'water %.0f%%' % (100*(h < wlv(name, x_, z_, extra)).mean()), len(A), 'trees', len(HS), 'houses', round(sum(os.path.getsize(f'{d}/{f}') for f in os.listdir(d))/1e6, 2), 'MB'); np.save(f'{CACHE}/{name}_h.npy', h.astype(np.float32))
def k_gate(z, E, side): return S(E-420, E-330, z) if side == 'south' else S(-E+420, -E+330, z)
def river_side(x, z, dz): return (z > dz) | ((x < -380) & (z > 2700)) | ((x < -270) & (z > 3285))      # the same rule stands in world.js level(), glsl.js levelAt() and chart.js
def wlv(name, x, z, ex): return np.where(river_side(x, z, ex['dam'][1]), ex['drop'], 0) if name == 'lake' else np.zeros_like(x)
if __name__ == '__main__':
    if len(sys.argv) < 2 or sys.argv[1] in W: sys.exit('usage: python bake_water.py <out folder, such as docs/world> [names]')
    for n in sys.argv[2:] or W: bake(n, sys.argv[1])
