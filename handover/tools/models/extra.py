"""What the build added to the handover: things people work with on the shore, animals, and what a skipper puts on a boat. Same axes as things.py: z = 0 is the ground or the waterline, front is +y."""
from kit import *
import boats
from boats import ball, basket, can, tyre, coil, netpile, icebox, bucket, hood, Hull, R, U, SURF
from things import post, board, roof
SURF.update(wet=(.30, 0, .7, .05), fur=(.95, 0, 0, 0), leaf=(.8, 0, .05, 0))
C = lambda col, k: tuple(min(1, c*k) for c in hexc(col))
# ------------------------------------------------------------------ work on the shore
def fishy(V, at, n, col, spread, L=.26, z=.0):
    for i in range(n):
        a = U(0, 6.28); r = spread*math.sqrt(U(0, 1)); p = Vector(at)+Vector((math.cos(a)*r, math.sin(a)*r*.7, z+U(0, .05))); q = U(-.5, .5)+(0 if i % 2 else 3.14); l = L*U(.8, 1.15)
        V.add(tube([p+Vector((math.cos(q)*l*t, math.sin(q)*l*t, .01*math.sin(t*3))) for t in (-.5, -.3, 0, .28, .42, .5)], lambda t: l*(.035+.13*math.sin(min(1, t*1.25)*3.14)**.8), 7), C(col, U(.8, 1.1)), 'wet', 'body', 180); e = p+Vector((math.cos(q)*l*.5, math.sin(q)*l*.5, 0)); n2 = Vector((-math.sin(q), math.cos(q), .1))*l*.15; V.add(poly([p+(e-p)*.86, e+(e-p)*.24+n2, e+(e-p)*.10, e+(e-p)*.24-n2], .006, (0, 0, 1)), C(col, .7), 'wet')
def crate(V):        # a plastic fish box with ice and fish
    c = '#2f77b8'; V.add(rbox(.78, .50, .05, .01, 1, (0, 0, .04)), c, 'worn'); [V.add(rbox(.78, .03, .26, .01, 1, (0, s*.24, .16)), c, 'worn') for s in (-1, 1)]; [V.add(rbox(.03, .50, .26, .01, 1, (s*.38, 0, .16)), c, 'worn') for s in (-1, 1)]; V.add(rbox(.72, .44, .14, .03, 2, (0, 0, .14)), '#dfe9ec', 'worn'); fishy(V, (0, 0, .23), 9, '#a9b4b4', .24)
def floorfish(V):    # rows of fish on a wet floor, sold by calling
    V.add(rbox(3.0, 1.3, .03, .01, 1, (0, 0, .02)), '#6d7a7c', 'wet')
    for i in range(6): fishy(V, (-1.2+i*.48, U(-.1, .1), .06), 7, ('#a9b4b4', '#b8a98c', '#8d99a4')[i % 3], .19, .30)
def icepile(V):      # crushed ice under a mat, and the hammer
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=4, radius=1)
    for v in bm.verts: x, y, z = v.co; k = 1+.10*math.sin(x*9+y*5)*math.cos(y*11+z*7)+.05*math.sin(x*23+z*19); v.co = Vector((x*.95*k, y*.70*k, max(-.05, z)*.55*k))
    V.add(new('ice', bm), '#dce9ee', 'wet', 'body', 35); [V.add(rbox(.55, .28, .24, .03, 2, (x, y, z)), '#e6f0f3', 'wet') for x, y, z in ((1.05, .1, .12), (1.02, -.25, .12), (1.05, -.05, .36))]; V.add(tube([(-.5, .55, .35), (.25, .75, .30)], .018, 6), '#8f7552', 'plank'); V.add(cyl(.05, .20, (-.5, .55, .35), 'y', 10), '#54585c', 'steel')
def netheap(V): netpile(V, (0, 0, .0), (.85, .62, .34), '#2b8b9b', n=26)
def netpoles(V):     # a net hung up to dry between bamboos, 7 m
    for x in (-3.4, -1.1, 1.2, 3.4): post(V, x, 0, -.3, 2.35, .04, '#b3965c')
    V.add(tube([(-3.5, 0, 2.2), (-1.1, 0, 2.12), (1.2, 0, 2.16), (3.5, 0, 2.2)], .018, 5, smooth=4), '#8a7350', 'plank'); n = 22; V.add(loft([[Vector((-3.4+6.8*i/n, .10*math.sin(i*1.3+t*3)+.18*t, 2.14-t*(1.55+.22*math.sin(i*.9))-.05*abs(math.sin(i*.45)))) for i in range(n+1)] for t in (0, .33, .66, 1)]), '#5d9c96', 'net', 'body', 180); [V.add(ball((-3.3+i*.55, 0, 2.17), (.05, .07, .05), (8, 6)), '#f1efe6', 'foam') for i in range(13)]
def pots(V):         # clay pots, stacked for a boat
    for i, (x, y, z, s) in enumerate(((0, 0, 0, 1), (.42, .06, 0, .9), (-.40, .10, 0, .95), (.05, .42, 0, .85), (.22, .20, .31, .78), (-.18, .16, .32, .74), (.62, .42, 0, .7))): V.add(lathe([(0, .0001), (0, .08*s), (.10*s, .19*s), (.20*s, .20*s), (.29*s, .12*s), (.31*s, .115*s), (.345*s, .145*s), (.33*s, .11*s), (.28*s, .09*s)], (x, y, z), 'z', 18), C('#a2583a', U(.85, 1.1)), 'plaster')
