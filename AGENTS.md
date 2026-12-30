# Map table: notes for AI agents

A surveyor's table for Blender, laid out with maps, pens, ink and a candle, with two Windsor chairs, in the American style of about 1800. It's put together from other repositories. `README.md` explains it to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. If `asset-format` is beside this folder, it's `../asset-format/AGENT_GUIDE.md`. This file covers only what is special about this one.

## Files

| File | What it is |
|---|---|
| `Map table.json` | The recipe: every setting, part and position. **This is the master** |
| `Map table.blend` | The adjustable assembly, built from the recipe. Don't edit it by hand |
| `asset.json` | The version, its settings, and which other repositories it needs |

## What to rely on

- **Collection:** `Map table`. Its empty has the same name, and every piece is its child.
- **Origin:** on the floor, under the middle of the table. X is its length and Z is up.
- **The drawer is on the -Y side,** with the front chair. The other chair is at +Y, and the open map faces it.
- **Collections:** `Map table, table`, `Map table, chair`, `Map table, front chair`, `Map table, candlestick` and `Map table, inkwell` are inside `Map table`.
- **Objects:** `Map table, <piece>`. For example, `Map table, open map`, `Map table, quill` and `Map table, chair, spindle 5`.
- **Identical pieces share a mesh** in ready-made versions. Make one single-user before editing it.
- **UVs:** `UVMap`, where 1 unit is 1 metre.

## Known traps

- **Things on the table are placed at a height of 73.5 cm.** If you change the table's height, move them too.
- **Maps, paper and quills** are fixed shapes. Change them in their own repositories.
- **Ready-made versions aren't stored here.** Build them with `--make`, and don't commit them.

## Change it

Edit `Map table.json`, then follow the shared guide. Look for gaps and collisions, with the drawer shut and open.
