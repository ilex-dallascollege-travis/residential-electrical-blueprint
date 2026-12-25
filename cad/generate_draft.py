#!/usr/bin/env python3
"""Generate the first-draft residential electrical plan.

Outputs (from the repo root):
  cad/residential-electrical-draft.dxf    native DXF (AutoCAD 2018)
  drawings/residential-electrical-draft.pdf
  renders/residential-electrical-draft.png

Units: 1 drawing unit = 1 foot. All coordinates are in feet.
Run:  .venv/bin/python cad/generate_draft.py
"""

from __future__ import annotations

import os
from pathlib import Path

import ezdxf
from ezdxf.enums import TextEntityAlignment as Align

# Make the fonts bundled with matplotlib available to the DXF renderer.
import matplotlib

_MPL_FONTS = os.path.join(matplotlib.get_data_path(), "fonts", "ttf")
if os.path.isdir(_MPL_FONTS) and _MPL_FONTS not in ezdxf.options.support_dirs:
    ezdxf.options.support_dirs = list(ezdxf.options.support_dirs) + [_MPL_FONTS]

ROOT = Path(__file__).resolve().parents[1]
DXF_PATH = ROOT / "cad" / "residential-electrical-draft.dxf"
PDF_PATH = ROOT / "drawings" / "residential-electrical-draft.pdf"
PNG_PATH = ROOT / "renders" / "residential-electrical-draft.png"

# ---------------------------------------------------------------------------
# Document setup
# ---------------------------------------------------------------------------

doc = ezdxf.new("R2018", setup=True)
doc.header["$INSUNITS"] = 2  # feet
doc.header["$MEASUREMENT"] = 0  # imperial
doc.header["$LUNITS"] = 2
doc.header["$LIMMIN"] = (-6.0, -12.0)
doc.header["$LIMMAX"] = (60.0, 42.0)

if "DRAFT" not in doc.styles:
    doc.styles.add("DRAFT", font="DejaVuSansMono.ttf")
if "DASHED" not in doc.linetypes:
    doc.linetypes.add("DASHED", pattern=[0.9, 0.45, -0.45], description="Dashed __ __ __")

LAYERS = {
    # layer name: (AutoCAD color index, linetype)
    "A-WALL-EXT": (7, "Continuous"),
    "A-WALL-INT": (8, "Continuous"),
    "A-DOOR": (7, "Continuous"),
    "A-WINDOW": (4, "Continuous"),
    "A-ROOM": (9, "Continuous"),
    "A-ANNO": (7, "Continuous"),
    "E-LIGHT": (2, "Continuous"),
    "E-SWITCH": (4, "Continuous"),
    "E-SWITCH-LEG": (4, "DASHED"),
    "E-RECEPT": (3, "Continuous"),
    "E-PANEL": (1, "Continuous"),
    "E-SMOKE": (6, "Continuous"),
    "E-DEVICE-TAG": (6, "Continuous"),
    "E-CIRCUIT-TAG": (6, "Continuous"),
}
for name, (color, linetype) in LAYERS.items():
    if name not in doc.layers:
        doc.layers.add(name, color=color, linetype=linetype)

msp = doc.modelspace()

# ---------------------------------------------------------------------------
# Small drawing helpers
# ---------------------------------------------------------------------------


def line(x1, y1, x2, y2, layer):
    msp.add_line((x1, y1), (x2, y2), dxfattribs={"layer": layer})


def rect(x0, y0, x1, y1, layer):
    msp.add_lwpolyline(
        [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], close=True, dxfattribs={"layer": layer}
    )


def text(s, x, y, h, layer="A-ANNO", align=Align.MIDDLE_CENTER, rotation=0.0):
    t = msp.add_text(s, height=h, dxfattribs={"layer": layer, "style": "DRAFT"})
    t.set_placement((x, y), align=align)
    if rotation:
        t.dxf.rotation = rotation
    return t


def segments(lo, hi, openings):
    """Split [lo, hi] around solid-opening intervals [(a, b), ...]."""
    out = []
    cur = lo
    for a, b in sorted(openings):
        a = max(a, lo)
        b = min(b, hi)
        if a > cur:
            out.append((cur, a))
        cur = max(cur, b)
    if cur < hi:
        out.append((cur, hi))
    return out