def scales(V):       # the beam scale of a buyer
    for a in (0, 2.09, 4.19): V.add(tube([(math.cos(a)*.62, math.sin(a)*.62, 0), (0, 0, 1.95)], .024, 7), '#b3965c', 'plank')
    V.add(tube([(0, 0, 1.92), (0, 0, 1.62)], .008, 5), '#2a2c2f', 'black'); V.add(tube([(-.50, 0, 1.58), (0, 0, 1.64), (.50, 0, 1.60)], .016, 6), '#54585c', 'steel')
    for s, z in ((-1, 1.58), (1, 1.60)): [V.add(tube([(s*.50, 0, z), (s*.50+math.cos(q)*.20, math.sin(q)*.20, .86)], .005, 4), '#2a2c2f', 'black') for q in (0, 2.09, 4.19)]; V.add(lathe([(.80, .0001), (.80, .12), (.86, .22), (.865, .21), (.815, .11)], (s*.50, 0, 0), 'z', 18), '#8d9498', 'steel')
    fishy(V, (-.50, 0, .87), 4, '#a9b4b4', .09, .24); [V.add(cyl(.05, .08+.03*i, (.50+.07*(i-1), 0, .87+.02*i), 'z', 10), '#3b3d40', 'steel') for i in range(3)]
def mat(V):          # fish drying on a mat on the sand, 3 by 1.6
    V.add(warp(rbox(3.0, 1.6, .02, 0, 1, (0, 0, .05), .3), lambda x, y, z: (x, y, z+.015*math.sin(x*5)*math.cos(y*4))), '#b9a36b', 'thatch')
    for i in range(18):
        for j in range(9): x, y = -1.36+i*.16+U(-.02, .02), -.66+j*.165+U(-.02, .02); V.add(warp(rbox(.055, .13, .012, .003, 1), lambda a, b, c, x=x, y=y: (x+a*(1-.6*max(0, b)/.07), y+b, .075+c)), ('#c8b89a', '#d6c9ac', '#a8926e')[(i*3+j) % 3], 'worn')
def bench(V): board(V, 1.9, .30, (0, 0, .44), '#8f7552'); [post(V, x, y, -.1, .42, .03) for x in (-.8, .8) for y in (-.1, .1)]
def washing(V):      # what every house has out: a line with cloth on it, 5 m
    [post(V, x, 0, -.3, 2.0, .035, '#b3965c') for x in (-2.5, 2.5)]; z = lambda x: 1.92-.16*(1-(x/2.5)**2); V.add(tube([(x, 0, z(x)) for x in (-2.5, -1.2, 0, 1.2, 2.5)], .007, 4, smooth=3), '#d8d2c2', 'cloth')
    for x, w, h, c in ((-1.9, .5, .75, '#b8402f'), (-1.1, .9, 1.25, '#2f7f8b'), (-.1, .55, .7, '#d7d0bd'), (.6, .5, .8, '#d9a23a'), (1.55, 1.0, 1.2, '#7c3f5c')): V.add(solid(loft([[Vector((x-w/2+w*i/6, .03*math.sin(i*1.7+x*3)+.05*t*math.sin(i*1.1), z(x-w/2+w*i/6)-h*t)) for i in range(7)] for t in (0, .3, .65, 1)]), .008, 0), c, 'cloth', 'body', 180)
def reeds(V):        # tall grass standing in the edge of the water
    for i in range(46):
        a = U(0, 6.28); r = .75*math.sqrt(U(0, 1)); x, y = math.cos(a)*r, math.sin(a)*r; h = U(.9, 1.9); q = U(0, 6.28); b = U(.12, .45); w = U(.012, .022); s = Vector((-math.sin(q), math.cos(q), 0)); P = [Vector((x+math.cos(q)*b*t*t, y+math.sin(q)*b*t*t, -.4+(h+.4)*t-.12*t**3)) for t in (0, .35, .7, 1)]; V.add(loft([[p-s*w*(1-.85*k/3), p+s*w*(1-.85*k/3)] for k, p in enumerate(P)]), ('#6f7f3e', '#86934a', '#9a9a58', '#5f7038')[i % 4], 'leaf', 'body', 180)
def steps(V):        # steps cut in the bank, held by logs
    for i in range(8): V.add(tube([(-.85+U(-.05, .05), 1.8-i*.46, -.55+i*.20), (.85+U(-.05, .05), 1.8-i*.46, -.55+i*.20)], .075, 7), C('#6d5238', U(.85, 1.1)), 'plank'); V.add(rbox(1.6, .44, .20, .03, 1, (0, 1.58-i*.46, -.58+i*.20)), '#7d6248', 'rock'); [post(V, s*.82, 1.86-i*.46, -1.0+i*.2, -.42+i*.20, .03) for s in (-1, 1)]
def mooring(V): post(V, 0, 0, -2.2, 1.35, .06, '#8a6b3e'); [V.add(tube([(math.cos(q)*.075, math.sin(q)*.075, .72+.03*k) for q in [6.283*j/12 for j in range(12)]], .014, 5, closed=True), '#c9b27c', 'cloth') for k in range(4)]; V.add(tube([(.07, 0, .74), (.35, .5, .20), (.7, 1.1, .02)], .013, 5, smooth=4), '#c9b27c', 'cloth')
def logs(V): [V.add(tube([(x, -1.5+U(-.1, .1), z), (x+U(-.05, .05), 1.5+U(-.1, .1), z)], .11, 9), C('#7a5f45', U(.85, 1.1)), 'plank') for x, z in ((-.36, .11), (-.12, .11), (.12, .11), (.36, .11), (-.24, .31), (0, .31), (.24, .31), (-.12, .51), (.12, .51))]
def notice(V):       # a board on two posts: closed until
    [post(V, x, 0, -.3, 2.25, .05) for x in (-.85, .85)]; V.add(rbox(1.9, .05, 1.1, .01, 1, (0, .05, 1.62)), '#d8392f', 'worn'); V.add(rbox(1.72, .02, .92, .005, 1, (0, .085, 1.62)), '#f1ecdc', 'worn'); [V.add(rbox(w, .015, .07, .004, 1, (x, .10, z)), '#23414a', 'worn') for w, x, z in ((1.2, 0, 1.90), (1.4, 0, 1.68), (1.0, -.1, 1.52), (.8, .1, 1.36))]; V.add(solid(loft([[Vector((-1.1+2.2*i/8, y, z)) for i in range(9)] for y, z in ((-.25, 2.18), (.05, 2.36), (.40, 2.18))]), .02, 0), '#8d9498', 'tin')
