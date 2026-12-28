"""Six boats, their engines and loads. Axes while modelling: x side, y FORWARD, z up, metres, z = 0 is the waterline when loaded.
One hull function: a boat is a table of beam, keel and sheer from stern (0) to bow (1), and a list of strakes from keel to gunwale. Colours that can be repainted are exact values, see PAINT."""
from kit import *
import random
R = random.Random(5); U = R.uniform
SURF.update(thatch=(.95, 0, 0, .04), plank=(.78, 0, .12, .16), tar=(.42, 0, .35, .12), net=(.93, 0, 0, .36), flag=(.92, 0, 0, .34), foam=(.6, 0, .1, 0), tin=(.45, .6, 0, 0))
def it(t, T):
    """smooth through a table of (t, value)"""
    for (a, u), (b, v) in zip(T, T[1:]):
        if t <= b+1e-9:
            i = T.index((a, u)); m0 = ((v-T[i-1][1])/(b-T[i-1][0]) if i else (v-u)/(b-a)); m1 = ((T[i+2][1]-u)/(T[i+2][0]-a) if i+2 < len(T) else (v-u)/(b-a)); h = b-a; s = (t-a)/h
            return (2*s**3-3*s*s+1)*u+(s**3-2*s*s+s)*h*m0+(-2*s**3+3*s*s)*v+(s**3-s*s)*h*m1
    return T[-1][1]
class Hull:
    def __init__(h, L, beam, keel, sheer, p=2.0, n=44): h.L, h.b, h.k, h.s, h.p, h.n = L, beam, keel, sheer, p, n; h.pp = p if callable(p) else (lambda t: p)
    def y(h, t): return -h.L/2+h.L*t
    def t(h, y): return (y+h.L/2)/h.L
    def pt(h, t, f, sx, out=0):
        b, k, s, p = max(.012, it(t, h.b)/2), it(t, h.k), it(t, h.s), h.pp(t); x = b*(1-(1-f)**p)**(1/p); return Vector((sx*(x+out), h.y(t), k+(s-k)*f))
    def ts(h): return [(1-math.cos(math.pi*i/h.n))/2*.30+i/h.n*.70 for i in range(h.n+1)]
    def build(h, V, strakes, wood='#8a6a48', inside='#7b5f43', cap='#6b4c30', thick=.045, floor=.16, deck=None, capw=.085):
        """strakes: (from, to, colour, surface) as shares of the height"""
        T = h.ts()
        for f0, f1, col, sf in strakes:
            for sx in (-1, 1):
                c = hexc(col); j = 1+U(-.05, .05); m = 3
                P = [[h.pt(t, f0+(f1-f0)*q/m, sx, .013*(1-q/m)) for q in range(m+1)] for t in T]; V.add(loft(P if sx < 0 else [r[::-1] for r in P]), col, sf, 'body', 50)
                V.add(loft([[h.pt(t, f0, sx, .013), h.pt(t, f0, sx, -.002)] for t in T]), '#14100c', 'plank', 'body', 20)   # the dark seam under each plank
        for sx in (-1, 1):                                               # gunwale cap, inner skin
            G = []; I = []
            for t in T:
                a = h.pt(t, 1, sx); b = max(.012, it(t, h.b)/2); q = min(1, b/.12); w = capw*q; G.append([a+Vector((sx*.020*q, 0, -.045)), a+Vector((sx*.026*q, 0, .012)), a+Vector((-sx*(w-.02), 0, .016)), a+Vector((-sx*(w-.02), 0, -.030))])
                s, k = it(t, h.s), it(t, h.k); fl = max(k+min(floor, (s-k)*.5), min(.035, s-.12)); inn = lambda f: h.pt(t, f, sx, -thick*q); ff = [1, .75, .5, .28]; I.append([inn(f) if inn(f).z > fl else Vector((inn(f).x, h.y(t), fl)) for f in ff]+[Vector((0, h.y(t), fl))])
            V.add(loft(G), cap, 'plank', 'body', 40); V.add(loft(I), inside, 'plank', 'body', 60)
        return h
    def waterline(h, V, z=.02):
        """half breadth of the hull where it meets the water, eight samples from the back end of the waterline to the front one"""
        hb = lambda t: abs(h.pt(t, (z-it(t, h.k))/(it(t, h.s)-it(t, h.k)), 1).x) if it(t, h.k) < z else 0
        T = [i/400 for i in range(401) if hb(i/400) > 0]; a, b = T[0], T[-1]; V.pivot['wl'] = [round(h.y(a), 3), round(h.y(b), 3)]+[round(hb(a+(b-a)*i/7), 3) for i in range(8)]
    def ribs(h, V, y0, y1, step, col='#6a4f36', w=.05):
        y = y0
        while y <= y1:
            t = h.t(y); s, k = it(t, h.s), it(t, h.k); P = [h.pt(t, f, sx, -.075) for sx, f in [(-1, .96), (-1, .7), (-1, .45), (-1, .26)]]+[h.pt(t, f, 1, -.075) for f in (.26, .45, .7, .96)]; V.add(tube(P, w*.55, 5), col, 'plank', 'body', 60); y += step
    def thwart(h, V, y, dz=-.10, w=.20, col='#8d6d4a'): t = h.t(y); b = it(t, h.b); V.add(bevel(rbox(b-.13, w, .038, .006, 1, (0, y, it(t, h.s)+dz))), col, 'plank')
    def planks(h, V, y0, y1, z, col='#85684a', w=.15, inset=.10, gap=.012, along=False):
        """loose boards across the boat"""
        y = y0
        while y < y1:
            t = h.t(y+w/2); f = min(1, max(.05, (z-it(t, h.k))/(it(t, h.s)-it(t, h.k)))); b = abs(h.pt(t, f, 1).x)-inset; c = [q*(1+U(-.10, .08)) for q in hexc(col)]
            if b > .1 and z > it(t, h.k)+.07: V.add(rbox(b*2, w-gap, .026, .004, 1, (U(-.01, .01), y+w/2, z+U(-.004, .004))), tuple(c), 'plank')
            y += w
