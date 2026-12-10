# Shop builder

A layout editor for shops that runs in any browser with no internet connection. It covers the building, inside walls and doors, named rooms, equipment and fixtures, overhead conveyors, ducts and dust collection, and utilities. Each layout is checked for 28" aisles, conveyor clearances, duct clearances and the CFM each machine gets.

## Using it

Open `dist/shop-builder.html` in Chrome or Edge. Double-clicking it works.

- **Save** (Ctrl+S) writes the layout to a `.json` file. The first save asks where to put it, and later saves go to the same file. In Firefox and Safari, every save downloads a new copy instead.
- **Save as…** writes a copy under a new name.
- **Open file** loads a layout file.
- **New layout** starts an empty building.
- **Download PDF** makes a printable two- or three-page drawing. **Download DXF** makes a CAD drawing with a layer for each kind of thing.

- **Select area** (B), or Shift+drag on empty floor, selects everything inside a box. Shift+click adds or drops one item. Drag any selected item to move the group; R rotates it, Ctrl+C and Ctrl+V copy and paste, Ctrl+A selects everything, Delete removes it. The panel can line up and evenly space equipment.
- **My equipment** keeps your own machines with real sizes, dust ports, CFM and prices. Select a piece of equipment and press **Save to my equipment**; it then sits at the top of Add equipment. Each saved layout carries a copy of the items it uses, and **Export my equipment** writes the whole list to a file to share or move to another computer.
- **Materials budget** counts materials from everything marked New: studs, plates, headers and drywall from inside walls; doors and locksets; boxes, receptacles, breakers and wire from outlets; fixtures and wire from lights; pipe, elbows, wyes, blast gates and hangers from duct runs; chain, sprockets and bearings from conveyors; and the price you set on each piece of equipment. Give each item a status of New, Existing, Relocate or Remove, or use **Mark everything as existing** once you have drawn what is already there. Blank prices are filled from a reference list checked online in December 2026, mostly Home Depot list prices, each with a link to its source; a price you type replaces the reference. Unit prices you type are kept in your browser and in the layout file. **Export shopping list** writes a CSV, and the PDF gets a budget page. Labor, permits and the building shell are not included, and quantities are rules of thumb to check before ordering.
- **Electrical load** sizes each machine's circuit from its voltage and its hp, nameplate amps or heater kW (motor amps from the NEC motor tables), adds the outlets and lights, and checks the total against the service you set on the Electrical panel. It reports both an everything-at-once load and a running load for the number of people using machines, and flags three-phase machines on single-phase service, missing 240V drops, and a full panel. It is a planning estimate to bring to an electrician.
- **Compressed air** totals the air used at each drop (pick the tool used there) and by machines, adds 10% for leaks, and says how much the compressor should deliver at 90 psi: enough for the biggest tools running together, and for the average use with a piston compressor running no more than 75% of the time. It sizes the main line from the plan so it loses no more than 1 psi, and the budget counts the main and the drop pipe.
- **L-shaped buildings**: on the building panel, cut any corner out of the rectangle (two or more for a T or U). The cut edges become exterior walls you can put doors in, the floor and roof follow the shape in 3D, and anything placed in a cut-out is flagged.
- **Mezzanines**: mark a room as Mezzanine and set its deck height and which side the stair comes down. The plan shows posts and the stair, the 3D view shows the deck, posts, guard rail and stair, the aisle check walks around posts and stair, and the checks flag low headroom under or over the deck, machines too tall to fit under it, and ducts or conveyors running through it. Post spacing is a placeholder; the real layout comes from the supplier or an engineer.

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