def patched(V):      # tin house, old: two kinds of tin, rust, a lean-to
    for sx in (-1, 1): [V.add(rbox(.05, .99, 2.2, .01, 1, (sx*2.4, -1.5+i, 1.3)), ('#7f9aa0', '#8a6a52', '#93a3a2', '#a1735a')[(i+(sx > 0)*2) % 4], 'tin') for i in range(4)]
    [V.add(rbox(.95, .05, 2.2, .01, 1, (-1.9+i*.95, -2.0, 1.3)), ('#8fa0a0', '#9a6c50', '#7f9aa0')[i % 3], 'tin') for i in range(5)]; [V.add(rbox(.9, .05, 2.2, .01, 1, (x, 2.0, 1.3)), c, 'tin') for x, c in ((-1.95, '#8f9f9d'), (-1.05, '#a5745a'), (1.05, '#7d9592'), (1.95, '#8f9f9d'))]; V.add(rbox(1.1, .05, 1.95, .01, 1, (0, 1.98, 1.2)), '#5a7a3f', 'worn'); V.add(rbox(5.0, 4.2, .3, .03, 1, (0, 0, .1)), '#8d7a5e', 'plaster')
    for sx in (-1, 1):
        for j in range(5): V.add(solid(loft([[Vector((sx*2.85*(1-t), -2.3+.93*(j+k/4)+0, 2.42+1.05*t+.014*math.sin(k*3.14)+.012*j)) for t in (1, .5, 0)] for k in range(5)]), .018, 0), ('#9aa0a2', '#8f5f45', '#a9aca9', '#a2684a', '#878f91')[(j+(sx > 0)*2) % 5], 'tin', 'body', 30)
    V.add(solid(loft([[Vector((-3.0+4.0*i/8, y, z)) for i in range(9)] for y, z in ((2.0, 2.25), (3.5, 1.85))]), .03, 0), '#a88a55', 'thatch'); [post(V, x, 3.4, -.2, 1.86, .04) for x in (-2.9, -1.0, .9)]; bucket(V, (1.6, 2.5, .0)); basket(V, (-2.2, 2.9, 0), .26, .3)
def thatched(V):     # a fisher's hut: mud floor, straw roof, a bench
    V.add(rbox(5.0, 3.8, .4, .06, 2, (0, 0, .1)), '#8d7055', 'plaster'); W = '#a98e5c'; [V.add(rbox(.06, 3.2, 1.7, .01, 1, (sx*2.1, 0, 1.12)), W, 'thatch') for sx in (-1, 1)]; V.add(rbox(4.2, .06, 1.7, .01, 1, (0, -1.6, 1.12)), W, 'thatch'); [V.add(rbox(1.5, .06, 1.7, .01, 1, (sx*1.35, 1.6, 1.12)), W, 'thatch') for sx in (-1, 1)]; V.add(rbox(1.2, .04, 1.6, .01, 1, (0, 1.55, 1.08)), '#3a2e22', 'plank')
    n = 20; prof = ((3.05, 2.45, 1.55), (2.2, 1.7, 2.35), (1.5, .75, 3.0), (1.25, .10, 3.32)); ring = lambda a, b, z: [Vector((math.copysign(abs(math.cos(q))**.55, math.cos(q))*a, math.copysign(abs(math.sin(q))**.55, math.sin(q))*b, z+.05*math.sin(q*9)*(1 if z < 2 else .3))) for q in [2*math.pi*k/n for k in range(n)]]; V.add(solid(loft([ring(*p) for p in prof], closed=True, cap=False), .12, 1), '#8c7444', 'thatch', 'body', 50); V.add(tube([(-1.4, 0, 3.36), (1.4, 0, 3.36)], .12, 8), '#7a6438', 'thatch')
    [post(V, x, 2.3, -.2, 1.65, .045) for x in (-2.5, 2.5)]; board(V, 1.6, .28, (-1.3, 2.05, .62), '#8f7552')
def flagfloat(V):    # a net's end far out: two oil cans and a flag on a bamboo
    can(V, (-.14, 0, -.14), '#2b62b5', 1.1); can(V, (.16, .02, -.14), '#e9e7df', 1.0); V.add(tube([(0, 0, -.6), (.03, .02, 1.2), (.10, .05, 2.5)], .024, 7, smooth=3), '#b99a5f', 'plank'); boats.flag(V, (.10, .05, 1.6), .9, '#1c2a33', .62, .44)
# ------------------------------------------------------------------ animals. No fur, no feathers: shape, colour, and the way they stand
def legs(V, L, col, r=.022, foot='#2a211b'):
    for x, y, z0, k in L: V.add(tube([(x, y, z0), (x, y+.04*k, z0*.52), (x, y-.03*k, z0*.10), (x, y, 0)], lambda t: r*(1.9-1.2*min(1, t*1.7)), 7, smooth=3), col, 'fur', 'body', 180); V.add(ball((x, y+.012, .02), (r*.95, r*1.4, .03), (8, 6)), foot, 'fur')
