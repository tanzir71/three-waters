"""What stands on the shore and in the water. z = 0 is the ground, or the waterline for things that float or stand in water. Front is +y."""
from kit import *
from boats import ball, basket, can, tyre, coil, netpile, icebox, flag, R, U, SURF
SURF.update(plaster=(.9, 0, 0, .08), rock=(.85, 0, .1, .12))
def post(V, x, y, z0, z1, r=.07, col='#6d5238'): V.add(tube([(x, y, z0), (x+U(-.03, .03), y+U(-.03, .03), z1)], lambda t: r*(1.05-.12*t), 8), col, 'plank')
def board(V, w, d, at, col, t=.035): V.add(rbox(w, d, t, .005, 1, at), tuple(c*(1+U(-.12, .10)) for c in hexc(col)), 'plank')
def jetty(V):        # 4 m of it, 2.2 m wide, deck at 1.0
    for y in (-1.6, 0, 1.6): [post(V, sx*.98, y, -4.2, 1.06) for sx in (-1, 1)]; V.add(tube([(-1.1, y, .90), (1.1, y, .90)], .055, 7), '#5d4630', 'plank')
    for i in range(22): board(V, 2.2+U(-.05, .05), .165, (U(-.02, .02), -1.92+i*.183, 1.0), '#8f7552')
def jetty_head(V): 
    for x in (-2.6, 0, 2.6): [post(V, x, y, -4.2, 1.35 if y > 0 else 1.0) for y in (-1.3, 1.3)]
    for i in range(30): board(V, .185, 3.0+U(-.05, .05), (-2.9+i*.2, 0, 1.0), '#8f7552')
    tyre(V, (-1.3, 1.62, .62), 'y', .30); tyre(V, (1.3, 1.62, .60), 'y', .30)
def ghat(V):         # concrete steps into the water, 9 m wide
    for i in range(9): V.add(rbox(9, .62, .9, .02, 1, (0, 2.6-i*.60, -2.05+i*.26)), '#a8a294', 'plaster')
    [V.add(rbox(.34, 5.9, .34, .03, 1, (sx*4.6, .2, -.25)), '#b9b2a2', 'plaster') for sx in (-1, 1)]; [V.add(cyl(.05, .85, (sx*4.6, 2.4-i*1.25, .30+0*i), 'z', 10), '#2f6fb0', 'paint') for sx in (-1, 1) for i in range(4)]
def roof(V, w, d, z, rise, col='#8d9498', over=.35):
    for sx in (-1, 1): V.add(solid(loft([[Vector((sx*(w/2+over)*(1-t), -d/2-over+(d+2*over)*j/14, z+rise*t+.018*math.sin(j*3.14159))) for t in (1, .66, .33, 0)] for j in range(15)]), .02, 0), tuple(c*(1+U(-.08, .08)) for c in hexc(col)), 'tin', 'body', 30)
    V.add(tube([(0, -d/2-over, z+rise+.01), (0, d/2+over, z+rise+.01)], .05, 6), '#6f7579', 'tin')
def hill_hut(V):     # bamboo house on posts, verandah to the water
    for x in (-1.9, 0, 1.9): [post(V, x, y, -2.6, 1.0, .08) for y in (-2.1, 0, 1.9, 3.0)]
    for i in range(27): board(V, 4.3, .20, (0, -2.35+i*.205, 1.02), '#9a7f58')
    W = '#b59a66'; V.add(rbox(.05, 4.0, 1.9, .01, 1, (-1.95, -.3, 1.98)), W, 'thatch'); V.add(rbox(.05, 4.0, 1.9, .01, 1, (1.95, -.3, 1.98)), W, 'thatch'); V.add(rbox(3.9, .05, 1.9, .01, 1, (0, -2.28, 1.98)), W, 'thatch'); V.add(rbox(1.35, .05, 1.9, .01, 1, (-1.27, 1.68, 1.98)), W, 'thatch'); V.add(rbox(1.35, .05, 1.9, .01, 1, (1.27, 1.68, 1.98)), W, 'thatch'); V.add(rbox(1.2, .04, 1.85, .01, 1, (0, 1.60, 1.96)), '#4a3a2a', 'plank')
    for sx in (-1, 1): V.add(rbox(.06, .8, .62, .01, 1, (sx*1.96, -.2, 2.2)), '#3a2e22', 'plank'); [V.add(cyl(.045, 2.1, (sx*x, y, 2.05), 'z', 7), '#7c5f36', 'plank') for x, y in ((1.95, 2.85), (1.95, 1.7), (1.95, -2.3))]
    V.add(tube([(-2.0, 2.92, 1.75), (2.0, 2.92, 1.75)], .03, 6), '#8a6b3e', 'plank'); roof(V, 4.2, 5.4, 2.95, 1.25, '#98785a'); [board(V, .9, .12, (0, 3.35+i*.22, .82-i*.22), '#8f7552') for i in range(5)]; can(V, (1.3, 2.4, 1.04)); basket(V, (-1.4, 2.4, 1.04), .24, .26)