def ball(at, r, seg=(12, 8)):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg[0], v_segments=seg[1], radius=1)
    for v in bm.verts: x, y, z = v.co; v.co = Vector((x*r[0], y*r[1], z*r[2]))+Vector(at)
    return new('ball', bm)
def engine(V, at, s=1.0, col='#a5281f', tank='#c33a2a'):
    """the one-cylinder diesel that every boat here has: water box on top, flywheel at the side, a pipe that coughs"""
    A = Vector(at); P = lambda x, y, z: A+Vector((x, y, z))*s
    V.add(bevel(rbox(.26*s, .44*s, .26*s, .03*s, 2, P(0, 0, .17))), col, 'worn'); V.add(bevel(rbox(.20*s, .22*s, .16*s, .02*s, 2, P(0, .06, .38))), '#3a3d40', 'black'); V.add(bevel(rbox(.24*s, .17*s, .15*s, .03*s, 2, P(0, -.16, .40))), tank, 'paint')
    V.add(lathe([(-.045*s, .0001), (-.045*s, .19*s), (-.03*s, .215*s), (.03*s, .215*s), (.045*s, .19*s), (.045*s, .06*s), (.055*s, .0001)], P(-.20, -.02, .20), 'x', 28), '#2a2c2f', 'steel')
    V.add(lathe([(-.02*s, .0001), (-.02*s, .10*s), (.02*s, .10*s), (.02*s, .0001)], P(.18, -.05, .16), 'x', 20), '#54585c', 'steel')
    V.add(tube([P(.10, .10, .42), P(.17, .12, .48), P(.20, .10, .62), P(.20, .08, .86)], .024*s, 8, smooth=4), '#4a3a30', 'worn'); V.add(lathe([(0, .034*s), (.20*s, .034*s), (.22*s, .02*s)], P(.20, .085, .60), 'z', 12), '#54443a', 'worn')
    for x in (-.13, .13): V.add(rbox(.05*s, .62*s, .06*s, .006, 1, P(x, 0, .01)), '#5b4330', 'plank')
    V.pivot['smoke'] = tuple(P(.20, .08, .88))
def shaft(V, a, b, r=.018): V.add(tube([a, b], r, 8), '#5f6468', 'steel')
def prop(V, at, r=.16):
    A = Vector(at); V.add(lathe([(-.05, .0001), (-.04, .03), (.04, .034), (.06, .0001)], A, 'y', 12), '#8d7a45', 'steel', 'prop')
    for k in range(3):
        q = 2*math.pi*k/3; o = rbox(r*.55, .012, r*.95, .004, 1, (0, 0, r*.52)); o.data.transform(Matrix.Translation(A) @ Matrix.Rotation(q, 4, 'Y') @ Matrix.Rotation(.5, 4, 'Z')); V.add(o, '#9a864c', 'steel', 'prop')
    V.pivot['prop'] = tuple(A)