def deer(V, horns=True):  # chital: spots, white below. Head up, looking
    c = '#a8703f'; P = [((0, -.46, .80), .10), ((0, -.40, .82), .165), ((0, -.15, .83), .175), ((0, .15, .80), .17), ((0, .36, .84), .15), ((0, .48, .96), .105), ((0, .56, 1.10), .075), ((0, .62, 1.22), .062)]
    n = 14; V.add(loft([[Vector((math.cos(q)*r*.78, p[1]+(0 if i < 5 else -math.sin(q)*r*.6), p[2]+math.sin(q)*r*(1 if i < 5 else .75))) for q in [2*math.pi*k/n for k in range(n)]] for i, (p, r) in enumerate(P)], closed=True, cap=True), c, 'fur', 'body', 180); V.add(warp(ball((0, 0, 0), (.13, .36, .09), (14, 8)), lambda x, y, z: (x, y-.04, z+.71)), '#e4d6bd', 'fur', 'body', 180)
    V.add(tube([(0, .60, 1.26), (0, .70, 1.27), (0, .84, 1.21), (0, .90, 1.19)], lambda t: .072*(1-.55*t), 10, smooth=3), c, 'fur', 'body', 180); V.add(ball((0, .905, 1.19), (.026, .022, .022), (8, 6)), '#241a14', 'fur')
    for s in (-1, 1): V.add(poly([(s*.05, .60, 1.30), (s*.17, .57, 1.38), (s*.15, .60, 1.29)], .02, (0, 1, 0)), '#8f5e36', 'fur'); V.add(ball((s*.058, .72, 1.29), (.012, .016, .014), (8, 6)), '#17110d', 'skin')
    if horns:
     for s in (-1, 1): V.add(tube([(s*.04, .60, 1.32), (s*.11, .54, 1.52), (s*.24, .48, 1.74), (s*.23, .54, 1.96)], lambda t: .017*(1-.6*t), 6, smooth=4), '#7a5f45', 'fur'); V.add(tube([(s*.09, .55, 1.47), (s*.10, .66, 1.58)], .009, 5), '#7a5f45', 'fur'); V.add(tube([(s*.24, .48, 1.75), (s*.31, .42, 1.88)], .009, 5), '#7a5f45', 'fur')
    legs(V, [(-.08, .34, .74, 1), (.08, .28, .74, 1), (-.09, -.36, .76, -1), (.09, -.42, .76, -1)], c); V.add(tube([(0, -.50, .86), (0, -.58, .74), (0, -.58, .62)], .024, 6, smooth=3), '#d9c8a8', 'fur')
    for i in range(46): y = U(-.42, .34); s = 1 if i % 2 else -1; a = U(-.35, .95); r = .172; V.add(ball((s*math.cos(a)*r*.80, y, .825+math.sin(a)*r), (.011, .015, .013), (6, 4)), '#eadcc0', 'fur')
def hind(V): deer(V, False)
def doe(V):          # head down, eating
    c = '#ab7748'; P = [((0, -.42, .74), .09), ((0, -.36, .76), .15), ((0, -.12, .77), .16), ((0, .14, .74), .152), ((0, .33, .72), .13), ((0, .46, .60), .085), ((0, .58, .42), .062), ((0, .66, .27), .052)]
    n = 14; V.add(loft([[Vector((math.cos(q)*r*.78, p[1]+(0 if i < 5 else math.sin(q)*r*.6), p[2]+math.sin(q)*r*(1 if i < 5 else .75))) for q in [2*math.pi*k/n for k in range(n)]] for i, (p, r) in enumerate(P)], closed=True, cap=True), c, 'fur', 'body', 180); V.add(warp(ball((0, 0, 0), (.12, .32, .08), (14, 8)), lambda x, y, z: (x, y-.04, z+.66)), '#e4d6bd', 'fur', 'body', 180)
    V.add(tube([(0, .65, .28), (0, .74, .20), (0, .82, .08), (0, .84, .04)], lambda t: .062*(1-.5*t), 10, smooth=3), c, 'fur', 'body', 180)
    for s in (-1, 1): V.add(poly([(s*.045, .62, .32), (s*.16, .56, .35), (s*.13, .62, .27)], .02, (0, 1, 0)), '#8f5e36', 'fur')
    legs(V, [(-.075, .30, .68, 1), (.075, .24, .68, 1), (-.085, -.32, .70, -1), (.085, -.38, .70, -1)], c, .020); V.add(tube([(0, -.46, .80), (0, -.53, .68), (0, -.53, .58)], .022, 6, smooth=3), '#d9c8a8', 'fur')
    for i in range(36): y = U(-.38, .30); s = 1 if i % 2 else -1; a = U(-.35, .95); r = .157; V.add(ball((s*math.cos(a)*r*.80, y, .765+math.sin(a)*r), (.010, .014, .012), (6, 4)), '#eadcc0', 'fur')
def crab(V):         # the red ghost crab, 9 cm across. Drawn at twice that, or nobody would see it
    c = '#d8432a'; V.add(ball((0, 0, .075), (.085, .062, .042), (14, 8)), c, 'wet', 'body', 180); [V.add(tube([(s*.03, .05, .10), (s*.035, .062, .155)], .007, 5), '#e8d9c0', 'wet') for s in (-1, 1)]; [V.add(ball((s*.036, .063, .160), (.010, .010, .016), (6, 5)), '#17110d', 'wet') for s in (-1, 1)]
    for s in (-1, 1):
        for k in range(4): a = -.75+k*.5; V.add(tube([(s*.07, math.sin(a)*.04, .07), (s*(.13+.02*math.cos(a)), math.sin(a)*.12, .105), (s*(.19+.03*math.cos(a)), math.sin(a)*.18, 0)], lambda t: .011*(1-.6*t), 5, smooth=2), c, 'wet')
        V.add(tube([(s*.06, .05, .07), (s*.12, .11, .085), (s*.08, .16, .08)], lambda t: .014+.012*t, 6, smooth=3), '#e8623c', 'wet'); V.add(ball((s*.07, .175, .082), (.022, .034, .018), (8, 6)), '#f0d9c4', 'wet')
