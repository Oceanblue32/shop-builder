# Shop builder

A layout editor for shops that runs in any browser with no internet connection. It covers the building, inside walls and doors, named rooms, equipment and fixtures, overhead conveyors, ducts and dust collection, and utilities. Each layout is checked for 28" aisles, conveyor clearances, duct clearances and the CFM each machine gets.

## Using it

Open `dist/shop-builder.html` in Chrome or Edge. Double-clicking it works.

- **Save** (Ctrl+S) writes the layout to a `.json` file. The first save asks where to put it, and later saves go to the same file. In Firefox and Safari, every save downloads a new copy instead.
- **Save as…** writes a copy under a new name.
- **Open file** loads a layout file.
- **New layout** starts an empty building.
- **Download PDF** makes a printable two- or three-page drawing. **Download DXF** makes a CAD drawing with a layer for each kind of thing.

The browser also keeps a draft as you work. If the page closes before you save, it offers to restore the draft the next time it opens.

It opens with a sample woodshop so there is something to explore. Press **New layout** to start your own, or **Help** to see the getting-started steps again. "Layouts to start from", at the bottom of the page, holds the sample and an empty building.

`layouts/` holds saved layouts, including the bat finishing room and its earlier options.

## Changing it

The page's code is `src/template.html`. To rebuild the file after a change:

```
npm install        # once, fetches three.js r128 and jsPDF 2.5.1
python3 build.py   # writes dist/shop-builder.html
```

`src/default-layout.json` is the layout the page opens with, and `src/starting-layouts.json` holds the layouts listed under "Layouts to start from". Both are written by `python3 tools/make_samples.py`.

## Licenses

The editor's own code belongs to its owner. The built file includes three.js and jsPDF, both under the MIT License. Their license texts are in `dist/LICENSES.txt` and must stay with the file.