def rudder(V, at, h=.62, w=.34, tiller=1.1, up=.35, col='#5c4330', rise=.12):
    """plate, post and tiller in one group that turns about the post"""
    A = Vector(at); V.add(tube([A+Vector((0, 0, -h)), A+Vector((0, 0, up))], .026, 8), '#4a3626', 'plank', 'rudder'); V.add(poly([A+Vector((0, -.01, -h)), A+Vector((0, -w, -h+.05)), A+Vector((0, -w*.92, -.10)), A+Vector((0, -.01, -.02))], .035, (1, 0, 0)), col, 'plank', 'rudder'); V.add(tube([A+Vector((0, -.03, up-.02)), A+Vector((0, tiller*.5, up+rise*.6)), A+Vector((0, tiller, up+rise))], lambda t: .024-.007*t, 8, smooth=3), '#7a5a3a', 'plank', 'rudder'); V.pivot['rudder'] = tuple(A)
def netpile(V, at, r=(.5, .7, .24), col='#2f7f77', floats='#f1efe6', n=26, group='body'):
    A = Vector(at); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=26, v_segments=12, radius=1); s = U(0, 9)
    for v in bm.verts: x, y, z = v.co; k = 1+.13*math.sin(x*6+s)*math.cos(y*7)+.08*math.sin(z*11+x*9+s); v.co = A+Vector((x*r[0]*k, y*r[1]*k, max(-.02, z)*r[2]*k*1.15))
    V.add(new('net', bm), col, 'net', group, 180)
    for i in range(9): q = 6.28*i/9; V.add(tube([A+Vector((math.cos(q+t*2.2)*r[0]*(.35+.62*t), math.sin(q+t*2.2)*r[1]*(.35+.62*t), r[2]*(1.12-.85*t*t)+.015)) for t in (0, .33, .66, 1)], .010, 5, smooth=3), tuple(c*.72 for c in hexc(col)), 'cloth', group, 180)
    for i in range(n): a, k = U(0, 6.28), U(.2, .95); V.add(ball(A+Vector((math.cos(a)*r[0]*k, math.sin(a)*r[1]*k, r[2]*math.sqrt(max(0, 1-k*k))*1.12+.03)), (.034, .055, .034), (8, 6)), floats, 'foam', group, 180)
def flag(V, at, h, col, w=.55, hh=.34, bands=None, lean=(0, 0), pole='#b99a5f', r=.017):
    A = Vector(at); top = A+Vector((lean[0], lean[1], h)); V.add(tube([A, (A+top)/2+Vector((lean[0]*.1, lean[1]*.1, 0)), top], lambda t: r*(1-.45*t), 7, smooth=3), pole, 'plank')
    B = bands or [col]; n = 9
    for j, c in enumerate(B):
        bm = bmesh.new(); L = bm.loops.layers.uv.new('UVMap'); G = [[bm.verts.new(top+Vector((0, -w*i/n, -.03-hh*(j+q)/len(B)))) for i in range(n+1)] for q in (0, .5, 1)]
        for a in range(2):
            for i in range(n):
                f = bm.faces.new((G[a][i], G[a+1][i], G[a+1][i+1], G[a][i+1]))
                for l, u in zip(f.loops, (i, i, i+1, i+1)): l[L].uv = (u/n, .5)
        V.add(new('flag', bm), c, 'flag', 'flags', 180)
def icebox(V, at, s=(.62, .42, .36), col='#2f77b8'):
    A = Vector(at); V.add(rbox(s[0], s[1], s[2], .035, 3, A+Vector((0, 0, s[2]/2))), col, 'worn'); V.add(rbox(s[0]+.02, s[1]+.02, .06, .022, 2, A+Vector((0, 0, s[2]+.02))), '#e9e7df', 'worn'); V.add(tube([A+Vector((-s[0]*.36, s[1]*.5+.012, s[2]*.62)), A+Vector((-s[0]*.18, s[1]*.5+.03, s[2]*.62)), A+Vector((s[0]*.18, s[1]*.5+.03, s[2]*.62)), A+Vector((s[0]*.36, s[1]*.5+.012, s[2]*.62))], .011, 6), '#d8d6cf', 'worn'); V.pivot['box'] = tuple(A+Vector((0, 0, s[2]+.05)))
def basket(V, at, r=.23, h=.24, col='#a98549'):
    V.add(lathe([(0, .0001), (0, r*.72), (h*.6, r*.96), (h, r), (h, r*.92), (.03, r*.66), (.03, .0001)], at, 'z', 18), col, 'thatch')
    for z in (.25, .6, .97): V.add(tube([Vector(at)+Vector((math.cos(q)*r*(.74+.27*z), math.sin(q)*r*(.74+.27*z), h*z)) for q in [6.283*j/16 for j in range(16)]], .009, 5, closed=True), '#7e6033', 'plank')