def egret(V, down=False):
    w = '#efece2'; V.add(warp(ball((0, 0, 0), (.085, .20, .10), (14, 10)), lambda x, y, z: (x, y, z+.52-.35*y)), w, 'fur', 'body', 180); V.add(poly([(0, -.14, .60), (.05, -.36, .52), (-.05, -.36, .52)], .02, (0, 0, 1)), w, 'fur')
    N = [(0, .14, .52), (0, .26, .44), (0, .34, .26), (0, .40, .12)] if down else [(0, .15, .56), (0, .24, .66), (0, .17, .80), (0, .22, .94)]; V.add(tube(N, lambda t: .040*(1-.45*t), 8, smooth=4), w, 'fur', 'body', 180); h = Vector(N[-1]); d = Vector((0, .10, -.14)) if down else Vector((0, .17, -.02)); V.add(ball(h, (.026, .042, .028), (8, 6)), w, 'fur', 'body', 180); V.add(tube([h, h+d], lambda t: .011*(1-.8*t), 6), '#d9a23a', 'wet')
    for s, y in ((-1, .03), (1, -.03)): V.add(tube([(s*.03, y, .46), (s*.03, y+.02, .24), (s*.03, y, 0)], .009, 5), '#23262a', 'fur')
def egret_down(V): egret(V, True)
def dolphin(V):      # an Irrawaddy dolphin: round head, small fin set far back. Its back is all you see
    c = '#77838a'; P = [(1.05, .03, .02), (1.0, .17, .02), (.88, .25, .02), (.60, .30, .0), (.20, .33, .0), (-.25, .29, .02), (-.70, .17, .04), (-1.02, .07, .05), (-1.12, .035, .05)]; n = 16; V.add(loft([[Vector((math.cos(q)*r*.92, y, z+math.sin(q)*r)) for q in [2*math.pi*k/n for k in range(n)]] for y, r, z in P], closed=True, cap=True), c, 'wet', 'body', 180)
    V.add(loft([[Vector((x*(1-t), -.30-.16*t+u*(1-.7*t), .27+.17*t)) for x, u in ((0, .12), (.022, 0), (0, -.10), (-.022, 0))] for t in (0, .5, 1)], closed=True, cap=True), '#69757c', 'wet', 'body', 60); [V.add(loft([[Vector((s*(.02+.36*t), -1.08-.20*t*t-u*(1-.55*t), .05+x)) for x, u in ((.012, .0), (0, .16), (-.012, .0), (0, -.06))] for t in (0, .5, 1)], closed=True, cap=True), '#69757c', 'wet', 'body', 60) for s in (-1, 1)]; [V.add(loft([[Vector((s*(.24+.24*t), .58-.12*t-u*(1-.4*t), -.12-.16*t+x)) for x, u in ((.012, 0), (0, .16), (-.012, 0), (0, -.05))] for t in (0, .5, 1)], closed=True, cap=True), '#69757c', 'wet', 'body', 60) for s in (-1, 1)]
def turtle(V):       # olive ridley, 65 cm
    V.add(warp(ball((0, 0, 0), (.29, .34, .13), (20, 12)), lambda x, y, z: (x, y, max(-.03, z)*(1+.06*math.sin(x*22)*math.cos(y*18)))), '#5d6244', 'wet', 'body', 40); V.add(ball((0, .40, .02), (.065, .095, .06), (10, 8)), '#7c7a58', 'wet'); [V.add(loft([[Vector((s*(.20+.34*t), y0-.16*t*k-u*(1-.6*t), -.01-.03*t+x)) for x, u in ((.012, 0), (0, .11), (-.012, 0), (0, -.04))] for t in (0, .5, 1)], closed=True, cap=True), '#6c6b4c', 'wet', 'body', 60) for s in (-1, 1) for y0, k in ((.24, 1), (-.24, .5))]
def buffalo(V):      # the char people keep them; they stand in the shallows
    c = '#3a3634'; P = [((0, -1.05, 1.10), .22), ((0, -.90, 1.12), .36), ((0, -.4, 1.10), .42), ((0, .25, 1.08), .43), ((0, .70, 1.12), .36), ((0, .98, 1.14), .24), ((0, 1.22, 1.12), .19)]; n = 16; V.add(loft([[Vector((math.cos(q)*r*.80, p[1], p[2]+math.sin(q)*r)) for q in [2*math.pi*k/n for k in range(n)]] for p, r in P], closed=True, cap=True), c, 'fur', 'body', 180); V.add(tube([(0, 1.22, 1.16), (0, 1.42, 1.08), (0, 1.72, .90)], lambda t: .17*(1-.35*t), 10, smooth=3), c, 'fur', 'body', 180)
    for s in (-1, 1): V.add(tube([(s*.10, 1.30, 1.26), (s*.38, 1.20, 1.32), (s*.60, .98, 1.40), (s*.56, .78, 1.52)], lambda t: .045*(1-.8*t), 7, smooth=4), '#8a8378', 'fur'); V.add(poly([(s*.14, 1.28, 1.16), (s*.36, 1.24, 1.10), (s*.30, 1.30, 1.03)], .03, (0, 1, 0)), c, 'fur')
    legs(V, [(-.20, .72, .86, 1), (.20, .62, .86, 1), (-.22, -.76, .88, -1), (.22, -.86, .88, -1)], c, .052); V.add(tube([(0, -1.18, 1.15), (.03, -1.28, .8), (.02, -1.26, .45)], .022, 6, smooth=3), c, 'fur')
# ------------------------------------------------------------------ what a skipper puts on a boat
def x_roof(V): hood(V, -.85, .85, 1.24, .30, .92, '#a88a55', ribs=4); [V.add(cyl(.022, .34, (sx*.61, y, .15), 'z', 7), '#7c5f36', 'plank') for sx in (-1, 1) for y in (-.8, 0, .8)]
def x_lamp(V):       # a storm lantern on a hook
    V.add(tube([(0, 0, 0), (0, 0, .95), (0, .06, 1.06), (0, .20, 1.05)], .014, 6, smooth=3), '#54585c', 'steel'); A = (0, .20, .70); V.add(cyl(.062, .05, (A[0], A[1], A[2]), 'z', 14), '#b8402f', 'worn'); V.add(lathe([(.03, .042), (.09, .062), (.16, .058), (.20, .036)], A, 'z', 14), '#ffe2a8', 'lampw'); V.add(cyl(.045, .05, (A[0], A[1], A[2]+.225), 'z', 12), '#b8402f', 'worn'); V.add(tube([(0, .20-.07, .72), (0, .20-.085, .86), (0, .20, 1.02), (0, .20+.085, .86), (0, .20+.07, .72)], .006, 5, smooth=4), '#54585c', 'steel')
