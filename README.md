# Map table

A surveyor's table for Blender, laid out with maps, pens, ink and a candle, with two Windsor chairs, in the American style of about 1800.

![The table and both chairs](images/preview.jpg)

- **107 separate pieces:** move, hide or replace any of them
- **The maps are invented,** but drawn as surveyors drew them then
- **The drawer opens,** and the chairs, table and candle can be resized
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds, built when you need them
- **CC0:** free for anything, with no credit needed

## Quick start

The parts and materials come from other repositories, so those folders have to sit beside this one. This gets everything, at the right versions:

```
git clone https://github.com/StoryUniverseStudio/asset-format
git clone https://github.com/StoryUniverseStudio/map-table
python3 asset-format/asset_tool.py fetch map-table
```

Then link or append the **Map table** collection from `Map table.blend`. It has no scripts inside.

Move or turn it with the empty called **Map table**. Made and tested in Blender 5.3. Older versions haven't been tested.

## Changing it

Open `Map table.blend`, select one of the empties below, and find these under **Custom Properties** in the Object tab. Everything follows as you change them.

| Control | What it does |
|---|---|
| Length, Width, Height, Drawer open | On **Map table, table**. Things on the table don't move with it |
| Seat height, Back height, Seat width | On **Map table, chair** and **Map table, front chair** |
| Stick height, Candle length, Burnt | On **Map table, candlestick** |
| Height, Ink | On **Map table, inkwell** |

**To move something,** move its empty, such as **Map table, front chair**, or the object itself.

The designs are original, and the sizes are estimates.

![From the front](images/front.jpg)

![From the far chair](images/map.jpg)

![Ink, quills and rolled maps](images/ink.jpg)

![The candlestick](images/candle.jpg)

## What it's made from

| Part | Repository |
|---|---|
| Table | [Work table](https://github.com/StoryUniverseStudio/work-table) |
| Chairs | [Windsor chair](https://github.com/StoryUniverseStudio/windsor-chair) |
| Maps | [Survey map](https://github.com/StoryUniverseStudio/survey-map) |
| Letter | [Paper sheet](https://github.com/StoryUniverseStudio/paper-sheet), [Rag paper](https://github.com/StoryUniverseStudio/paper-rag) |
| Pens and ink | [Quill](https://github.com/StoryUniverseStudio/quill), [Inkwell](https://github.com/StoryUniverseStudio/inkwell) |
| Light | [Candlestick](https://github.com/StoryUniverseStudio/candlestick) |

## Rebuilding it

You only need this if you change the design. It's described in one file, `Map table.json`, which lists the settings, the parts and where each piece goes. There are no scripts here. The shared compiler in [asset-format](https://github.com/StoryUniverseStudio/asset-format) builds the Blender files from it:

```
python3 asset-format/asset_tool.py fetch map-table --build
blender -b --factory-startup --python-exit-code 1 -P asset-format/compile.py -- "map-table/Map table.json" --make adjustable
```

## Ready-made versions

These are plain meshes that can't be adjusted, for finished scenes. They aren't stored here. Build one with `--make`, such as `--make "Map table:Standard"`, or leave out `--make` to build everything.

| Level | For | Faces |
|---|---|---|
| Hero | Close-ups | 8,853,662 |
| Standard | Normal shots | 298,324 |
| Background | Filling a scene | 14,493 |

How recipes work is explained in [RECIPES.md](https://github.com/StoryUniverseStudio/asset-format/blob/v1.5.1/RECIPES.md).

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and other details are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Textures

None are included. The linked materials come from other repositories, and use the textures below.

They were made by [ambientCG](https://ambientcg.com/) and released under CC0. No credit is required, but they deserve it.

| Used for | Texture | Original | Also listed at | Download used |
|---|---|---|---|---|
| Pine boards | Wood 098 | [ambientCG](https://ambientcg.com/a/Wood098) | [CC0 Textures](https://cc0-textures.com/t/cc0t-wood-098) | [8K JPG](https://ambientcg.com/get?file=Wood098_8K-JPG.zip) |
| Oak | Wood 049 | [ambientCG](https://ambientcg.com/a/Wood049) | [CC0 Textures](https://cc0-textures.com/t/cc0t-wood-049) | [8K JPG](https://ambientcg.com/get?file=Wood049_8K-JPG.zip) |
| Board ends | Tree End 003 | [ambientCG](https://ambientcg.com/a/TreeEnd003) | [CC0 Textures](https://cc0-textures.com/t/cc0t-tree-end-003) | [4K JPG](https://ambientcg.com/get?file=TreeEnd003_4K-JPG.zip) |
| Brass | Metal 048 C | [ambientCG](https://ambientcg.com/a/Metal048C) | Not found there | [8K JPG](https://ambientcg.com/get?file=Metal048C_8K-JPG.zip) |
| Iron | Metal 021 | [ambientCG](https://ambientcg.com/a/Metal021) | [CC0 Textures](https://cc0-textures.com/t/cc0t-metal-021) | [8K JPG](https://ambientcg.com/get?file=Metal021_8K-JPG.zip) |

See [ambientCG's licence page](https://docs.ambientcg.com/license/) for their terms.

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the recipe, the parts and the program that builds it, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.
- **What isn't from this process:** the texture images, which are ambientCG's work, as credited above.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **2.1.6:** now lists Windsor chair 2.2.1 and Work table 2.2.1. It looks and works the same as before
- **2.1.5:** the adjustable file is built again with `asset-format` 1.14.1. When it is used inside another scene, the chairs and the table keep their places for sitting and writing. It looks the same as before
- **2.1.4:** uses the newest Windsor chair and Work table. It looks and works the same as before
- **2.1.3:** uses the newest Windsor chair. It looks and works the same as before
- **2.1.2:** its file list follows a change to the history of Survey map. It looks and works the same as before
- **2.1.1:** its file list names the newest version of every part, and its recipe passes the new check on moving parts. It looks and works the same as before
- **2.1.0:** the recipe says where each part comes from. Ready-made versions built from it record how far each moving part can go. It looks and works the same as before
- **2.0.0:** now built from a recipe, `Map table.json`, instead of its own scripts. The ready-made files are no longer stored here, because the recipe can build them. The old files and scripts are in version 1.0.0. It has the new chairs, with cleaner feet, and the new inkwell, whose ink has its material back
- **1.0.0:** first version