def can(V, at, col='#2b62b5', s=1.0): A = Vector(at); V.add(rbox(.24*s, .15*s, .32*s, .03*s, 2, A+Vector((0, 0, .16*s))), col, 'worn'); V.add(tube([A+Vector((-.06, 0, .32))*1, A+Vector((-.05, 0, .37)), A+Vector((.04, 0, .37)), A+Vector((.05, 0, .32))], .012, 6, smooth=3), col, 'worn'); V.add(cyl(.025, .04, A+Vector((.085*s, 0, .335*s)), 'z', 10), '#d8372f', 'worn')
def bucket(V, at, col='#d9b52c', r=.13, h=.22): V.add(lathe([(0, .0001), (0, r*.78), (h, r), (h, r*.93), (.02, r*.72), (.02, .0001)], at, 'z', 18), col, 'worn')
def tyre(V, at, axis='x', r=.24): V.add(lathe([(-.06, r*.62), (-.075, r*.78), (-.05, r*.98), (.05, r*.98), (.075, r*.78), (.06, r*.62), (-.06, r*.62)], at, axis, 24), '#1b1c1e', 'rubber')
def coil(V, at, r=.19, n=4, col='#c9b27c'): [V.add(tube([Vector(at)+Vector((math.cos(q)*(r-.02*(k % 2)), math.sin(q)*(r-.02*(k % 2)), .02+.028*k)) for q in [6.283*j/18 for j in range(18)]], .016, 6, closed=True), col, 'cloth') for k in range(n)]
def hood(V, y0, y1, w, z0, h, col='#a88a55', n=13, ribs=5):
    """bamboo mat bent over hoops"""
    arch = lambda y, k: [Vector((math.cos(q)*w/2*k*(1 if abs(math.cos(q)) < .98 else 1), y, z0+math.sin(q)**.86*h*k if math.sin(q) > 0 else z0)) for q in [math.pi*i/n for i in range(n+1)]]
    V.add(solid(loft([arch(y0+(y1-y0)*i/8, 1+.012*(i % 2)) for i in range(9)]), .03, 1), col, 'thatch', 'body', 60)
    for i in range(ribs): V.add(tube(arch(y0+.03+(y1-y0-.06)*i/(ribs-1), 1.025), .016, 6), '#7c5f36', 'plank')
    for q in (.5, 1.1, 2.04, 2.64): V.add(tube([Vector((math.cos(q)*w/2*1.03, y, z0+math.sin(q)**.86*h*1.03)) for y in (y0+.02, y1-.02)], .013, 5), '#7c5f36', 'plank')
def poles(V, a, b, n=3, r=.022, col='#b3965c'): [V.add(tube([Vector(a)+Vector((.05*i, .0, .03*(i % 2))), Vector(b)+Vector((.05*i+U(-.03, .03), U(-.1, .1), .03*(i % 2)))], r, 7), col, 'plank') for i in range(n)]
def spots(V, helm, cast, haul, wake, rod): V.pivot.update(helm=helm, cast=cast, haul=haul, wake=wake, rod=rod)
PAINT = {}
# ------------------------------------------------------------------ the six
def dingi(V):
    """Kaptai Lake. 7.2 m, one person, open, a small engine on a long shaft."""
    h = Hull(7.2, [(0, .12), (.10, .52), (.30, 1.06), (.55, 1.16), (.78, .90), (.93, .36), (1, .05)], [(0, .20), (.08, -.02), (.25, -.17), (.5, -.20), (.75, -.15), (.93, .10), (1, .42)], [(0, .56), (.15, .38), (.4, .27), (.6, .27), (.85, .46), (1, .78)], 2.3)
    h.build(V, [(0, .20, '#17191b', 'tar'), (.20, .42, '#1a1c1e', 'tar'), (.42, .62, '#1c1e20', 'tar'), (.62, .81, '#4f7f5c', 'worn'), (.81, 1, '#4f7f5c', 'worn')]); h.ribs(V, -2.5, 2.6, .62); [h.thwart(V, y) for y in (-.2, 1.55)]; h.thwart(V, -2.72, -.20, .30); h.planks(V, -2.4, -.9, .02); h.planks(V, .3, 2.5, .02)
    engine(V, (0, -1.45, .04), .72, '#2c6e49', '#c33a2a'); shaft(V, (0, -1.72, .18), (0, -3.72, -.30)); prop(V, (0, -3.76, -.33), .12); rudder(V, (0, -3.52, .28), .60, .26, 1.15, .34, rise=.16)
    netpile(V, (0, 1.05, .06), (.36, .52, .20), '#3b8f86', n=20); basket(V, (.18, .45, .04)); icebox(V, (0, -.62, .04), (.56, .34, .30)); poles(V, (-.36, -1.6, .30), (-.22, 2.9, .47), 2); bucket(V, (-.25, .52, .04), '#c9402f', .11, .18); coil(V, (0, 2.35, .06), .16)
    h.waterline(V); spots(V, (0, -2.72, .235), (0, 2.15, .055), (.10, .10, .055), 1.1, 2.7); V.pivot['tiller'] = (0, -2.37, .78)