def x_radio(V): V.add(rbox(.30, .10, .19, .015, 2, (0, 0, .105)), '#b8402f', 'worn'); V.add(cyl(.066, .014, (-.065, .054, .10), 'y', 18), '#1c1e20', 'black'); [V.add(cyl(.018, .016, (.07+.05*i, .054, .06), 'y', 10), '#d8d2c2', 'worn') for i in range(2)]; V.add(rbox(.11, .012, .035, .003, 1, (.085, .053, .145)), '#e9e2cf', 'worn'); V.add(tube([(.13, 0, .19), (.24, 0, .62)], .004, 5), '#c9ccd0', 'chrome'); V.add(tube([(-.13, 0, .19), (-.10, 0, .245), (.10, 0, .245), (.13, 0, .19)], .008, 5, smooth=3), '#1c1e20', 'black')
def x_flag(V): boats.flag(V, (0, 0, 0), 2.5, '', .74, .54, ['#ff0000', '#00ff00', '#0000ff'], (0, -.18))       # the three bands are repainted in the colours of a water
def x_icebox(V):     # the ice box, open, for the fish you keep
    c = '#2f77b8'; w, d, h = .70, .46, .34; V.add(rbox(w, d, .05, .01, 1, (0, 0, .03)), c, 'worn'); [V.add(rbox(w, .035, h, .01, 1, (0, s*(d/2-.018), h/2)), c, 'worn') for s in (-1, 1)]; [V.add(rbox(.035, d, h, .01, 1, (s*(w/2-.018), 0, h/2)), c, 'worn') for s in (-1, 1)]; bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=16, y_segments=12, size=.5)
    for v in bm.verts: x, y, z = v.co; v.co = Vector((x*(w-.07), y*(d-.07), h*.66+.022*math.sin(x*31)*math.cos(y*37)+.015*math.sin(x*67+y*51)))
    V.add(new('ice', bm), '#dce9ee', 'wet', 'body', 30)
P0 = '#e2b532'
def p_eye(V): V.add(lathe([(-.03, .0001), (-.03, .12), (0, .15), (.03, .12), (.03, .0001)], (0, 0, .22), 'x', 22), '#f1ecdc', 'paint'); [V.add(lathe([(s*.031, .07), (s*.040, .06), (s*.042, .0001)], (0, 0, .22), 'x', 16), '#17191b', 'paint') for s in (-1, 1)]; V.add(cyl(.028, .16, (0, 0, .04), 'z', 8), '#7a5a3a', 'plank')
def p_bird(V): V.add(warp(ball((0, 0, 0), (.055, .13, .07), (12, 8)), lambda x, y, z: (x, y, z+.20+.35*max(0, y))), '#7a5a3a', 'plank'); V.add(ball((0, .13, .31), (.035, .045, .035), (10, 8)), '#7a5a3a', 'plank'); V.add(tube([(0, .16, .31), (0, .24, .29)], lambda t: .013*(1-.8*t), 6), P0, 'paint'); V.add(poly([(0, -.08, .20), (.07, -.27, .25), (-.07, -.27, .25)], .015, (0, 0, 1)), '#5b4330', 'plank'); [V.add(poly([(s*.05, .07, .24), (s*.10, -.04, .27), (s*.09, -.17, .24), (s*.05, -.08, .18)], .012, (1, 0, 0)), '#c8452f', 'paint') for s in (-1, 1)]; V.add(cyl(.022, .16, (0, 0, .06), 'z', 8), '#7a5a3a', 'plank')
def p_fish(V): V.add(warp(ball((0, 0, 0), (.045, .20, .085), (14, 10)), lambda x, y, z: (x, y, z*(1-.4*max(0, -y)/.2)+.22)), '#a9824f', 'plank'); V.add(poly([(0, -.17, .22), (0, -.30, .33), (0, -.25, .22), (0, -.30, .11)], .02, (1, 0, 0)), '#a9824f', 'plank'); V.add(poly([(0, .06, .29), (0, -.04, .37), (0, -.10, .27)], .012, (1, 0, 0)), '#c8452f', 'paint'); [V.add(ball((s*.036, .13, .235), (.010, .014, .014), (8, 6)), '#17191b', 'paint') for s in (-1, 1)]; V.add(cyl(.022, .16, (0, 0, .06), 'z', 8), '#7a5a3a', 'plank')
def p_rope(V): [V.add(tube([(math.cos(q)*(.10-.006*k), math.sin(q)*(.10-.006*k), .02+.034*k) for q in [6.283*j/16 for j in range(16)]], .021, 7, closed=True), '#c9b27c', 'cloth') for k in range(6)]; V.add(ball((0, 0, .23), (.075, .075, .065), (12, 8)), '#c9b27c', 'cloth'); V.add(tube([(.09, 0, .10), (.13, .05, .02), (.12, .10, -.10)], .016, 6, smooth=3), '#c9b27c', 'cloth')
def p_lamp(V): V.add(cyl(.05, .04, (0, 0, .06), 'z', 12), '#9a864c', 'steel'); V.add(lathe([(.08, .05), (.15, .075), (.24, .070), (.29, .04)], (0, 0, 0), 'z', 16), '#ffe2a8', 'lampw'); V.add(lathe([(.29, .06), (.33, .05), (.37, .012)], (0, 0, 0), 'z', 14), '#9a864c', 'steel'); [V.add(tube([(math.cos(q)*.05, math.sin(q)*.05, .07), (math.cos(q)*.086, math.sin(q)*.086, .18), (math.cos(q)*.05, math.sin(q)*.05, .30)], .006, 5, smooth=3), '#9a864c', 'steel') for q in (0, 1.57, 3.14, 4.71)]
def p_shell(V):
    P = [Vector((math.cos(q)*.13*math.exp(-q*.16), 0, .20+math.sin(q)*.13*math.exp(-q*.16)))+Vector((.018*q-.08, 0, 0)) for q in [i*.45 for i in range(34)]]; V.add(tube(P, lambda t: .075*(1-.93*t), 12), '#e6d3b8', 'paint', 'body', 180); V.add(cyl(.022, .14, (0, 0, .05), 'z', 8), '#7a5a3a', 'plank')
