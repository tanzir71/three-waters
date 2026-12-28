"""The fisher in the poses the game needs, a woman and a man, and people for the shore. Feet or seat at the origin, looking along +y. Bare feet, checked lungi or trousers hitched up, gamcha. Repaint by exact colour, see CLOTHES."""
from kit import *
from boats import ball, SURF, basket
CLOTHES = dict(m=dict(top='#d7d0bd', low='#2f5f8a', skin='#7a5338', hair='#14110f', wrap='#c4382c'), f=dict(top='#1e7f7a', low='#c9a24a', skin='#835c40', hair='#14110f', wrap='#d9703a'))
def fig(V, who, hip, hands, feet, lean=(0, .06), twist=0, sit=False, s=1.0, look=(0, 0), top=None, low=None, wrap=None):
    C = CLOTHES[who]; T, Lw, K, Hc, W = top or C['top'], low or C['low'], C['skin'], C['hair'], wrap or C['wrap']; H = Vector(hip); up = Vector((lean[0], lean[1], 0)); nk = H+Vector((lean[0], lean[1], .535 if who == 'm' else .515))*s; g = 'body'
    limb = lambda P, rad, col, sf, seg=10: V.add(tube(P, lambda t: rad[0]+(rad[1]-rad[0])*min(1, t*2) if t < .5 else rad[1]+(rad[2]-rad[1])*(t*2-1), seg, smooth=5), col, sf, g, 180); ct, st = math.cos(twist), math.sin(twist)
    rings = []; prof = ((-.10, .172, .128), (.02, .170, .126), (.14, .166, .122), (.3, .156, .112), (.5, .168, .118), (.7, .192, .120), (.85, .184, .106), (.95, .11, .08), (1.0, .062, .060)) if who == 'm' else ((-.42, .205, .170), (-.18, .186, .150), (.02, .168, .130), (.16, .150, .116), (.3, .142, .108), (.5, .156, .122), (.7, .168, .114), (.85, .160, .100), (.95, .10, .075), (1.0, .056, .054))
    for f, w, d in prof:
        c = H.lerp(nk, f)+Vector((0, -.03*math.sin(max(0, f)*3.1), 0)); tw = twist*max(0, f); a, b = math.cos(tw), math.sin(tw); r = []
        for k in range(18): q = 2*math.pi*k/18; x, y = math.copysign(abs(math.cos(q))**.82, math.cos(q))*w*s, math.sin(q)*d*s; r.append(c+Vector((x*a-y*b, x*b+y*a, 0)))
        rings.append(r)
    V.add(loft(rings, closed=True, cap=True), T, 'cloth', g, 180)
    for i, sx in enumerate((-1, 1)):
        sh = H.lerp(nk, .82)+Vector((sx*.182*ct*s, sx*.182*st*s, 0)); hn = Vector(hands[i]); mid = (sh+hn)/2; d = (hn-sh).length; bend = math.sqrt(max(0, (.29*s)**2-(d/2)**2)) if d < .57*s else .02; el = mid+Vector((sx*.55, -.20, -.80)).normalized()*bend
        limb([sh+Vector((-sx*.05, 0, .012)), sh, sh.lerp(el, .60 if who == 'm' else .85)], (.056*s, .063*s, .055*s), T, 'cloth'); limb([sh.lerp(el, .5), el, el.lerp(hn, .95)], (.042*s, .038*s, .026*s), K, 'skin'); V.add(ball(hn, (.034*s, .044*s, .030*s), (10, 8)), K, 'skin', g, 180); fd = (hn-el).normalized()
        for k in range(3): V.add(tube([hn+Vector((sx*(k-1)*.016, 0, 0)), hn+fd*.045+Vector((sx*(k-1)*.016, .01, -.018))], .009*s, 5), K, 'skin', g, 180)
        hp = H+Vector((sx*.092*s, .01, -.02)); ft = Vector(feet[i]); d = (ft-hp).length; bend = math.sqrt(max(0, (.43*s)**2-(d/2)**2)); kn = (hp+ft)/2+Vector((sx*(.38 if sit else .12), .75, .60 if sit else .10)).normalized()*bend
        limb([hp, hp.lerp(kn, .5), kn, kn.lerp(ft, .22)] if who == 'm' else [hp, hp.lerp(kn, .5), kn, kn.lerp(ft, .72)], (.092*s, .078*s, .062*s), Lw, 'cloth', 12); limb([kn.lerp(ft, .12), kn.lerp(ft, .5), ft+Vector((0, -.015, .05))], (.050*s, .050*s, .033*s), K, 'skin'); V.add(warp(rbox(.085*s, .225*s, .055*s, .024, 3, (0, 0, 0)), lambda x, y, z: (ft.x+x*(1+.25*(y > 0)), ft.y+.045+y, ft.z+.028+z*(1-.35*max(0, y/.11)))), K, 'skin', g, 180)
    if who == 'm' and not sit:       # the lungi, hitched to the knee
        a, b = Vector(feet[0]), Vector(feet[1]); m = (a+b)/2; sp = abs(a.x-b.x); V.add(loft([[Vector((H.x+(m.x-H.x)*t+math.cos(q)*(w+sp*.42*t)*(1+.05*t*math.sin(q*7)), H.y+(m.y-H.y)*t*.7+.02+math.sin(q)*(w*.78+abs(a.y-b.y)*.35*t)*(1+.05*t*math.cos(q*6)), H.z+.03-(.50*t)*s)) for q in [2*math.pi*k/28 for k in range(28)]] for t, w in ((0, .160), (.3, .180), (.65, .165), (1, .150))], closed=True), Lw, 'cloth', g, 180)
    if sit and who == 'm': V.add(loft([[H+Vector((math.cos(q)*w, y+math.sin(q)*.09, z+math.sin(q)*h))*1.0 for q in [2*math.pi*k/18 for k in range(18)]] for y, z, w, h in ((-.10, -.01, .17, .08), (.10, .05, .20, .11), (.28, .11, .22, .12), (.38, .10, .225, .10))], closed=True), Lw, 'cloth', g, 180)
    V.add(tube([nk-Vector((0, 0, .03)), nk+Vector((0, .014, .08))*s], .050*s, 10, cap=False), K, 'skin', g, 180); hd = nk+Vector((look[0]*.04, .020+look[1]*.03, .150))*s; cl, sl = math.cos(look[0]+twist*.6), math.sin(look[0]+twist*.6); L = lambda x, y, z: hd+Vector((x*cl-y*sl, x*sl+y*cl, z+y*look[1]*.4))
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=18, v_segments=14, radius=1)
    for v in bm.verts: x, y, z = v.co; j = 1-.20*max(0, -z)**1.2; v.co = L(x*.076*s*j, (y*.098+.012*max(0, -z)*max(0, y))*s, z*.118*s)
    V.add(new('head', bm), K, 'skin', g, 180); nose = ball((0, 0, 0), (.013*s, .020*s, .022*s), (8, 6)); V.add(warp(nose, lambda x, y, z: L(x, y+.098*s, z-.012*s)), K, 'skin', g, 180)
    for sx in (-1, 1): V.add(warp(ball((0, 0, 0), (.010*s, .010*s, .007*s), (8, 6)), lambda x, y, z: L(x+sx*.030*s, y+.086*s, z+.016*s)), '#17110d', 'skin', g, 180); V.add(warp(rbox(.030*s, .010*s, .006*s, .002, 1), lambda x, y, z: L(x+sx*.031*s, y+.089*s, z+.036*s)), Hc, 'hair', g, 180); V.add(warp(rbox(.016*s, .034*s, .054*s, .006, 1), lambda x, y, z: L(x+sx*.077*s, y-.006, z-.008)), K, 'skin', g, 180)
    V.add(warp(rbox(.036*s, .010*s, .007*s, .003, 1), lambda x, y, z: L(x, y+.090*s, z-.050*s)), '#6b3a30', 'skin', g, 180)
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=14, radius=1); bmesh.ops.delete(bm, geom=[f for f in bm.faces if (lambda c: c.z < .12-.75*max(0, -c.y)+(.55 if c.y > .45 else 0))(f.calc_center_median())], context='FACES')
    for v in bm.verts: x, y, z = v.co; v.co = L(x*.083*s, y*.106*s-.004, z*.126*s+.002)
    V.add(solid(new('hair', bm), .008, 0), Hc, 'hair', g, 180)
    if who == 'm':       # gamcha wound round the head, one end hanging
        for k in range(3): V.add(tube([L(math.cos(q)*(.087-.004*k)*s, math.sin(q)*(.107-.006*k)*s-.006, (.044+.020*k+.012*math.sin(q+k*1.4))*s) for q in [2*math.pi*j/16 for j in range(16)]], .017*s, 7, closed=True), W, 'cloth', g, 180)
        V.add(solid(loft([[L(.045+x+.01*math.sin(z*18), -.112-.03*abs(z)*2, .05+z) for x in (-.035, 0, .035)] for z in (0, -.07, -.14, -.21)]), .006, 0), W, 'cloth', g, 180)
    else:                # scarf over the hair, wound at the neck, out of the way of the work
        bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=22, v_segments=16, radius=1); bmesh.ops.delete(bm, geom=[f for f in bm.faces if (lambda c: c.y > .50-.30*max(0, c.z) and c.z < .80)(f.calc_center_median())], context='FACES')
        for v in bm.verts: x, y, z = v.co; v.co = L(x*.096*s*(1+.10*max(0, -z)), y*.116*s-.008, z*.134*s)
        V.add(solid(new('scarf', bm), .008, 0), W, 'cloth', g, 180); [V.add(tube([nk+Vector((math.cos(q)*(.085+.012*k), math.sin(q)*(.085+.012*k)-.005, .015-.028*k+.012*math.sin(2*q+k))) for q in [2*math.pi*j/16 for j in range(16)]], .024, 7, closed=True), W, 'cloth', g, 180) for k in range(2)]