def bara(V):
    """Kaptai Lake. 11 m crew boat with a bamboo hood at the back."""
    h = Hull(11.0, [(0, .30), (.07, .82), (.25, 1.62), (.5, 1.86), (.75, 1.55), (.93, .78), (1, .26)], [(0, .24), (.08, .0), (.25, -.27), (.5, -.32), (.75, -.26), (.93, .02), (1, .40)], [(0, .82), (.14, .56), (.4, .42), (.62, .42), (.86, .62), (1, .96)], 2.4, 50)
    h.build(V, [(0, .18, '#17191b', 'tar'), (.18, .38, '#1a1c1e', 'tar'), (.38, .58, '#1c1e20', 'tar'), (.58, .79, '#7a5433', 'plank'), (.79, 1, '#2f6f9e', 'worn')]); h.ribs(V, -.4, 4.4, .7); [h.thwart(V, y, -.12, .24) for y in (-.3, 1.2, 2.7, 4.0)]; h.planks(V, -5.0, -3.2, .30); h.planks(V, -.6, 4.3, -.02)
    hood(V, -3.25, -.75, 1.72, .36, 1.12); engine(V, (0, -4.05, .32), .92, '#a5281f'); shaft(V, (0, -4.4, .42), (0, -5.42, -.32)); prop(V, (0, -5.47, -.36), .17); rudder(V, (0, -5.30, .36), .78, .36, 1.05, .46, rise=.10)
    netpile(V, (-.10, 2.0, .04), (.62, .90, .32), '#3b8f86', n=36); netpile(V, (.25, 3.35, .04), (.42, .55, .24), '#6f9a4a', n=18); icebox(V, (.0, .35, .0), (.80, .50, .42)); basket(V, (-.45, .95, .0), .26, .28); basket(V, (.5, .98, .0), .24, .26); can(V, (.5, -3.55, .32)); can(V, (.5, -3.85, .32), '#d8a02c'); poles(V, (-.74, -2.8, .52), (-.58, 4.4, .66), 3); tyre(V, (.93, -.6, .16)); tyre(V, (-.95, 1.6, .14)); flag(V, (0, 4.95, .84), 1.5, '#d8392f', .42, .30)
    h.waterline(V); spots(V, (0, -4.62, .315), (0, 4.45, .12), (.30, 1.35, .0), 1.75, 2.0); V.pivot['tiller'] = (0, -4.25, .92)
def nouka(V):
    """Kuakata. The open crescent that goes out through the surf on two wheels."""
    h = Hull(8.2, [(0, .05), (.07, .50), (.24, 1.34), (.48, 1.80), (.72, 1.42), (.90, .62), (1, .05)], [(0, .92), (.07, .36), (.22, -.08), (.46, -.28), (.70, -.12), (.88, .40), (1, 1.18)], [(0, 1.36), (.12, .92), (.34, .56), (.54, .52), (.76, .84), (.92, 1.36), (1, 1.80)], lambda t: 1.9, 48)
    h.build(V, [(0, .19, '#131416', 'tar'), (.19, .38, '#151618', 'tar'), (.38, .57, '#17181a', 'tar'), (.57, .73, '#191a1c', 'tar'), (.73, .87, '#b8402f', 'worn'), (.87, 1, '#d9c9a4', 'worn')], cap='#5d422b'); h.ribs(V, -2.6, 2.4, .55, w=.06); [h.thwart(V, y, -.11, .22) for y in (-1.9, -.5, .9, 2.1)]; h.planks(V, -2.9, -1.6, .20); h.planks(V, -1.0, 2.4, .05)
    engine(V, (0, -1.45, .10), .88, '#2c6e49'); shaft(V, (0, -1.8, .22), (0, -3.28, -.16)); prop(V, (0, -3.32, -.20), .16); rudder(V, (0, -3.55, .62), .98, .34, 1.25, .40, rise=.02)
    netpile(V, (0, 1.30, .12), (.46, .62, .34), '#2b8b9b', n=34); icebox(V, (0, .28, .08), (.74, .46, .40)); poles(V, (-.62, -2.4, .62), (-.46, 2.7, .90), 3); tyre(V, (.86, .5, .28)); basket(V, (.45, -.55, .08), .22, .24); can(V, (-.40, -.62, .08)); coil(V, (0, 2.62, .30), .17); flag(V, (.62, -.9, .50), 2.3, '', .62, .42, ['#e8872b', '#2b5f8f'], (.05, -.12)); flag(V, (-.60, -.7, .50), 2.0, '#e2b23a', .50, .34, None, (-.04, -.10))
    h.waterline(V); spots(V, (0, -2.72, .225), (0, 2.42, .10), (.18, .85, .08), 1.7, 2.4); V.pivot['tiller'] = (0, -2.30, 1.02)