def p_net(V): V.add(ball((0, 0, .20), (.115, .115, .115), (18, 12)), '#2f7f8b', 'glass'); [V.add(tube([Vector((math.cos(q)*.119*math.cos(a), math.sin(q)*.119, .20+math.cos(q)*.119*math.sin(a))) for q in [6.283*j/20 for j in range(20)]], .007, 5, closed=True), '#c9b27c', 'cloth') for a in (0, .785, 1.57, 2.356)]; V.add(tube([(math.cos(q)*.119, math.sin(q)*.119, .20) for q in [6.283*j/20 for j in range(20)]], .009, 5, closed=True), '#c9b27c', 'cloth'); V.add(cyl(.03, .09, (0, 0, .05), 'z', 8), '#c9b27c', 'cloth')
def p_star(V): V.add(poly([(math.sin(k*math.pi/5)*(.16 if k % 2 == 0 else .068), -.02, .24+math.cos(k*math.pi/5)*(.16 if k % 2 == 0 else .068)) for k in range(10)], .04, (0, 1, 0)), P0, 'paint'); V.add(cyl(.022, .16, (0, 0, .06), 'z', 8), '#7a5a3a', 'plank')
# ------------------------------------------------------------------ eyes and a place for words, cut to the bow of each boat
def fit(name):
    got = []; was = set(bpy.data.objects); keep = Hull.build; Hull.build = lambda h, V, *a, **k: got.append(h)
    try: Hull.ribs, r = (lambda *a, **k: None), Hull.ribs; boats.ALL[name](Veh())
    finally: Hull.build = keep; Hull.ribs = r
    for o in [o for o in bpy.data.objects if o not in was]: bpy.data.objects.remove(o, do_unlink=True)
    return got[0]
SPOT = dict(dingi=(.895, .80, .13), bara=(.905, .80, .17), nouka=(.86, .80, .17), moon=(.84, .78, .24), sampan=(.875, .80, .16), trawler=(.875, .80, .26))       # where along the hull, how high, how tall in metres
def eyes(name):
    def f(V):
        h = fit(name); t0, f0, r = SPOT[name]; tall = boats.it(t0, h.s)-boats.it(t0, h.k)
        for sx in (-1, 1):
            for k, (q, c) in enumerate(((1.0, '#f1ecdc'), (.80, '#23414a'), (.56, '#f1ecdc'), (.34, '#17191b'))):
                bm = bmesh.new(); at = lambda a, b: h.pt(min(.995, t0+a*r*q*1.75/h.L), min(.985, f0+b*r*q/tall), sx, .010+.004*k); m = 22; mid = bm.verts.new(at(0, 0)); R0 = [bm.verts.new(at(math.cos(6.2832*j/m)*.5, math.sin(6.2832*j/m)*.5*(1-.25*abs(math.cos(6.2832*j/m))))) for j in range(m)]; R1 = [bm.verts.new(at(math.cos(6.2832*j/m), math.sin(6.2832*j/m)*(1-.25*abs(math.cos(6.2832*j/m))))) for j in range(m)]
                for j in range(m): bm.faces.new((mid, R0[j], R0[(j+1) % m])); bm.faces.new((R0[j], R1[j], R1[(j+1) % m], R0[(j+1) % m]))
                V.add(new('eye', bm), c, 'paint', 'body', 180)
        V.pivot['stem'] = tuple(h.pt(1, 1, 0)); V.pivot['bow'] = tuple(h.pt(t0, 1, 1))
    return f
def words(name):
    def f(V):
        h = fit(name); t0, f0, r = SPOT[name]; t1, t2 = t0-.035-1.9*r*3.4/h.L*1.0, t0-.035; n, m = 18, 3
        for sx in (-1, 1):
            bm = bmesh.new(); L = bm.loops.layers.uv.new('UVMap'); G = [[bm.verts.new(h.pt(t1+(t2-t1)*i/n, f0-.115+.23*j/m, sx, .014)) for i in range(n+1)] for j in range(m+1)]
            for j in range(m):
                for i in range(n):
                    q = bm.faces.new((G[j][i], G[j][i+1], G[j+1][i+1], G[j+1][i]) if sx > 0 else (G[j][i], G[j+1][i], G[j+1][i+1], G[j][i+1]))
                    for l in q.loops: a, b = next((x, y) for y in range(m+1) for x in range(n+1) if G[y][x] is l.vert); l[L].uv = (a/n if sx < 0 else 1-a/n, b/m)       # reads from left to right on both sides
            V.add(new('words', bm), '#f1ecdc', 'paint', 'body', 180)
    return f
def chair(V):        # the wooden bed people rent on the beach, two under one umbrella
    for i in range(7): V.add(rbox(.62, .10, .03, .005, 1, (0, -.72+i*.15, .40)), C('#a3764a', U(.85, 1.12)), 'plank')
    for i in range(5): V.add(rbox(.62, .03, .10, .005, 1, (0, -.86-i*.09, .47+i*.11)), C('#a3764a', U(.85, 1.12)), 'plank')
    [V.add(rbox(.05, .05, .42, .005, 1, (x, y, .20)), '#7c5836', 'plank') for x in (-.27, .27) for y in (-.72, .20)]; [V.add(rbox(.05, 1.05, .05, .005, 1, (x, -.25, .37)), '#7c5836', 'plank') for x in (-.27, .27)]
