"""Writes the sample layouts a new user sees: src/default-layout.json and src/starting-layouts.json.
Run from the repository root:  python3 tools/make_samples.py
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

FAN5 = [[0, 15], [800, 14], [1300, 12.5], [1700, 10], [2100, 6.5], [2400, 2.5]]

def eq(i, n, x, y, w, d, h, **k):
    e = {"id": f"e{i}", "n": n, "x": x, "y": y, "w": w, "d": d, "h": h, "hood": False, "plenum": False,
         "zone": False, "face": "none", "clr": 0, "cat": "", "port": 0, "cfm": 0}
    e.update(k)
    return e

def duct(i, name, pts, dia, startZ="", serves=""):
    return {"id": f"k{i}", "name": name, "kind": "dust", "serves": serves, "dia": dia, "z": 108,
            "startZ": startZ, "endZ": "", "pts": pts, "mat": "smooth", "elbow": "r15", "entry": "w45",
            "portType": "port", "gate": True, "x90": 0, "x45": 0, "red": 0, "flexFt": 0,
            "to": "auto", "src": "auto", "together": False}

woodshop = {
    "name": "Sample woodshop",
    "room": {"W": 480, "D": 360, "H": 120, "T": 6,
             "wallNames": {"top": "NORTH", "bottom": "SOUTH", "left": "WEST", "right": "EAST"},
             "openings": [
                 {"id": "o1", "wall": "bottom", "a": 300, "b": 420, "sill": 0, "h": 96, "type": "overhead", "hinge": "a", "swing": "in", "label": "10' overhead door"},
                 {"id": "o2", "wall": "bottom", "a": 60, "b": 96, "sill": 0, "h": 80, "type": "door", "hinge": "a", "swing": "in", "label": "Entry"},
                 {"id": "o3", "wall": "w1", "a": 120, "b": 156, "sill": 0, "h": 80, "type": "door", "hinge": "b", "swing": "out", "label": "Office door"},
                 {"id": "o4", "wall": "w3", "a": 20, "b": 56, "sill": 0, "h": 80, "type": "door", "hinge": "a", "swing": "out", "label": "Bathroom door"},
             ],
             "roof": {"type": "gable", "pitch": 4, "over": 12, "ridge": "auto"}, "siding": "#b9c0c4", "roofColor": "#4a4f55"},
    "walls": [
        {"id": "w1", "a": [0, 132], "b": [168, 132], "t": 4.5, "h": "", "name": "Office wall"},
        {"id": "w2", "a": [168, 0], "b": [168, 134.25], "t": 4.5, "h": ""},
        {"id": "w3", "a": [168, 96], "b": [240, 96], "t": 4.5, "h": "", "name": "Bathroom wall"},
        {"id": "w4", "a": [240, 0], "b": [240, 98.25], "t": 4.5, "h": ""},
    ],
    "areas": [
        {"id": "r1", "name": "Office", "kind": "office", "x": 0, "y": 0, "w": 168, "d": 132},
        {"id": "r2", "name": "Bathroom", "kind": "bath", "x": 168, "y": 0, "w": 72, "d": 96},
        {"id": "r3", "name": "Finishing", "kind": "finish", "x": 336, "y": 0, "w": 144, "d": 156},
        {"id": "r4", "name": "Shipping", "kind": "ship", "x": 300, "y": 180, "w": 180, "d": 180},
        {"id": "r5", "name": "Machine room", "kind": "shop", "x": 0, "y": 140, "w": 296, "d": 220},
    ],
    "equip": [
        eq(1, "Desk", 30, 44, 60, 30, 30, cat="bench", face="bottom", clr=36),
        eq(2, "File cabinet, 4 drawer", 140, 10, 15, 28, 52, cat="storage", face="left", clr=30),
        eq(3, "Toilet", 214, 8, 20, 30, 30, cat="utility", face="bottom", clr=21),
        eq(4, "Lavatory sink, wall-hung", 171, 50, 18, 20, 34, cat="utility", face="right", clr=30),
        eq(5, "Dust collector, cyclone", 262, 6, 48, 60, 94, cat="machine", clr=30, collector=True, hp=5, ev=240, eph=1,
           curve=FAN5, fanEff=0.6, filterSP=0, port=8),
        eq(6, "Lumber rack", 6, 180, 24, 140, 84, cat="storage", face="right", clr=36),
        eq(7, "Jointer, 8\"", 40, 200, 76, 23, 32, cat="machine", face="bottom", clr=36, port=4, cfm=400, ev=240, eph=1, hp=2),
        eq(8, "Planer, 20\"", 40, 262, 32, 56, 47, cat="machine", face="right", clr=36, port=6, cfm=785, ev=240, eph=1, hp=5),
        eq(9, "Bandsaw, 17\"", 130, 170, 32, 30, 74, cat="machine", face="bottom", clr=36, port=4, cfm=350, ev=240, eph=1, hp=2),
        eq(10, "Cabinet table saw, 52\" fence", 200, 190, 85, 44, 34, cat="machine", face="bottom", clr=48, port=4, cfm=350, ev=240, eph=1, hp=3),
        eq(11, "Drum sander, 25\"", 200, 282, 48, 30, 50, cat="machine", face="bottom", clr=36, port=5, cfm=550, ev=240, eph=1, hp=5),
        eq(12, "Router table", 330, 250, 36, 24, 34, cat="machine", face="bottom", clr=36, port=4, cfm=350, ev=120, eph=1, ea=15),
        eq(13, "Workbench", 110, 326, 72, 30, 36, cat="bench", face="top", clr=30),
        eq(14, "Air compressor, vertical", 6, 326, 30, 30, 72, cat="machine", clr=0, ev=240, eph=1, hp=5, comp=True, ctype="piston"),
        eq(15, "Spray booth, open face", 414, 30, 60, 96, 84, cat="booth", face="left", clr=36, ev=240, eph=1, hp=1),
        eq(16, "Flammable cabinet", 340, 60, 18, 42, 43, cat="safety", face="right", clr=0),
        eq(17, "Drying rack", 340, 120, 48, 24, 72, cat="storage", face="right", clr=0),
        eq(18, "Packing table", 400, 186, 72, 30, 36, cat="bench", face="left", clr=30),
        eq(19, "Pallet rack bay", 432, 236, 42, 96, 96, cat="storage", face="left", clr=0),
        eq(20, "Staging area (floor zone)", 300, 262, 96, 92, 0, cat="zone", zone=True),
        eq(21, "Electrical panel", 440, 354, 20, 6, 72, cat="utility", face="top", clr=36, panel=True, svcA=200, svcV=240, svcPh="1", spaces=40),
    ],
    "lines": [],
    "ducts": [
        duct(1, "Main", [[56, 160], [286, 160], [286, 68]], 7),
        {**duct(2, "Table saw", [[242, 186], [242, 160]], 4, 34, "Table saw"), "together": True},
        duct(3, "Bandsaw", [[146, 168], [146, 160]], 4, 40, "Bandsaw"),
        duct(4, "Jointer", [[78, 198], [78, 160]], 4, 30, "Jointer"),
        {**duct(5, "Planer", [[56, 260], [56, 161]], 6, 47, "Planer"), "together": True},
        duct(6, "Drum sander", [[224, 280], [224, 160]], 5, 50, "Drum sander"),
        duct(7, "Router table", [[348, 248], [348, 120], [288, 120]], 4, 34, "Router table"),
    ],
    "utils": [
        {"id": "u1", "kind": "power2", "x": 242, "y": 250, "z": 84, "label": "30A"},
        {"id": "u2", "kind": "power2", "x": 90, "y": 262, "z": 84, "label": "30A"},
        {"id": "u3", "kind": "power", "x": 12, "y": 70, "z": 18, "label": ""},
        {"id": "u4", "kind": "air", "x": 146, "y": 340, "z": 60, "label": "", "tool": "da"},
        {"id": "u5", "kind": "air", "x": 360, "y": 230, "z": 60, "label": "", "tool": "brad"},
        {"id": "u6", "kind": "ext", "x": 104, "y": 352, "z": 48, "label": ""},
        {"id": "u7", "kind": "ext", "x": 340, "y": 150, "z": 48, "label": ""},
        {"id": "u8", "kind": "eye", "x": 474, "y": 142, "z": 40, "label": ""},
    ],
    "dims": [], "notes": [], "elbowD": 15,
}

empty = {
    "name": "Empty building",
    "room": {"W": 480, "D": 360, "H": 120, "T": 6,
             "wallNames": {"top": "NORTH", "bottom": "SOUTH", "left": "WEST", "right": "EAST"},
             "openings": [
                 {"id": "o1", "wall": "bottom", "a": 300, "b": 420, "sill": 0, "h": 96, "type": "overhead", "hinge": "a", "swing": "in", "label": "10' overhead door"},
                 {"id": "o2", "wall": "bottom", "a": 60, "b": 96, "sill": 0, "h": 80, "type": "door", "hinge": "a", "swing": "in", "label": "Entry"},
             ],
             "roof": {"type": "gable", "pitch": 4, "over": 12, "ridge": "auto"}, "siding": "#b9c0c4", "roofColor": "#4a4f55"},
    "walls": [], "areas": [], "equip": [], "lines": [], "ducts": [], "utils": [], "dims": [], "notes": [], "elbowD": 15,
}

alts = [
    {"title": "Sample woodshop, 40' × 30'",
     "notes": ["Office and bathroom, a machine room with dust collection on every machine, a finishing area with a spray booth, and shipping by the overhead door.",
               "Machine sizes, CFM and the collector's fan curve are typical values. Replace them with your own."],
     "layout": woodshop},
    {"title": "Empty building, 40' × 30'",
     "notes": ["Walls, an entry door and an overhead door, nothing else. Change the size under Building."],
     "layout": empty},
]

json.dump(woodshop, open(os.path.join(ROOT, "src", "default-layout.json"), "w"))
json.dump(alts, open(os.path.join(ROOT, "src", "starting-layouts.json"), "w"))
print("wrote samples")