def wall_h(x0, x1, y0, y1, layer, openings=()):
    for a, b in segments(x0, x1, openings):
        rect(a, y0, b, y1, layer)


def wall_v(x0, x1, y0, y1, layer, openings=()):
    for a, b in segments(y0, y1, openings):
        rect(x0, a, x1, b, layer)


def window_h(x0, x1, y0, y1, a, b):
    t = y1 - y0
    line(a, y0 + t / 3, b, y0 + t / 3, "A-WINDOW")
    line(a, y0 + 2 * t / 3, b, y0 + 2 * t / 3, "A-WINDOW")
    line(a, y0, a, y1, "A-WINDOW")
    line(b, y0, b, y1, "A-WINDOW")


def window_v(x0, x1, y0, y1, a, b):
    t = x1 - x0
    line(x0 + t / 3, a, x0 + t / 3, b, "A-WINDOW")
    line(x0 + 2 * t / 3, a, x0 + 2 * t / 3, b, "A-WINDOW")
    line(x0, a, x1, a, "A-WINDOW")
    line(x0, b, x1, b, "A-WINDOW")


def door_h(a, b, ytop, hinge):
    """Single swing door in a horizontal wall, swinging up (+y) into the room."""
    w = b - a
    if hinge == "L":
        hx, start, end = a, 0, 90
    else:
        hx, start, end = b, 90, 180
    line(hx, ytop, hx, ytop + w, "A-DOOR")
    msp.add_arc((hx, ytop), w, start, end, dxfattribs={"layer": "A-DOOR"})


# ---------------------------------------------------------------------------
# Architectural shell (40'-0" x 28'-0" single story)
# ---------------------------------------------------------------------------

W, D = 40.0, 28.0

# --- Exterior walls (6" thick) with door and window openings ---------------
south_opening = (8.0, 11.0)  # front door
south_windows = [(14.0, 17.0), (25.0, 28.0), (33.0, 36.0)]
north_windows = [(5.0, 8.0), (17.0, 19.0), (27.0, 30.0)]
west_windows = [(4.0, 7.0), (20.0, 23.0)]
east_windows = [(4.0, 7.0), (20.0, 23.0)]

wall_h(0, W, 0.0, 0.5, "A-WALL-EXT", [south_opening] + south_windows)
wall_h(0, W, D - 0.5, D, "A-WALL-EXT", north_windows)
wall_v(0.0, 0.5, 0.5, D - 0.5, "A-WALL-EXT", west_windows)
wall_v(W - 0.5, W, 0.5, D - 0.5, "A-WALL-EXT", east_windows)

for a, b in south_windows:
    window_h(0, W, 0.0, 0.5, a, b)
for a, b in north_windows:
    window_h(0, W, D - 0.5, D, a, b)
for a, b in west_windows:
    window_v(0.0, 0.5, 0.5, D - 0.5, a, b)
for a, b in east_windows:
    window_v(W - 0.5, W, 0.5, D - 0.5, a, b)

# --- Interior walls (4" thick) --------------------------------------------
# Living / kitchen divider at x = 20 with a 6'-0" cased opening (y 4..10).
wall_v(20.0, 20.35, 0.5, 15.0, "A-WALL-INT", [(4.0, 10.0)])

# South rooms / hall divider at y = 15 with two cased openings.
wall_h(0.5, W - 0.5, 15.0, 15.35, "A-WALL-INT", [(4.0, 7.0), (27.0, 30.0)])

# Hall / north rooms divider at y = 18 with four door openings.
hall_doors = [(9.0, 11.67), (15.5, 17.17), (23.5, 26.17), (36.5, 39.0)]
wall_h(0.5, W - 0.5, 18.0, 18.35, "A-WALL-INT", hall_doors)

# North room dividers.
wall_v(13.5, 13.85, 18.35, D - 0.5, "A-WALL-INT")  # BR1 / bath
wall_v(21.5, 21.85, 18.35, D - 0.5, "A-WALL-INT")  # bath / BR2
wall_v(35.5, 35.85, 18.35, D - 0.5, "A-WALL-INT")  # BR2 / closet

