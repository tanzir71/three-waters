"""python3 build.py --out <folder> [names]   Builds boats, people and things, bakes soft shade into the colours, writes one GLB each plus sizes.json. Needs bpy 5.3.1, numpy. Front is +Z in the game."""
import sys, os, json, importlib, numpy as np
from kit import *
from mathutils.bvhtree import BVHTree
a = sys.argv[1:]; out = a[a.index('--out')+1]; os.makedirs(out, exist_ok=True); ALL = {}
for m in ('boats', 'folk', 'things', 'crew', 'extra'):
    if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), m+'.py')): M = importlib.import_module(m); ALL.update({k: (f, m) for k, f in M.ALL.items()})
names = [x for x in a if x in ALL] or list(ALL); info = json.load(open(out+'/sizes.json')) if os.path.exists(out+'/sizes.json') else {}
rng = np.random.default_rng(3); D = rng.normal(size=(24, 3)); D /= np.linalg.norm(D, axis=1)[:, None]; D = [Vector(d) for d in D]
THIN = dict(hill_hut=.30, tin_house=.42, shed=.45, umbrella=.40, geobags=.40, rack=.6, ghat=.5, jetty=.7, crew_m=.72, crew_f=.72, folk_m=.40, folk_f=.40)
def make(f, reach=.9, ground=None, split=0, thin=1, dark=.12):
    V = Veh(); random.seed(7); f(V); objs = {}
    if thin < 1 and 'rudder' in V.groups: V.groups['body'] += V.groups.pop('rudder'); [bpy.data.objects.remove(o, do_unlink=True) for o in V.groups.pop('prop', [])]; V.pivot = {}
    keep = {o for L in V.groups.values() for o in L}
    for g, L in V.groups.items():
        bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in L]; bpy.context.view_layer.objects.active = L[0]
        for o in L:
            if not o.data.uv_layers: o.data.uv_layers.new(name='UVMap')
        if len(L) > 1: bpy.ops.object.join()
        o = bpy.context.view_layer.objects.active; o.name = g; o.data.name = g; objs[g] = o; bm = bmesh.new(); bm.from_mesh(o.data)
        for _ in range(split): bmesh.ops.subdivide_edges(bm, edges=[e for e in bm.edges if e.calc_length() > 1.15], cuts=1, use_grid_fill=True)
        bmesh.ops.triangulate(bm, faces=[p for p in bm.faces if len(p.verts) > 4]); bm.to_mesh(o.data); bm.free()
        if thin < 1 and g == 'body': m = o.modifiers.new('d', 'DECIMATE'); m.ratio = thin; apply(o)
    vs, fs = [], []
    for g, o in objs.items(): k = len(vs); vs += [v.co.copy() for v in o.data.vertices]; fs += [[k+i for i in p.vertices] for p in o.data.polygons]
    if ground is not None: k = len(vs); vs += [Vector((x, y, ground)) for x, y in ((-9, -9), (9, -9), (9, 9), (-9, 9))]; fs.append([k, k+1, k+2, k+3])
    T = BVHTree.FromPolygons(vs, fs)
    for g, o in objs.items():
        me = o.data; ao = np.ones(len(me.vertices))
        for i, v in enumerate(me.vertices):
            n = v.normal; h = w = 0
            for d in D:
                e = d+n*1.02
                if e.length < .05: continue
                e.normalize(); w += 1; hit = T.ray_cast(v.co+n*.005, e, reach)
                if hit[0] is not None: h += 1-(hit[3]/reach)**.7*.6
            ao[i] = max(dark, 1-h/max(1, w)*(1 if dark < .3 else .72))
        c = me.color_attributes['Col']; buf = np.empty(len(me.loops)*4, np.float32); c.data.foreach_get('color', buf); buf = buf.reshape(-1, 4); li = np.empty(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', li); buf[:, 3] = ao[li]; c.data.foreach_set('color', buf.ravel())
    for g, p in V.pivot.items():
        if g in objs and isinstance(p, tuple): o = objs[g]; o.data.transform(Matrix.Translation(-Vector(p))); o.location = p
    for o in objs.values():
        o.data.transform(Matrix.Rotation(math.pi, 4, 'Z')); o.location = Matrix.Rotation(math.pi, 4, 'Z') @ o.location
        if 'Mat' in o.data.color_attributes: o.data.color_attributes['Mat'].name = '_MAT'
        m = bpy.data.materials.new(o.name); o.data.materials.clear(); o.data.materials.append(m)
    tris = sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in objs.values()); return V, objs, tris
def export(path): bpy.ops.export_scene.gltf(filepath=path, export_format='GLB', export_yup=True, export_attributes=True, export_vertex_color='ACTIVE', export_active_vertex_color_when_no_material=True, export_all_vertex_colors=False, export_apply=False, export_normals=True, export_animations=False)
for n in [n for n in names if ALL[n][1] == 'boats']:
    bpy.ops.wm.read_factory_settings(use_empty=True); V, objs, tris = make(ALL[n][0]); lo = [min(min((o.matrix_world @ Vector(c))[i] for c in o.bound_box) for o in objs.values()) for i in range(3)]; hi = [max(max((o.matrix_world @ Vector(c))[i] for c in o.bound_box) for o in objs.values()) for i in range(3)]
    export(f'{out}/{n}.glb'); info[n] = dict(size=[round(hi[i]-lo[i], 2) for i in range(3)], triangles=tris, pivots={k: [round(x, 3) for x in (-p[0], p[2], p[1])] if isinstance(p, tuple) else p for k, p in V.pivot.items()}, kb=round(os.path.getsize(f'{out}/{n}.glb')/1024)); print(n, info[n]['size'], tris, info[n]['kb'], 'KB', flush=True)
for n in [n for n in names if ALL[n][1] == 'boats']:                     # light copies for moored boats and traffic
    bpy.ops.wm.read_factory_settings(use_empty=True); V, objs, tris = make(ALL[n][0], thin=.20); export(f'{out}/lite_{n}.glb'); print('lite', n, tris, flush=True)
for mod in ('folk', 'things', 'crew', 'extra'):                                         # many small shapes in one file
    L = [n for n in names if ALL[n][1] == mod]
    if not L: continue
    L = [n for n in ALL if ALL[n][1] == mod]; bpy.ops.wm.read_factory_settings(use_empty=True); done = []; piv = {}; total = 0
    for n in L:
        before = set(bpy.data.objects); V, objs, tris = make(ALL[n][0], .8, 0 if mod in ('folk', 'crew') else None, 3 if mod == 'things' else 0, THIN.get(n, .42 if n.startswith('shore') else .72 if mod == 'folk' else 1), .12 if mod in ('folk', 'crew') else .50); total += tris
        for g, o in objs.items(): bpy.context.view_layer.update(); o.data.transform(o.matrix_world); o.matrix_world = Matrix.Identity(4); o.name = n if g == 'body' else n+'_'+g; o.data.name = o.name; done.append(o)
        piv[n] = dict(triangles=tris, **{k: [round(x, 3) for x in (-p[0], p[2], p[1])] for k, p in V.pivot.items() if isinstance(p, tuple)})
    export(f'{out}/{mod}.glb'); info[mod] = piv; print(mod, len(L), 'shapes', total, 'triangles', os.path.getsize(f'{out}/{mod}.glb')//1024, 'KB', flush=True)
json.dump(info, open(out+'/sizes.json', 'w'), indent=1)