P = {}
def pose(n, **k):
    for who in 'mf': P[f'{n}_{who}'] = (lambda V, who=who, k=k: fig(V, who, **k))
pose('sit', hip=(0, 0, .09), hands=[(-.16, .34, .30), (.03, .36, .56)], feet=[(-.19, .46, -.14), (.20, .50, -.14)], sit=True, lean=(0, .02))
pose('stand', hip=(0, 0, .88), hands=[(-.24, .10, .78), (.03, .30, 1.02)], feet=[(-.17, .06, 0), (.16, -.12, 0)], lean=(0, .03))
pose('cast', hip=(0, 0, .86), hands=[(-.02, .47, 1.13), (.10, .29, 1.02)], feet=[(-.18, .22, 0), (.17, -.18, 0)], lean=(0, .05), twist=.25)
pose('fight', hip=(0, -.06, .80), hands=[(-.02, .46, 1.02), (.10, .26, .90)], feet=[(-.20, .30, 0), (.20, -.16, 0)], lean=(0, -.13), twist=.15)
pose('haul', hip=(0, -.10, .72), hands=[(-.17, .52, .66), (.15, .44, .78)], feet=[(-.21, .20, 0), (.21, -.10, 0)], lean=(0, .30), look=(0, -.5))
pose('throw', hip=(0, 0, .84), hands=[(-.30, .42, 1.18), (.34, .30, 1.10)], feet=[(-.20, .24, 0), (.20, -.20, 0)], lean=(0, .10), twist=.55)
pose('hold', hip=(0, 0, .88), hands=[(-.27, .34, 1.10), (.27, .34, 1.10)], feet=[(-.13, .02, 0), (.13, -.02, 0)], lean=(0, -.02))
SH = [('a', 'm', '#b8c4c8', '#5a3b2e', '#e2b532'), ('b', 'm', '#c4382c', '#3c4a3a', '#d7d0bd'), ('c', 'm', '#2f6fb0', '#6b5a48', '#3b8f86'), ('d', 'f', '#8a2f55', '#2c3f52', '#e2b532'), ('e', 'f', '#d9703a', '#4a6a3c', '#d7d0bd')]
for n, who, t, l, w in SH: P['shore_'+n] = lambda V, who=who, t=t, l=l, w=w: fig(V, who, (0, 0, .88), [(-.25, .06, .74), (.25, .08, .74)], [(-.12, .03, 0), (.12, -.03, 0)], top=t, low=l, wrap=w)
P['shore_basket'] = lambda V: (fig(V, 'f', (0, 0, .88), [(-.20, .30, 1.0), (.20, .30, 1.0)], [(-.12, .03, 0), (.12, -.03, 0)], top='#3d6b8f', low='#7a3f2c', wrap='#e9e2cf'), basket(V, (0, .36, .88), .22, .20))
ALL = P