# --- Doors ------------------------------------------------------------------
door_h(8.0, 11.0, 0.5, "R")  # front door
door_h(9.0, 11.67, 18.35, "R")  # bedroom 1
door_h(15.5, 17.17, 18.35, "L")  # bath
door_h(23.5, 26.17, 18.35, "R")  # bedroom 2
door_h(36.5, 39.0, 18.35, "L")  # closet

# ---------------------------------------------------------------------------
# Room labels
# ---------------------------------------------------------------------------


def room_label(name, area, x, y, size=0.85):
    text(name, x, y, size, "A-ROOM")
    text(f"{area} SF NET", x, y - size - 0.3, 0.45, "A-ROOM")


room_label("LIVING ROOM", 283, 10.25, 12.6)
room_label("KITCHEN / DINING", 278, 29.9, 12.6)
room_label("BEDROOM 1", 119, 5.3, 20.5, 0.8)
room_label("BATH", 70, 19.45, 20.95, 0.6)
room_label("BEDROOM 2", 125, 29.5, 20.6, 0.8)
text("CLOSET", 37.7, 25.5, 0.5, "A-ROOM")
text("33 SF NET", 37.7, 24.7, 0.4, "A-ROOM")
text("HALL  103 SF NET", 12.5, 16.25, 0.5, "A-ROOM")

# ---------------------------------------------------------------------------
# Electrical symbols
# ---------------------------------------------------------------------------


def light(x, y, tag, circuit):
    msp.add_circle((x, y), 0.5, dxfattribs={"layer": "E-LIGHT"})
    r = 0.35
    line(x - r, y - r, x + r, y + r, "E-LIGHT")
    line(x - r, y + r, x + r, y - r, "E-LIGHT")
    text(f"{tag} / {circuit}", x, y - 0.98, 0.4, "E-CIRCUIT-TAG")


def switch(x, y, tag, tx, ty, align=Align.MIDDLE_CENTER):
    msp.add_circle((x, y), 0.22, dxfattribs={"layer": "E-SWITCH"})
    text(tag, tx, ty, 0.42, "E-DEVICE-TAG", align=align)


def receptacle(x, y, label, tx, ty, vertical_wall=False, align=Align.MIDDLE_CENTER):
    msp.add_circle((x, y), 0.35, dxfattribs={"layer": "E-RECEPT"})
    if vertical_wall:
        for o in (-0.12, 0.12):
            line(x - 0.24, y + o, x + 0.24, y + o, "E-RECEPT")
    else:
        for o in (-0.12, 0.12):
            line(x + o, y - 0.24, x + o, y + 0.24, "E-RECEPT")
    text(label, tx, ty, 0.4, "E-CIRCUIT-TAG", align=align)


def smoke(x, y):
    msp.add_circle((x, y), 0.45, dxfattribs={"layer": "E-SMOKE"})
    text("SD", x, y, 0.34, "E-SMOKE")


def leg(*points):
    msp.add_lwpolyline(points, dxfattribs={"layer": "E-SWITCH-LEG"})


# --- Panel P1 (hall, north face of wall at y = 15.35) ----------------------
rect(31.4, 15.35, 32.6, 16.55, "E-PANEL")
rect(31.52, 15.47, 32.48, 16.43, "E-PANEL")
line(31.52, 15.47, 32.48, 16.43, "E-PANEL")
text("P1  100A", 33.0, 16.3, 0.42, "E-DEVICE-TAG", align=Align.MIDDLE_LEFT)
text("24-SPACE", 33.0, 15.8, 0.42, "E-DEVICE-TAG", align=Align.MIDDLE_LEFT)

# --- Ceiling lights ---------------------------------------------------------
light(6.5, 8.0, "L1", "C7")  # living
light(14.0, 8.0, "L2", "C7")
light(26.0, 8.0, "L3", "C8")  # kitchen / dining
light(34.0, 8.0, "L4", "C8")
light(7.0, 16.7, "L5", "C7")  # hall
light(26.0, 16.7, "L6", "C7")
light(6.5, 23.4, "L7", "C9")  # bedroom 1
light(17.65, 23.3, "L8", "C9")  # bath
light(28.5, 23.4, "L9", "C9")  # bedroom 2
light(37.7, 23.4, "L10", "C9")  # closet

