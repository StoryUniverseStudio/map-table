"""Rebuilds every .blend file in this repository.

Run from the repository folder:
    blender -b --factory-startup --python-exit-code 1 -P source/build.py

It needs these repositories, and the ones they use, in folders beside this one: candlestick, inkwell, paper-rag, paper-sheet, quill, survey-map, windsor-chair and work-table.
Move things in map_table.py. Don't edit the .blend files by hand.
"""
import bpy, math, os, sys
from mathutils import Matrix
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.environ.get('OUT', os.path.dirname(HERE)); sys.path.insert(0, HERE)
import map_table as model
NAME = model.NAME; BESIDE = os.path.dirname(os.path.dirname(HERE))


def load(path, kind, names, link):
    path = os.path.join(BESIDE, path + '.blend')
    if not os.path.exists(path): sys.exit(f'Missing {os.path.basename(path)}. Get it with asset_tool.py fetch, from the asset-format repository.')
    with bpy.data.libraries.load(path, link=link) as (src, dst):
        lost = set(names) - set(getattr(src, kind))
        if lost: sys.exit(f'{os.path.basename(path)} has no {sorted(lost)}')
        setattr(dst, kind, list(names))
    return dict(zip(names, getattr(dst, kind)))


def place(o, mid, at, turn): o.parent = mid; o.matrix_local = Matrix.Translation(at) @ Matrix.Rotation(math.radians(turn), 4, 'Z')


def shapes(obs, path):   # the shapes stay in their own files
    want = sorted({o.data.name for o in obs if o.type == 'MESH'}); far = load(path, 'meshes', want, True); old = {o.data for o in obs if o.type == 'MESH'}
    for o in obs:
        if o.type == 'MESH': o.data = far[o.data.name]
    [bpy.data.meshes.remove(d) for d in old if not d.users]


def sockets(g): return [(i.name, i.identifier) for i in g.interface.items_tree if i.item_type == 'SOCKET']


def assemble(level):   # with no level, the table, chair, candlestick and inkwell keep their controls
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.unit_settings.system = 'METRIC'; col = bpy.data.collections.new(NAME); s.collection.children.link(col); mid = bpy.data.objects.new(NAME, None); mid.empty_display_size = .2; col.objects.link(mid)
    for name, (path, title, at, turn, k) in model.WHOLE.items():
        file = path + (f' - {level}' if level else ''); got = load(file, 'collections', [title], False)[title]; got.asset_clear() if got.asset_data else None; got.name = f'{NAME}, {name}'; col.children.link(got); obs = list(got.objects); top = next(o for o in obs if not o.parent)
        if level: shapes(obs, file)
        for n, v in k.items():
            if not level: top[n] = v
        place(top, mid, at, turn)
        for o in obs: o.name = f'{NAME}, {name}' + o.name.split('.')[0][len(title):]; o.asset_clear() if o.asset_data else None
        [o.hide_set(True) for o in obs if o.type == 'CURVE']
    for name, (path, title, at, turn, swap) in model.SINGLE.items():
        file = f'{path} - {level or "Standard"}'; o = load(file, 'objects', [title], False)[title]; o.asset_clear() if o.asset_data else None; col.objects.link(o); shapes([o], file); o.name = f'{NAME}, {name}'; place(o, mid, at, turn)
        for i, m in enumerate(list(o.data.materials)):
            if m.name.split('.')[0] in swap: file, new = swap[m.name.split('.')[0]]; o.material_slots[i].link = 'OBJECT'; o.material_slots[i].material = load(file, 'materials', [new], True)[new]
    for x in list(bpy.data.node_groups):   # two chairs, one set of tools
        base, dot, n = x.name.rpartition('.')
        if dot and n.isdigit() and not x.library and base in bpy.data.node_groups and sockets(x) == sockets(bpy.data.node_groups[base]): x.user_remap(bpy.data.node_groups[base]); bpy.data.node_groups.remove(x)
    col.asset_mark(); bpy.context.view_layer.update(); return col


def save(name): bpy.data.orphans_purge(do_recursive=True); bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, name + '.blend'), compress=True, relative_remap=True)


for level in ('', 'Hero', 'Standard', 'Background'):
    if (level or 'Master') not in os.environ.get('LEVELS', 'Master Hero Standard Background'): continue
    col = assemble(level); broken = [o.name for o in bpy.data.objects if o.animation_data for f in o.animation_data.drivers if not f.driver.is_valid]
    if broken: sys.exit(f'Broken controls: {broken}')
    mesh = [o for o in col.all_objects if o.type == 'MESH']; print('BUILT', level or 'adjustable', NAME, '|', len(mesh), 'pieces,', sum(len(o.data.polygons) for o in mesh), 'faces'); save(NAME + (f' - {level}' if level else ''))