def moon(V):
    """Cox's Bazar. Chander nouka: 8.5 m long, 2.5 wide, horns to 4 m."""
    h = Hull(8.5, [(0, .05), (.055, .56), (.20, 1.74), (.46, 2.46), (.72, 1.94), (.90, .84), (1, .05)], [(0, 1.62), (.06, .70), (.20, .02), (.46, -.34), (.72, -.02), (.88, .72), (1, 2.02)], [(0, 2.25), (.10, 1.58), (.30, 1.0), (.50, .82), (.72, 1.12), (.90, 1.92), (1, 2.82)], lambda t: 1.9, 52)
    h.build(V, [(0, .17, '#131416', 'tar'), (.17, .34, '#151618', 'tar'), (.34, .50, '#17181a', 'tar'), (.50, .56, '#2f9e55', 'paint'), (.56, .71, '#1fa3a6', 'paint'), (.71, .86, '#1fa3a6', 'paint'), (.86, 1, '#e2b532', 'paint')], cap='#c8452f'); h.ribs(V, -2.4, 2.6, .55, w=.065)
    for y0, z0, k, y1, z1 in ((-4.25, 1.96, -1, -4.72, 3.05), (4.25, 2.46, 1, 4.98, 3.72)):       # the horns
        V.add(tube([(0, y0-k*.30, z0-.42), (0, y0, z0+.02), (0, y0+(y1-y0)*.55, z0+(z1-z0)*.5), (0, y1, z1)], lambda t: .085*(1-.78*t), 10, smooth=6), '#c8452f', 'paint'); V.add(ball((0, y1, z1+.02), (.030, .030, .045)), '#e2b532', 'paint')
        for q in (.42, .62): p = Vector((0, y0+(y1-y0)*q, z0+(z1-z0)*q*.94)); V.add(lathe([(-.03, .068), (0, .078), (.03, .066)], p, 'z', 14), '#f1ecdc', 'paint')
    [h.thwart(V, y, -.16, .24) for y in (-.6, 1.0, 2.35)]; h.planks(V, -1.4, 2.7, .06)
    # slatted platform across the stern, on painted posts
    for i in range(11): y = -3.62+i*.165; t = h.t(y); b = it(t, h.b)*.5+.10; V.add(rbox(b*2, .115, .030, .005, 1, (0, y, 1.60-.030*i)), '#a98458' if i % 3 else '#94724a', 'plank')
    for sx in (-1, 1): [V.add(cyl(.028, z1-z0, (sx*x, y, (z0+z1)/2), 'z', 8), c, 'paint') for x, y, z0, z1, c in ((.92, -2.05, .80, 1.95, '#2f6fb0'), (.62, -3.2, 1.15, 2.20, '#f1ecdc'))]; V.add(tube([(sx*.62, -3.2, 2.18), (sx*.92, -2.05, 1.93)], .020, 6), '#2f6fb0', 'paint')
    engine(V, (0, -.95, .10), 1.05, '#a5281f'); shaft(V, (0, -1.35, .20), (0, -3.10, -.10)); prop(V, (0, -3.14, -.14), .19); rudder(V, (0, -3.72, 1.12), 1.55, .42, 1.15, .92, rise=.05)
    netpile(V, (0, 1.45, .10), (.62, .74, .46), '#2b8b9b', n=44); netpile(V, (.34, .42, .10), (.40, .40, .26), '#e0b03a', n=16); icebox(V, (-.45, .20, .10), (.78, .48, .42)); can(V, (.62, -.2, .10), '#2b62b5'); can(V, (.62, -.45, .10), '#2b62b5')
    for i in range(12): V.add(ball((-.95+U(-.10, .10), -1.75+i*.05, 1.18+.10*(i % 3)), (.055, .075, .055), (8, 6)), '#f1efe6', 'foam')
    flag(V, (.98, -2.05, 1.0), 3.1, '', .80, .60, ['#e2b23a', '#1f7f86'], (.10, -.25)); flag(V, (-.98, -2.05, 1.0), 2.8, '', .72, .52, ['#c8452f', '#e2b23a'], (-.10, -.22)); poles(V, (-.98, -1.8, 1.05), (-.78, 2.6, 1.38), 3)
    h.waterline(V); spots(V, (0, -2.92, 1.52), (0, 2.62, .11), (.30, -.05, .09), 2.3, 1.5); V.pivot['tiller'] = (0, -2.57, 1.93)