# --- Switches ---------------------------------------------------------------
switch(11.8, 0.9, "S1", 12.25, 1.3, Align.MIDDLE_LEFT)  # living
switch(20.75, 11.3, "S2", 21.15, 11.7, Align.MIDDLE_LEFT)  # kitchen
switch(4.4, 15.85, "S3", 3.95, 16.25, Align.MIDDLE_RIGHT)  # hall
switch(12.3, 18.7, "S4", 12.75, 19.1, Align.MIDDLE_LEFT)  # bedroom 1
switch(17.4, 18.6, "S5", 17.85, 19.0, Align.MIDDLE_LEFT)  # bath
switch(22.3, 18.6, "S6", 21.85, 19.0, Align.MIDDLE_RIGHT)  # bedroom 2
switch(36.15, 22.0, "S7", 36.15, 21.35)  # closet

# --- Switch legs (dashed) ---------------------------------------------------
leg((11.8, 0.9), (6.5, 8.0))
leg((11.8, 0.9), (14.0, 8.0))
leg((20.75, 11.3), (26.0, 8.0))
leg((20.75, 11.3), (34.0, 8.0))
leg((4.4, 15.85), (7.0, 16.7))
leg((4.4, 15.85), (4.4, 17.35), (26.0, 17.35), (26.0, 16.7))
leg((12.3, 18.7), (6.5, 23.4))
leg((17.4, 18.6), (17.65, 23.3))
leg((22.3, 18.6), (28.5, 23.4))
leg((36.15, 22.0), (37.7, 23.4))

# --- Receptacles ------------------------------------------------------------
# C1 - living room
receptacle(3.0, 1.2, "C1", 3.65, 1.65)
receptacle(18.5, 1.2, "C1", 17.8, 1.65)
receptacle(1.2, 11.0, "C1", 1.85, 11.45, vertical_wall=True)
receptacle(15.0, 14.3, "C1", 15.65, 13.8)
# C2 / C3 - kitchen small appliance circuits (GFCI)
receptacle(22.0, 1.2, "C2", 22.65, 1.65)
receptacle(30.5, 1.2, "C3", 31.15, 1.65)
receptacle(38.8, 10.5, "C2", 38.05, 10.95, vertical_wall=True)
receptacle(38.8, 12.8, "C3", 38.05, 13.25, vertical_wall=True)
receptacle(26.0, 14.3, "C2", 26.65, 13.8)
receptacle(34.0, 14.3, "C3", 34.65, 13.8)
# C4 - bedroom receptacles (AFCI)
receptacle(3.0, 26.75, "C4", 3.65, 26.3)
receptacle(1.2, 24.5, "C4", 1.85, 24.9, vertical_wall=True)
receptacle(8.0, 19.05, "C4", 8.7, 19.6)
receptacle(12.8, 25.5, "C4", 12.05, 25.9, vertical_wall=True)
receptacle(24.0, 26.75, "C4", 24.65, 26.3)
receptacle(34.8, 24.5, "C4", 34.05, 24.9, vertical_wall=True)
receptacle(28.5, 19.05, "C4", 29.25, 19.05)
receptacle(22.55, 24.5, "C4", 23.25, 24.9, vertical_wall=True)
# C5 - bath receptacle (GFCI)
receptacle(20.8, 23.0, "C5 GFCI", 20.15, 24.05, vertical_wall=True)

# --- Smoke detectors (C6, interconnected) -----------------------------------
smoke(17.0, 16.7)  # hall
smoke(6.5, 26.5)  # bedroom 1
smoke(28.5, 26.5)  # bedroom 2

# ---------------------------------------------------------------------------
# Sheet layout: border, title, dimensions, legend, panel schedule, notes
# ---------------------------------------------------------------------------

# Border
rect(-3.0, -9.0, 57.0, 38.0, "A-ANNO")
rect(-2.7, -8.7, 56.7, 37.7, "A-ANNO")

