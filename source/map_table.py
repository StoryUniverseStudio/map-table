"""Where everything on and around the map table goes. Imported by build.py. Sizes are in metres."""
NAME = 'Map table'
TOP = .735   # the height of the table, as in work-table

# Whole assemblies from other repositories: file, collection, where, turn in degrees, and settings
WHOLE = {
    'table': ('work-table/Work table', 'Work table', (0, 0, 0), 0, {'Drawer open': 0.}),
    'chair': ('windsor-chair/Windsor chair', 'Windsor chair', (.10, .66, 0), -8, {}),
    'front chair': ('windsor-chair/Windsor chair', 'Windsor chair', (.47, -.76, 0), 208, {}),   # pushed out, and clear of the drawer
    'candlestick': ('candlestick/Candlestick', 'Candlestick', (-.47, .235, TOP), 25, {}),
    'inkwell': ('inkwell/Inkwell', 'Inkwell', (.375, .125, TOP), 40, {}),
}
# Single objects: file, object, where, turn in degrees, and swapped materials
SINGLE = {
    'open map': ('survey-map/Survey map', 'Survey map 1, flat', (-.055, -.02, TOP + .0004), 176, {}),
    'rolled map 1': ('survey-map/Survey map', 'Survey map 2, rolled', (-.09, .300, TOP + .0004), 87, {}),
    'rolled map 2': ('survey-map/Survey map', 'Survey map 3, rolled', (.515, -.055, TOP + .0004), -6, {}),
    'folded letter': ('paper-sheet/Paper sheet', 'Letter, folded', (.345, -.225, TOP + .0004), 14, {'Paper': ('paper-rag/Rag paper', 'Rag paper')}),
    'quill': ('quill/Quill', 'Trimmed quill 235', (.285, .035, TOP + .0030), 118, {}),
    'spare quill': ('quill/Quill', 'Stripped quill 215', (.470, .240, TOP + .0029), 152, {}),
}