def tin_house(V):
    c = '#7f9aa0'; V.add(rbox(5.2, 4.2, .35, .03, 1, (0, 0, .12)), '#a39a88', 'plaster'); [V.add(warp(rbox(w, .04, 2.3, 0, 1, (0, 0, 0), .16 if False else 0), lambda x, y, z: (x, y, z)), c, 'tin') for w in ()]
    for sx in (-1, 1): V.add(rbox(.05, 4.0, 2.3, .01, 1, (sx*2.5, 0, 1.4)), c, 'tin')
    V.add(rbox(5.0, .05, 2.3, .01, 1, (0, -2.0, 1.4)), c, 'tin'); [V.add(rbox(1.9, .05, 2.3, .01, 1, (sx*1.55, 2.0, 1.4)), '#8fb6b0', 'tin') for sx in (-1, 1)]; V.add(rbox(1.15, .05, 2.0, .01, 1, (0, 1.98, 1.25)), '#2f6fb0', 'paint'); V.add(rbox(1.3, .07, .3, .01, 1, (0, 2.0, 2.4)), '#8fb6b0', 'tin'); [V.add(rbox(.75, .09, .75, .01, 1, (sx*1.6, 2.02, 1.55)), '#2b3d46', 'plank') for sx in (-1, 1)]; roof(V, 5.2, 4.4, 2.55, 1.05, '#9aa0a2')
def shed(V):         # the landing: long roof, open sides, ice and baskets
    V.add(rbox(18, 9, .5, .04, 1, (0, 0, .15)), '#a8a294', 'plaster')
    for x in (-8.4, -4.2, 0, 4.2, 8.4): [V.add(rbox(.32, .32, 3.4, .03, 1, (x, sy*4.0, 2.0)), '#d8d2c2', 'plaster') for sy in (-1, 1)]; V.add(tube([(x, -4.0, 3.6), (x, 0, 5.0), (x, 4.0, 3.6)], .06, 6), '#5f6d72', 'black')
    for sy in (-1, 1): V.add(solid(loft([[Vector((-9.4+18.8*j/24, sy*4.9*(1-t), 3.55+1.55*t+.02*math.sin(j*3.1416))) for t in (1, .5, 0)] for j in range(25)]), .03, 0), '#a8553f', 'tin', 'body', 30)
    V.add(rbox(7.5, .08, .8, .01, 1, (0, 4.95, 3.55)), '#2f6fb0', 'paint')
    for i in range(16): basket(V, (U(-8, 8), U(-3.2, 3.6), .40), U(.24, .34), U(.22, .32))
    for i in range(6): icebox(V, (-7+i*2.8, -2.4+U(-.4, .4), .40), (1.1, .7, .62), ('#2f77b8', '#c9402f', '#2f9e55')[i % 3])
    for i in range(5): V.add(rbox(.9, .5, .28, .03, 2, (U(-6, 6), U(0, 3), .52)), '#dfe9ec', 'worn')
def stall(V):        # tea by the water
    [post(V, x, y, -.3, 2.3 if y > 0 else 2.0, .05) for x in (-1.3, 1.3) for y in (-1, 1)]; V.add(rbox(2.9, .6, .08, .01, 1, (0, .75, .92)), '#8f7552', 'plank'); V.add(rbox(2.8, .05, .85, .01, 1, (0, 1.02, .5)), '#2f9e55', 'worn'); V.add(solid(loft([[Vector((-1.8+3.6*j/8, y, z+.05*math.sin(j*1.3))) for y, z in ((-1.5, 2.02), (0, 2.22), (1.6, 2.40))] for j in range(9)]), .02, 0), '#2f6fb0', 'cloth'); [V.add(cyl(.09, .22, (-.9+i*.24, .72, 1.07), 'z', 10), c, 'worn') for i, c in enumerate(('#d8d2c2', '#c9402f', '#e2b532', '#d8d2c2', '#2f9e55'))]; V.add(cyl(.16, .30, (.8, .72, 1.11), 'z', 14), '#9aa0a2', 'steel'); board(V, 2.2, .30, (0, 1.75, .42), '#8f7552'); [post(V, x, 1.75, -.1, .42, .035) for x in (-.9, .9)]