# Title banner
text("RESIDENTIAL ELECTRICAL LAYOUT", 20.0, 35.4, 1.6, "A-ANNO")
text(
    'FIRST DRAFT  -  SINGLE-STORY  -  40\'-0" x 28\'-0"  -  1,120 SQ FT GROSS',
    20.0,
    33.4,
    0.52,
    "A-ANNO",
)
line(1.0, 31.9, 39.0, 31.9, "A-ANNO")

# Overall dimensions
ty = 30.0
line(0.0, ty, W, ty, "A-ANNO")
for x in (0.0, W):
    line(x, ty - 0.35, x, ty + 0.35, "A-ANNO")
text('40\'-0"', W / 2, ty + 0.6, 0.55, "A-ANNO")

tx = 41.2
line(tx, 0.0, tx, D, "A-ANNO")
for y in (0.0, D):
    line(tx - 0.35, y, tx + 0.35, y, "A-ANNO")
text('28\'-0"', tx + 0.65, D / 2, 0.55, "A-ANNO", rotation=90)

# --- Legend -----------------------------------------------------------------
text("LEGEND", 42.8, 36.2, 0.62, "A-ANNO", align=Align.MIDDLE_LEFT)
line(42.8, 35.6, 47.5, 35.6, "A-ANNO")

lx = 43.55
legend_y = [34.7, 33.4, 32.1, 30.8, 29.5, 28.2, 26.9]
ltx = 45.0


def legend_text(s, y):
    text(s, ltx, y, 0.38, "A-ANNO", align=Align.MIDDLE_LEFT)


# ceiling light
y = legend_y[0]
msp.add_circle((lx, y), 0.45, dxfattribs={"layer": "E-LIGHT"})
line(lx - 0.32, y - 0.32, lx + 0.32, y + 0.32, "E-LIGHT")
line(lx - 0.32, y + 0.32, lx + 0.32, y - 0.32, "E-LIGHT")
legend_text("CEILING LIGHT (L1 / C7)", y)

# duplex receptacle
y = legend_y[1]
msp.add_circle((lx, y), 0.33, dxfattribs={"layer": "E-RECEPT"})
for o in (-0.12, 0.12):
    line(lx + o, y - 0.22, lx + o, y + 0.22, "E-RECEPT")
legend_text("DUPLEX RECEPTACLE, 125V", y)

# GFCI receptacle
y = legend_y[2]
msp.add_circle((lx, y), 0.33, dxfattribs={"layer": "E-RECEPT"})
for o in (-0.12, 0.12):
    line(lx + o, y - 0.22, lx + o, y + 0.22, "E-RECEPT")
legend_text("GFCI RECEPTACLE (BATH, KITCHEN)", y)

# switch
y = legend_y[3]
msp.add_circle((lx, y), 0.22, dxfattribs={"layer": "E-SWITCH"})
legend_text('WALL SWITCH, 48" AFF', y)

# switch leg
y = legend_y[4]
line(lx - 0.65, y, lx + 0.65, y, "E-SWITCH-LEG")
legend_text("SWITCH LEG (DASHED)", y)

# smoke detector
y = legend_y[5]
msp.add_circle((lx, y), 0.42, dxfattribs={"layer": "E-SMOKE"})
text("SD", lx, y, 0.32, "E-SMOKE")
legend_text("SMOKE DETECTOR, INTERCONNECTED", y)

# panel
y = legend_y[6]
rect(lx - 0.32, y - 0.42, lx + 0.32, y + 0.42, "E-PANEL")
line(lx - 0.2, y - 0.3, lx + 0.2, y + 0.3, "E-PANEL")
legend_text("PANEL P1, 100A, 24-SPACE", y)

# --- Panel schedule ---------------------------------------------------------
sch_x0, sch_x1 = 42.8, 56.0
col_ckt, col_desc, col_brk = 43.9, 53.0, 56.0
sch_title_y = 25.3
sub_y = 24.62
sch_top = 24.2
header_h = 0.85
row_h = 1.28
n_rows = 12
sch_bottom = sch_top - header_h - n_rows * row_h