def sampan(V):
    """The harbour boat of the south-east: high bow, a stern that ends in two horns."""
    h = Hull(7.4, [(0, .92), (.10, 1.10), (.32, 1.56), (.55, 1.66), (.78, 1.18), (.93, .46), (1, .05)], [(0, .46), (.12, .02), (.30, -.18), (.55, -.24), (.78, -.10), (.93, .30), (1, .92)], [(0, 1.16), (.12, .78), (.35, .48), (.58, .44), (.80, .68), (.94, 1.08), (1, 1.42)], 2.2, 46)
    h.build(V, [(0, .20, '#17191b', 'tar'), (.20, .42, '#1a1c1e', 'tar'), (.42, .62, '#8a5a34', 'plank'), (.62, .81, '#8a5a34', 'plank'), (.81, 1, '#d8a02c', 'worn')]); h.ribs(V, -2.3, 2.5, .6)
    for sx in (-1, 1): V.add(tube([(sx*.42, -3.50, .82), (sx*.47, -3.70, 1.16), (sx*.52, -3.98, 1.56), (sx*.50, -4.16, 1.84)], lambda t: .065*(1-.62*t), 9, smooth=5), '#c8452f', 'paint')
    V.add(loft([[Vector((sx*.46*(1-f*.0), -3.70+.02*f, .46+(1.14-.46)*f)) for sx in (-1, -.5, 0, .5, 1)] for f in (0, .5, 1)]), '#8a5a34', 'plank'); [h.thwart(V, y, -.10, .22) for y in (-1.1, .35, 1.75)]; h.planks(V, -3.4, -1.3, .30); h.planks(V, -.8, 2.5, .04); hood(V, -.85, .95, 1.42, .42, .92, '#8f9c5a', ribs=4)
    engine(V, (0, -1.72, .34), .72, '#2c6e49'); shaft(V, (0, -2.0, .42), (0, -3.42, -.22)); prop(V, (0, -3.46, -.25), .14); rudder(V, (0, -3.80, .72), 1.02, .30, 1.0, .50, rise=.05)
    netpile(V, (0, 1.75, .08), (.46, .58, .24), '#6f9a4a', n=20); icebox(V, (0, -.95, .06), (.62, .40, .34)); basket(V, (.35, 2.45, .10), .2, .22); poles(V, (-.62, -1.6, .55), (-.40, 2.6, .78), 2); flag(V, (0, 3.35, 1.15), 1.2, '#1fa3a6', .40, .28)
    h.waterline(V); spots(V, (0, -3.05, .325), (0, 2.50, .085), (.20, 1.15, .06), 1.6, 2.1); V.pivot['tiller'] = (0, -2.80, 1.24)