# ------------------------------------------------------------------ houses from far away: the same outline and colours, a tenth of the triangles. Seen past 120 m
def plate(V, P, col, surf): V.add(loft([[Vector(P[0]), Vector(P[1])], [Vector(P[3]), Vector(P[2])]]), col, surf)
def box5(V, w, d, z0, z1, cols, surf, y=0): a, b = w/2, d/2; [plate(V, ((x0, y0+y, z0), (x1, y1+y, z0), (x1, y1+y, z1), (x0, y0+y, z1)), c, surf) for (x0, y0, x1, y1), c in zip(((-a, b, a, b), (a, b, a, -b), (a, -b, -a, -b), (-a, -b, -a, b)), cols)]
def gable(V, w, d, z, rise, col, over=.35, surf='tin'): a, b = w/2+over, d/2+over; [plate(V, ((s*a, -b, z), (s*a, b, z), (0, b, z+rise), (0, -b, z+rise)), C(col, .96+.06*s), surf) for s in (-1, 1)]; [plate(V, ((-w/2, s*d/2, z), (w/2, s*d/2, z), (0, s*d/2, z+rise*.9), (0, s*d/2, z+rise*.9)), C(col, .6), surf) for s in (-1, 1)]
def hill_hut_far(V):
    W = '#b59a66'; box5(V, 4.0, 4.0, 1.0, 2.95, (W,)*4, 'thatch', -.3); plate(V, ((-2.15, -2.4, 1.03), (2.15, -2.4, 1.03), (2.15, 3.0, 1.03), (-2.15, 3.0, 1.03)), '#9a7f58', 'plank'); plate(V, ((-2.15, 3.0, .90), (2.15, 3.0, .90), (2.15, 3.0, 1.06), (-2.15, 3.0, 1.06)), '#7c5f36', 'plank')
    plate(V, ((-.6, 1.73, 1.05), (.6, 1.73, 1.05), (.6, 1.73, 2.75), (-.6, 1.73, 2.75)), '#3a2e22', 'plank'); [plate(V, ((x-.09, y, -2.6), (x+.09, y, -2.6), (x+.09, y, z), (x-.09, y, z)), '#6d5238', 'plank') for x in (-1.9, 1.9) for y, z in ((-2.1, 1.0), (0, 1.0), (2.95, 3.0))]; gable(V, 4.2, 5.4, 2.95, 1.25, '#98785a')
def tin_house_far(V): box5(V, 5.05, 4.05, .1, 2.55, ('#8fb6b0', '#7f9aa0', '#7f9aa0', '#7f9aa0'), 'tin'); [plate(V, ((x-w, 2.06, a), (x+w, 2.06, a), (x+w, 2.06, b), (x-w, 2.06, b)), c, 'paint') for x, w, a, b, c in ((0, .57, .25, 2.25, '#2f6fb0'), (-1.6, .37, 1.18, 1.92, '#2b3d46'), (1.6, .37, 1.18, 1.92, '#2b3d46'))]; gable(V, 5.2, 4.4, 2.55, 1.05, '#9aa0a2')
def patched_far(V):
    box5(V, 4.85, 4.05, .1, 2.42, ('#947f74', '#8a8a80', '#8f8a80', '#98867a'), 'tin'); plate(V, ((-.55, 2.06, .2), (.55, 2.06, .2), (.55, 2.06, 2.15), (-.55, 2.06, 2.15)), '#5a7a3f', 'worn')
    for s in (-1, 1): [plate(V, ((s*2.85, -2.3+.93*j, 2.42), (s*2.85, -2.3+.93*(j+1), 2.42), (0, -2.3+.93*(j+1), 3.47), (0, -2.3+.93*j, 3.47)), ('#9aa0a2', '#8f5f45', '#a9aca9', '#a2684a', '#878f91')[(j+(s > 0)*2) % 5], 'tin') for j in range(5)]
    plate(V, ((-3.0, 2.0, 2.25), (1.0, 2.0, 2.25), (1.0, 3.5, 1.85), (-3.0, 3.5, 1.85)), '#a88a55', 'thatch'); [plate(V, ((x-.05, 3.4, -.2), (x+.05, 3.4, -.2), (x+.05, 3.4, 1.86), (x-.05, 3.4, 1.86)), '#6d5238', 'plank') for x in (-2.9, .9)]
def thatched_far(V):
    box5(V, 4.2, 3.2, 0, 1.97, ('#a98e5c',)*4, 'thatch'); plate(V, ((-.6, 1.64, .2), (.6, 1.64, .2), (.6, 1.64, 1.85), (-.6, 1.64, 1.85)), '#3a2e22', 'plank'); R4 = lambda a, b, z: [(-a, -b, z), (a, -b, z), (a, b, z), (-a, b, z)]
    for p, q in ((R4(2.9, 2.3, 1.55), R4(1.9, 1.3, 2.7)), (R4(1.9, 1.3, 2.7), R4(1.25, .1, 3.36))): [plate(V, (p[i], p[(i+1) % 4], q[(i+1) % 4], q[i]), C('#8c7444', .92+.06*(i % 2)), 'thatch') for i in range(4)]
ALL = {f.__name__: f for f in (crate, floorfish, icepile, netheap, netpoles, pots, scales, mat, bench, washing, reeds, steps, mooring, logs, notice, patched, thatched, flagfloat, deer, hind, doe, crab, egret, egret_down, dolphin, turtle, buffalo, x_roof, x_lamp, x_radio, x_flag, x_icebox, p_eye, p_bird, p_fish, p_rope, p_lamp, p_shell, p_net, p_star, chair, hill_hut_far, tin_house_far, patched_far, thatched_far)}
ALL['basket'] = lambda V: basket(V, (0, 0, 0), .22, .20)
for _n in SPOT: ALL['eyes_'+_n] = eyes(_n); ALL['words_'+_n] = words(_n)