text("PANEL P1 - SCHEDULE", sch_x0, sch_title_y, 0.58, "A-ANNO", align=Align.MIDDLE_LEFT)
text(
    "SERVICE: 120/240V, 1-PH, 3-WIRE, 100A MAIN",
    sch_x0,
    sub_y,
    0.34,
    "A-ANNO",
    align=Align.MIDDLE_LEFT,
)

rect(sch_x0, sch_bottom, sch_x1, sch_top, "A-ANNO")
line(sch_x0, sch_top - header_h, sch_x1, sch_top - header_h, "A-ANNO")
line(col_ckt, sch_bottom, col_ckt, sch_top, "A-ANNO")
line(col_desc, sch_bottom, col_desc, sch_top, "A-ANNO")

hdr_y = sch_top - header_h / 2
text("CKT", (sch_x0 + col_ckt) / 2, hdr_y, 0.32, "A-ANNO")
text("DESCRIPTION", col_ckt + 0.3, hdr_y, 0.38, "A-ANNO", align=Align.MIDDLE_LEFT)
text("BREAKER", (col_desc + col_brk) / 2, hdr_y, 0.38, "A-ANNO")

circuits = [
    (1, "Living room receptacles", "20A 1P"),
    (2, "Kitchen counter rec. 1", "20A GFCI"),
    (3, "Kitchen counter rec. 2", "20A GFCI"),
    (4, "Bedroom receptacles", "20A AFCI"),
    (5, "Bath receptacles", "20A GFCI"),
    (6, "Smoke detectors (linked)", "15A AFCI"),
    (7, "Lighting - living, hall", "15A 1P"),
    (8, "Lighting - kitchen/dining", "15A 1P"),
    (9, "Lighting - bedrooms, bath", "15A AFCI"),
    (10, "Spare", "20A 1P"),
    (11, "Spare", "20A 1P"),
    (12, "Spare", "20A 1P"),
]
rows_top = sch_top - header_h
for i, (num, desc, brk) in enumerate(circuits):
    y_top = rows_top - i * row_h
    y_mid = y_top - row_h / 2
    if i < n_rows - 1:
        line(sch_x0, y_top - row_h, sch_x1, y_top - row_h, "A-ANNO")
    text(str(num), (sch_x0 + col_ckt) / 2, y_mid, 0.4, "A-ANNO")
    text(desc, col_ckt + 0.3, y_mid, 0.36, "A-ANNO", align=Align.MIDDLE_LEFT)
    text(brk, (col_desc + col_brk) / 2, y_mid, 0.38, "A-ANNO")

text(
    "ALL BRANCH BREAKERS 1-POLE.",
    sch_x0,
    sch_bottom - 0.7,
    0.34,
    "A-ANNO",
    align=Align.MIDDLE_LEFT,
)
text(
    "SPARES 10-12: RANGE, WATER HEATER, DRYER.",
    sch_x0,
    sch_bottom - 1.25,
    0.34,
    "A-ANNO",
    align=Align.MIDDLE_LEFT,
)

# --- General notes ----------------------------------------------------------
notes = [
    "FIRST DRAFT - LAYOUT ONLY. NOT FOR CONSTRUCTION. VERIFY ALL DIMENSIONS ON SITE.",
    "1 DRAWING UNIT = 1 FOOT. PLOT 3/16\" = 1'-0\" ON 17x11 SHEET (LANDSCAPE).",
    "ALL RECEPTACLES 125V DUPLEX UNLESS NOTED. GFCI WHERE MARKED (NEC 210.8).",
    "AFCI PROTECTION FOR BEDROOM AND BRANCH CIRCUITS (NEC 210.12).",
    "SWITCHES AT 48\" AFF; RECEPTACLES AT 12\"-16\" AFF (TYPICAL).",
    "SMOKE DETECTORS HARDWIRED AND INTERCONNECTED (NEC 210.70 / IRC R314).",
    "BEDROOM RECEPTACLES: NO POINT OVER 6 FT ALONG WALL (NEC 210.52(A)) - VERIFY.",
    "CIRCUIT NUMBERS REFER TO PANEL P1 SCHEDULE. SWITCH LEGS SHOWN DASHED.",
]
text("GENERAL NOTES", -2.0, -1.7, 0.6, "A-ANNO", align=Align.MIDDLE_LEFT)
line(-2.0, -2.25, 12.0, -2.25, "A-ANNO")
ny = -2.95
for i, note in enumerate(notes):
    prefix = "" if i == 0 else f"{i}. "
    text(prefix + note, -2.0, ny, 0.42, "A-ANNO", align=Align.MIDDLE_LEFT)
    ny -= 0.72

