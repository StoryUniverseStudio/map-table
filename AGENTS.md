# Map table: notes for AI agents

A surveyor's table for Blender, laid out with maps, pens, ink and a candle, with two Windsor chairs, in the American style of about 1800. It's put together from other repositories. `README.md` explains it to people. This file covers what you need to use or change it.

## Files

| File | What it is |
|---|---|
| `Map table - *.blend` | Plain meshes, at each detail level. Shapes and materials are linked |
| `Map table.blend` | The adjustable one, with every modifier and driver kept |
| `source/map_table.py` | Where every piece goes **This is the master** |
| `source/build.py` | Rebuilds every `.blend` here |
| `asset.json` | The version, and which other repositories this needs, at the exact versions used. [Format](https://github.com/StoryUniverseStudio/asset-format) |

## Use it from Python

```python
import bpy

with bpy.data.libraries.load("Map table.blend", link=False) as (src, dst):
    dst.collections = ["Map table"]
bpy.context.scene.collection.children.link(dst.collections[0])
control = bpy.data.objects["Map table, table"]
for name, value in {"Drawer open": 0.25}.items():
    control[name] = value
control.update_tag()
bpy.context.view_layer.update()
```

- **For a fixed size,** load the same collection from the Standard file instead. It has no controls.
- **Keep the folders** listed under `open` in `asset.json` beside this one, or parts of it will be missing.
- Units are metres, and angles are radians.

## What to rely on

- **Collection:** `Map table`. Its empty has the same name, and every piece is its child.
- **Origin:** on the floor, under the middle of the table. X is its length and Z is up.
- **The drawer is on the -Y side,** with the front chair. The other chair is at +Y, and the open map faces it.
- **Collections:** `Map table, table`, `Map table, chair`, `Map table, front chair`, `Map table, candlestick` and `Map table, inkwell` are inside `Map table`.
- **Objects:** `Map table, <piece>`. For example, `Map table, open map`, `Map table, quill` and `Map table, chair, spindle 5`.
- **Identical pieces share a mesh** in the ready-made files. Make one single-user before editing it.
- **UVs:** `UVMap`, where 1 unit is 1 metre.
- **Drivers are simple expressions,** so they work without allowing scripts to run.

## Known traps

- **Things on the table are placed at a height of 73.5 cm.** If you change the table's height, move them, or change `TOP` in the source and rebuild.
- **The ready-made files link to the shapes in the other repositories** at the same level. After changing one of those, rebuild this too.
- **Maps, paper and quills** are fixed shapes in every file here. Change them in their own repositories.

## Change it

1. Edit `source/map_table.py`. It lists each thing, where it goes and which way it faces.
2. Get every repository it needs with `asset_tool.py fetch map-table --build`.
3. Run `blender -b --factory-startup --python-exit-code 1 -P source/build.py`. It stops if anything is missing or a driver is broken. Set `LEVELS="Master Standard"` to build only some files.
4. Look for gaps and collisions, and look at renders.
5. Keep collection, object and control names, and origins, the same, because other scenes depend on them. If one has to change, make it a new major version.

## Rules for changes

- Keep everything CC0. Only add textures or models that are CC0 themselves, and link each one in the readme.
- Say in the readme that AI was used, and name the model.
- Don't put personal details, private project names or folder paths in any file. Blender writes your folder path into every `.blend` it saves, so search the uncompressed file for it before committing.
- Keep each file under 100 MB, which is GitHub's limit.
- Add a line to **Versions** in the readme, change `version` in `asset.json`, and tag the release to match.
- Keep the rest of `asset.json` true. After a rebuild, set each dependency to the version you built with. If you add or remove a texture, change `sources`.