def rack(V):         # split fish drying on lines, 4 m
    for y in (-1.9, 0, 1.9): [post(V, sx*.75, y, -.2, 1.75, .035, '#b3965c') for sx in (-1, 1)]; [V.add(tube([(-.85, y, z), (.85, y, z)], .024, 6), '#a98a50', 'plank') for z in (.75, 1.25, 1.7)]
    for z in (.75, 1.25, 1.7):
        for x in (-.6, -.2, .2, .6):
            V.add(tube([(x, -2, z+.03), (x, 2, z+.03)], .010, 5), '#8a7350', 'plank')
            for i in range(15): y = -1.85+i*.262+U(-.03, .03); L = U(.20, .34); V.add(warp(rbox(.012, .085, L, .004, 1), lambda a, b, c: (x+a+.02*math.sin(c*9), y+b*(1-.6*abs(c)/L), z-L/2+c)), ('#c8b89a', '#d6c9ac', '#b09a78')[i % 3], 'worn', 'body', 60)
def stakes(V):       # poles that hold a set net against the tide
    for i in range(5): post(V, -4+i*2, U(-.15, .15), -4.5, 1.5+U(-.3, .35), .05, '#7c6244')
    V.add(tube([(-4, 0, .55), (-2, 0, .38), (0, 0, .5), (2, 0, .36), (4, 0, .52)], .014, 5, smooth=4), '#3b8f86', 'cloth'); [V.add(ball((-3.6+i*.8, 0, .02), (.07, .10, .07), (10, 8)), '#f1efe6', 'foam') for i in range(10)]
def liftnet(V):      # dharma jal: four bent poles and a square net, hanging out over the water
    A = Vector((0, 1.0, 5.0)); [V.add(tube([A, (sx*1.6, 1.0+sy*1.6, 3.9), (sx*3.0, 1.0+sy*3.0, 1.9)], .035, 6, smooth=4), '#b3965c', 'plank') for sx in (-1, 1) for sy in (-1, 1)]; V.add(tube([(0, -4.2, .2), (0, -1.4, 3.0), A], .055, 7, smooth=4), '#8a6b3e', 'plank'); V.add(tube([(0, -4.4, 1.4), (0, -1.4, 3.05)], .02, 5), '#c9b27c', 'cloth')
    V.add(loft([[Vector((-3+6*i/12, 1.0-3+6*j/12, 1.9-1.35*(1-((i-6)/6)**2)*(1-((j-6)/6)**2))) for i in range(13)] for j in range(13)]), '#5d9c96', 'net', 'body', 180)
def buoy(V): V.add(lathe([(-.55, .0001), (-.45, .20), (0, .27), (.20, .24), (.30, .06), (1.9, .035), (1.92, .0001)], (0, 0, 0), 'z', 16), '#d8392f', 'worn'); V.add(lathe([(-.02, .272), (.10, .264)], (0, 0, 0), 'z', 16), '#f1efe6', 'worn'); flag(V, (0, 0, 1.4), .55, '#e8872b', .42, .30)
def floats(V): [V.add(ball((U(-.02, .02), -1.5+i*.5, .02+U(-.02, .02)), (.075, .11, .075), (10, 8)), ('#f1efe6', '#f1efe6', '#e8872b')[i % 3], 'foam') for i in range(7)]; V.add(tube([(0, -1.6, .03), (0, 1.6, .03)], .009, 5), '#3b8f86', 'cloth')
def umbrella(V):     # Cox's Bazar beach: two long chairs under one umbrella
    V.add(cyl(.028, 2.5, (0, 0, 1.2), 'z', 8), '#d8d2c2', 'worn'); n = 12; [V.add(solid(loft([[Vector((math.cos(q)*r, math.sin(q)*r, z)) for q in (6.2832*k/n, 6.2832*(k+.5)/n, 6.2832*(k+1)/n)] for r, z in ((.02, 2.62), (.75, 2.42), (1.4, 2.02), (1.42, 1.86))]), .01, 0), ('#d8392f', '#f1efe6')[k % 2], 'cloth') for k in range(n)]
    for sx in (-1, 1): V.add(loft([[Vector((sx*.75+w, y, z)) for w in (-.32, .32)] for y, z in ((-.95, .95), (-.35, .42), (.35, .38), (.95, .36))]), ('#2f6fb0', '#2f9e55')[sx > 0], 'cloth'); [V.add(tube([(sx*.75+w, -.95, .95), (sx*.75+w, -.35, .42), (sx*.75+w, .95, .36)], .025, 6), '#8f7552', 'plank') for w in (-.33, .33)]; [post(V, sx*.75+w, y, -.1, .4, .025) for w in (-.33, .33) for y in (-.35, .85)]