# --- Title block ------------------------------------------------------------
tb_x0, tb_x1 = 34.5, 56.7
tb_y0, tb_y1 = -8.7, -1.4
tb_split = 45.3
text_top = 1.8
rect(tb_x0, tb_y0, tb_x1, tb_y1, "A-ANNO")
line(tb_x0, tb_y1 - text_top, tb_x1, tb_y1 - text_top, "A-ANNO")

text(
    "RESIDENTIAL ELECTRICAL LAYOUT",
    (tb_x0 + tb_x1) / 2,
    tb_y1 - 0.72,
    0.62,
    "A-ANNO",
)
text(
    "FIRST DRAFT - FLOOR PLAN AND CIRCUIT LAYOUT",
    (tb_x0 + tb_x1) / 2,
    tb_y1 - 1.42,
    0.4,
    "A-ANNO",
)

rows = [
    ("PROJECT: RESIDENTIAL BLUEPRINT", "DRAWN: ILEX"),
    ("DRAWING: E-0.1  FLOOR PLAN + ELECTRICAL", f"DATE: 2026-12-23"),
    ("SCALE: 3/16\" = 1'-0\" @ 17x11", "SHEET: 1 OF 1"),
    ("UNITS: FEET  NET: 1,011 SF", "DRAFT - NOT FOR CONSTRUCTION"),
]
row_top = tb_y1 - text_top
row_h_tb = (row_top - tb_y0) / len(rows)
for i, (left, right) in enumerate(rows):
    y_mid = row_top - (i + 0.5) * row_h_tb
    if i > 0:
        line(tb_x0, row_top - i * row_h_tb, tb_x1, row_top - i * row_h_tb, "A-ANNO")
    text(left, tb_x0 + 0.3, y_mid, 0.4, "A-ANNO", align=Align.MIDDLE_LEFT)
    text(right, tb_x1 - 0.3, y_mid, 0.4, "A-ANNO", align=Align.MIDDLE_RIGHT)
line(tb_split, tb_y0, tb_split, row_top, "A-ANNO")

# ---------------------------------------------------------------------------
# Save DXF, audit, and render PDF / PNG
# ---------------------------------------------------------------------------


def main():
    DXF_PATH.parent.mkdir(parents=True, exist_ok=True)
    auditor = doc.audit()
    if auditor.has_errors:
        for err in auditor.errors:
            print("AUDIT ERROR:", err)
        raise SystemExit("DXF audit failed")
    doc.saveas(DXF_PATH)
    print(f"Wrote {DXF_PATH.relative_to(ROOT)} ({len(msp)} entities)")

    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from ezdxf.addons.drawing import Frontend, RenderContext
    from ezdxf.addons.drawing.config import BackgroundPolicy, Configuration
    from ezdxf.addons.drawing.matplotlib import MatplotlibBackend

    fig = plt.figure(figsize=(17, 11))
    ax = fig.add_axes([0, 0, 1, 1])
    backend = MatplotlibBackend(ax)
    config = Configuration(background_policy=BackgroundPolicy.BLACK)
    Frontend(RenderContext(doc), backend, config=config).draw_layout(msp, finalize=True)
    ax.set_axis_off()
    fig.patch.set_facecolor("black")

    PDF_PATH.parent.mkdir(parents=True, exist_ok=True)
    PNG_PATH.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(PDF_PATH, format="pdf", facecolor="black")
    fig.savefig(PNG_PATH, format="png", dpi=200, facecolor="black")
    plt.close(fig)
    print(f"Wrote {PDF_PATH.relative_to(ROOT)}")
    print(f"Wrote {PNG_PATH.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
