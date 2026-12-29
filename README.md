# Map table

A surveyor's table for Blender, laid out with maps, pens, ink and a candle, with two Windsor chairs, in the American style of about 1800.

![The table and both chairs](images/preview.jpg)

- **107 separate pieces:** move, hide or replace any of them
- **The maps are invented,** but drawn as surveyors drew them then
- **The drawer opens,** and the chairs, table and candle can be resized
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds
- **CC0:** free for anything, with no credit needed

## Quick start

Some parts come from other repositories, so those folders have to sit beside this one. This gets everything, at the right versions:

```
git clone https://github.com/StoryUniverseStudio/asset-format
git clone https://github.com/StoryUniverseStudio/map-table
python3 asset-format/asset_tool.py fetch map-table
```

Then append the collection **Map table** from the file you need:

| File | For | Faces |
|---|---|---|
| `Map table - Hero.blend` | Close-ups | 8,853,662 |
| `Map table - Standard.blend` | Normal shots | 298,324 |
| `Map table - Background.blend` | Filling a scene | 14,493 |
| `Map table.blend` | Changing its size and shape | |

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

`python3 asset-format/asset_tool.py fetch map-table --build` gets everything needed, using [Asset format](https://github.com/StoryUniverseStudio/asset-format). Then, from this folder, run:

```
blender -b --factory-startup --python-exit-code 1 -P source/build.py
```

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

- **What the AI did:** wrote the Blender Python scripts that generate the models and materials, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.
- **What isn't from this process:** the texture images, which are ambientCG's work, as credited above.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **1.0.0:** first version