def trawler(V):
    """The wooden sea boat of Fishery Ghat, 13.5 m, cabin right at the back."""
    h = Hull(13.5, [(0, 2.30), (.06, 2.62), (.25, 3.16), (.50, 3.24), (.74, 2.66), (.92, 1.18), (1, .06)], [(0, .10), (.10, -.42), (.30, -.72), (.55, -.76), (.80, -.52), (.94, .24), (1, 1.62)], [(0, 1.52), (.15, 1.24), (.40, 1.02), (.58, 1.06), (.80, 1.66), (.94, 2.42), (1, 2.92)], 2.5, 56)
    h.build(V, [(0, .16, '#1d1312', 'tar'), (.16, .32, '#15171a', 'tar'), (.32, .48, '#15171a', 'tar'), (.48, .62, '#17191c', 'tar'), (.62, .72, '#2f6fb0', 'paint'), (.72, .86, '#2f6fb0', 'paint'), (.86, 1, '#2f9e55', 'paint')], cap='#e2b532', floor=.45, capw=.13); h.planks(V, -6.6, 4.9, .52, w=.20, col='#8a6c4b'); h.ribs(V, -1.4, 5.0, .8, w=.08)
    V.add(loft([[Vector((h.pt(0, f, 1).x*x, -6.745, h.pt(0, f, 1).z)) for x in (-1, -.6, 0, .6, 1)] for f in (0, .04, .1, .2, .35, .55, .72)]), '#17191c', 'tar'); V.add(loft([[Vector((h.pt(0, f, 1).x*x, -6.745, h.pt(0, f, 1).z)) for x in (-1, -.6, 0, .6, 1)] for f in (.72, .86, 1)]), '#2f6fb0', 'paint'); V.add(rbox(2.2, .05, .30, .01, 1, (0, -6.77, 1.28)), '#2f9e55', 'paint'); V.add(tube([(0, 6.6, 2.75), (0, 6.95, 3.35)], lambda t: .11*(1-.5*t), 9), '#e2b532', 'paint')
    # cabin of odd planks, two windows, a tin roof with nets on it
    for sx in (-1, 1):
        for i in range(9): y = -5.35+i*.235; V.add(rbox(.045, .225, 1.62 if not (2 <= i <= 5) else .78, .004, 1, (sx*1.02, y, 1.36 if not (2 <= i <= 5) else .94)), ['#c9b98c', '#8fb6b0', '#c9b98c', '#b9a574'][(i*7+(sx > 0)) % 4], 'worn')
        V.add(rbox(.05, .94, .10, .006, 1, (sx*1.02, -4.53, 2.10)), '#2f6fb0', 'paint'); [V.add(cyl(.03, 1.7, (sx*1.02, y, 1.36), 'z', 8), '#2f6fb0', 'paint') for y in (-5.46, -5.0, -4.05, -3.36)]
    for i in range(9): x = -.94+i*.235; V.add(rbox(.225, .045, .74 if 2 <= i <= 6 else 1.62, .004, 1, (x, -3.36, .92 if 2 <= i <= 6 else 1.36)), ['#c9b98c', '#8fb6b0', '#b9a574'][i % 3], 'worn')
    V.add(warp(rbox(2.42, 2.62, .05, .01, 1, (0, 0, 0), .3), lambda x, y, z: (x, y-4.42, 2.25+z+.10*(1-(x/1.2)**2)+.012*math.sin(x*26))), '#8d9498', 'tin', smooth=50); V.add(bevel(rbox(1.0, .06, .22, .01, 1, (0, -3.30, 2.12))), '#e2b532', 'paint'); netpile(V, (-.2, -4.6, 2.36), (.72, .82, .24), '#e0b03a', n=22); tyre(V, (.85, -3.7, 2.44), 'z', .25)
    engine(V, (0, -2.55, .55), 1.25, '#a5281f'); shaft(V, (0, -3.0, .30), (0, -6.35, -.42), .03); prop(V, (0, -6.42, -.45), .30); rudder(V, (0, -6.95, .30), 1.10, .55, 1.45, 1.35, rise=.05)
    V.add(rbox(1.5, 1.3, .30, .03, 2, (0, .55, .68)), '#e9e7df', 'worn'); V.add(rbox(1.3, 1.1, .06, .02, 1, (0, .55, .86)), '#2f77b8', 'worn'); V.pivot['box'] = (0, .55, .92); netpile(V, (0, 2.35, .54), (1.05, 1.10, .52), '#2b8b9b', n=60); netpile(V, (-.2, 3.9, .56), (.66, .60, .36), '#2f7f77', n=24); coil(V, (.55, 4.75, .56), .26, 6); [basket(V, (sx*.95, -.55, .53), .28, .30) for sx in (-1, 1)]; [tyre(V, (sx*(1.66), y, .55), 'x', .30) for sx, y in ((-1, -1.2), (1, 1.4), (1, -3.2), (-1, 2.6))]
    V.add(tube([(0, 1.62, .5), (0, 1.62, 4.6)], lambda t: .075*(1-.4*t), 10), '#d9c9a4', 'plank'); V.add(tube([(0, 1.62, 4.4), (0, 6.4, 2.8)], .010, 5), '#2a2c2f', 'black'); V.add(tube([(0, 1.62, 4.4), (0, -3.3, 2.4)], .010, 5), '#2a2c2f', 'black')
    flag(V, (0, 1.62, 4.4), .9, '', .85, .52, ['#c8452f', '#e2b23a'], (0, -.05)); flag(V, (1.05, -5.4, 2.0), 2.0, '#e2b23a', .62, .42, None, (.05, -.1)); flag(V, (-1.05, -5.4, 2.0), 1.8, '#1fa3a6', .60, .40, None, (-.05, -.1)); V.add(tube([(.36, 5.6, 1.9), (.5, 5.95, 1.55), (.42, 6.1, 1.35)], .045, 7, smooth=3), '#6b4230', 'worn')
    h.waterline(V); spots(V, (0, -5.72, .56), (0, 5.05, .80), (.55, 1.40, .54), 3.0, 1.4); V.pivot['tiller'] = (0, -5.50, 1.70)
ALL = dict(dingi=dingi, bara=bara, nouka=nouka, moon=moon, sampan=sampan, trawler=trawler)