def geobags(V): [V.add(warp(rbox(1.25, .75, .34, .15, 3), lambda x, y, z, a=U(-.5, .5), p=(U(-2.2, 2.2), U(-.9, .9), .12+.26*(i // 9)+U(-.04, .04)): (p[0]+x*math.cos(a)-y*math.sin(a), p[1]+x*math.sin(a)+y*math.cos(a), p[2]+z)), ('#7c8076', '#6a7563', '#8b8b80')[i % 3], 'cloth', 'body', 60) for i in range(20)]
def stump(V):        # a tree the water took
    V.add(tube([(0, 0, -2.5), (.05, .02, 0), (-.10, .10, 1.5), (.12, .05, 2.8)], lambda t: .17*(1-.62*t), 9, smooth=4), '#6f665b', 'plank'); [V.add(tube([(-.05*k, .05, 1.0+.5*k), (sx*(.5+.1*k), .3*sy, 1.5+.5*k), (sx*(.9+.1*k), .5*sy, 2.1+.45*k)], lambda t: .06*(1-.8*t), 6, smooth=3), '#6f665b', 'plank') for k, (sx, sy) in enumerate(((1, 1), (-1, .6), (.7, -1)))]
def roots(V):        # what the sea leaves of a mangrove
    V.add(tube([(0, 0, .55), (.10, .05, 1.0), (.0, .15, 1.8)], lambda t: .20*(1-.5*t), 9, smooth=3), '#5c5247', 'plank')
    for k in range(13): q = 6.283*k/13+U(-.2, .2); r = U(.8, 1.7); V.add(tube([(math.cos(q)*.10, math.sin(q)*.10, .62), (math.cos(q)*r*.5, math.sin(q)*r*.5, U(.35, .6)), (math.cos(q)*r, math.sin(q)*r, -.15)], lambda t: .055*(1-.6*t), 6, smooth=3), '#5c5247', 'plank')
def bridge(V):       # the hanging bridge: two towers, a long sagging deck in red and yellow, 44 m
    L = 44; dz = lambda y: 4.4-1.0*(1-(2*y/L)**2)
    for sy in (-1, 1): [V.add(rbox(.55, .55, 13, .04, 1, (sx*1.5, sy*L/2, 3.2)), '#c9b98c', 'plaster') for sx in (-1, 1)]; V.add(rbox(3.6, .6, .5, .04, 1, (0, sy*L/2, 9.4)), '#c9b98c', 'plaster')
    for i in range(88): y = -L/2+(i+.5)*.5; board(V, 2.3, .44, (0, y, dz(y)), '#a0502f' if i % 8 else '#e2b532', .05)
    for sx in (-1, 1):
        V.add(tube([(sx*1.35, -L/2+L*i/24, 9.3-4.0*(1-(2*i/24-1)**2)) for i in range(25)], .055, 6), '#8f3a2a', 'paint'); [V.add(tube([(sx*1.22, -L/2+L*i/24, dz(-L/2+L*i/24)+z) for i in range(25)], .028, 5), c, 'paint') for z, c in ((1.05, '#e2b532'), (.55, '#c8452f'))]
        for i in range(1, 44): y = -L/2+i; V.add(tube([(sx*1.35, y, 9.3-4.0*(1-(2*y/L)**2)), (sx*1.22, y, dz(y))], .014, 4), '#8f3a2a', 'paint')
def fall(V):         # rock step with water over it, 22 m high. The water sheet is its own shape
    bm = bmesh.new(); n, m = 26, 22; G = []
    for j in range(m+1):
        t = j/m; row = []
        for i in range(n+1):
            x = -11+22*i/n; w = math.exp(-(x/2.4)**2); z = -1+24*t; y = -4.8*t**1.4+1.6*math.sin(x*.9+t*5)*.5+1.1*math.sin(x*2.3+t*11)*.4+U(-.25, .25)-1.2*w; row.append(bm.verts.new((x*(1+.25*(1-t)), y-.055*x*x*(.4+.6*t), z-.02*x*x)))
        G.append(row)
    [bm.faces.new((G[j][i], G[j][i+1], G[j+1][i+1], G[j+1][i])) for j in range(m) for i in range(n)]; V.add(new('cliff', bm), '#6d675c', 'rock', 'body', 28)
    bm = bmesh.new(); L = bm.loops.layers.uv.new('UVMap'); G = [[bm.verts.new(((-1.5+3*i/8)*(1+.35*(1-t)), -4.8*t**1.4-.35+.5*(1-t)+.12*math.sin(i*1.9+t*9), -.6+23*t)) for i in range(9)] for t in [j/24 for j in range(25)]]
    for j in range(24):
        for i in range(8):
            f = bm.faces.new((G[j][i], G[j][i+1], G[j+1][i+1], G[j+1][i]))
            for l, (a, b) in zip(f.loops, ((i, j), (i+1, j), (i+1, j+1), (i, j+1))): l[L].uv = (a/8, b/24)
    V.add(new('sheet', bm), '#e8eef0', 'worn', 'sheet', 180)
def lighthouse(V): V.add(lathe([(0, 2.6), (1.2, 2.5), (1.25, 2.2), (17, 1.45), (17.05, 2.1), (17.35, 2.1), (17.4, 1.2), (19.6, 1.2), (19.7, 1.5), (20.6, .25), (21.4, .08), (21.5, .0001)], (0, 0, 0), 'z', 28), '#ece7da', 'plaster'); [V.add(lathe([(z, r+.02), (z+2.6, r-.10)], (0, 0, 0), 'z', 28), '#c8452f', 'paint') for z, r in ((3.6, 2.10), (9.0, 1.86), (14.2, 1.62))]; V.add(lathe([(17.7, 1.24), (19.3, 1.24)], (0, 0, 0), 'z', 20), '#26343b', 'glass')
def trolley(V):      # the cradle that carries boats over the dam: two rails' width, four wheels, two bunks
    [V.add(rbox(.16, 5.2, .20, .02, 1, (sx*.85, 0, .55)), '#c8a02c', 'worn') for sx in (-1, 1)]; [V.add(rbox(2.2, .18, .18, .02, 1, (0, y, .52)), '#c8a02c', 'worn') for y in (-2.2, 0, 2.2)]; [V.add(cyl(.26, .12, (sx*.95, y, .26), 'x', 18), '#3b3d40', 'steel') for sx in (-1, 1) for y in (-2.0, 2.0)]; [V.add(rbox(.30, 4.4, .22, .08, 3, (sx*.55, 0, .76)), '#5b4330', 'cloth') for sx in (-1, 1)]; V.add(tube([(0, 2.6, .55), (0, 3.6, .7)], .02, 5), '#2a2c2f', 'black')
def rail(V):         # 6 m of track on sleepers
    [V.add(rbox(.07, 6.02, .13, .01, 1, (sx*.95, 0, .12)), '#6d5a4e', 'steel') for sx in (-1, 1)]; [V.add(rbox(2.5, .20, .10, .01, 1, (0, -2.7+i*.9, .03)), '#6a5a4a', 'plank') for i in range(7)]
def stone(V): bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1); [setattr(v, 'co', Vector((v.co.x*1.0, v.co.y*.8, v.co.z*.55))*(1+.20*math.sin(v.co.x*3.1+1)*math.cos(v.co.y*4.3)+.10*math.sin(v.co.z*7+v.co.x*5))) for v in bm.verts]; V.add(new('stone', bm), '#5b5a4c', 'rock', 'body', 40)
ALL = {f.__name__: f for f in (jetty, jetty_head, ghat, hill_hut, tin_house, shed, stall, rack, stakes, liftnet, buoy, floats, umbrella, geobags, stump, roots, bridge, fall, lighthouse, trolley, rail, stone)}
