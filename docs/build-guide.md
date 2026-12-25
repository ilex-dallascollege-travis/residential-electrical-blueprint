# Build Guide - How to Draw This Plan in AutoCAD by Hand

**Purpose:** This guide is a plan for building Draft 2 in AutoCAD yourself. It tells you what to draw, in what order, and with what numbers.
**It is not a drawing.** No CAD or render files are changed by this guide.
**Where the numbers come from:** `docs/draft-1-notes.md` (Draft 1) and `cad/generate_draft.py` (the script that made Draft 1). All coordinates below match the Draft 1 DXF.
**Units:** All numbers in this guide are in feet, the same as the Draft 1 DXF. If your AutoCAD drawing uses architectural inches (1 unit = 1 inch), type the values as feet-inches. For example, type `3'-0"` where this guide says `3.0`, and `0'-6"` where it says `0.5`.

---

## Part 1 - Start a new drawing (Steps 1-3)

### Step 1 - New drawing and units

1. Start a new drawing from `acad.dwt` (or `acadiso.dwt` if your AutoCAD uses metric defaults).
2. Type `UNITS`. Set **Type** to Architectural, **Precision** to 0'-0 1/16", and **Insertion scale** to Inches.
3. Type `LIMITS`. Set the lower corner to `-6',-12'` and the upper corner to `60',42'`. Type `ZOOM` then `ALL`.
4. Type `SAVEAS`. Save as `cad/residential-electrical-draft.dwg` in your repo. Make a new file; do not overwrite anything in `cad/` unless you mean to.

**Done when:** The drawing is in architectural units and the saved file is a DWG.

### Step 2 - Layers

Type `LAYER` and make these 14 layers. Use the same names and colors as the Draft 1 DXF. Set layer `A-WALL-EXT` as current.

| Layer | Color (ACI) | Linetype | What goes on it |
| --- | --- | --- | --- |
| A-WALL-EXT | 7 White | Continuous | Exterior walls |
| A-WALL-INT | 8 Gray | Continuous | Interior walls |
| A-DOOR | 7 White | Continuous | Door leaves and swings |
| A-WINDOW | 4 Cyan | Continuous | Window symbols |
| A-ROOM | 9 Light gray | Continuous | Room names and areas |
| A-ANNO | 7 White | Continuous | Border, title, legend, schedule, notes, dimensions |
| E-LIGHT | 2 Yellow | Continuous | Ceiling lights |
| E-SWITCH | 4 Cyan | Continuous | Switches |
| E-SWITCH-LEG | 4 Cyan | **DASHED** | Switch legs (dashed lines) |
| E-RECEPT | 3 Green | Continuous | Receptacles |
| E-PANEL | 1 Red | Continuous | Panel P1 |
| E-SMOKE | 6 Magenta | Continuous | Smoke detectors |
| E-DEVICE-TAG | 6 Magenta | Continuous | Device IDs (L1, S1, SD, P1) |
| E-CIRCUIT-TAG | 6 Magenta | Continuous | Circuit tags (C1, C2, ...) |

If the DASHED linetype is not in your drawing, type `LINETYPE`, load `DASHED` from `acad.lin`, then set `LTSCALE` to 1. If the dashes are too small to see, type `LTSCALE` and try 24 or 48.

Make one text style called `DRAFT` with font `Arial` (or `txt.shx`). Set height to 0 and width factor to 1.
Layer `A-ANNO` holds all text, so text color follows the layer color.

**Done when:** All 14 layers exist and A-WALL-EXT is current.

### Step 3 - Plan the drawing order

Draw in this order so later items sit on top of walls:

1. Exterior walls and openings
2. Windows
3. Interior walls and openings
4. Doors (leaf and swing arc)
5. Room names and areas
6. Panel P1
7. Lights, switches, receptacles, smoke detectors
8. Switch legs
9. Device tags and circuit tags
10. Sheet frame, title, legend, panel schedule, notes, title block
11. Dimensions

The Draft 1 DXF, PDF, and PNG are your reference while you draw. Open the DXF in a second tab and copy the look. Do not copy or edit the DXF file itself unless you want to.

---

## Part 2 - Draw the plan shell

### 2.1 Exterior walls (layer A-WALL-EXT, 6 in thick = 0.5 ft)

The house is 40'-0" wide (x = 0 to 40) and 28'-0" deep (y = 0 to 28, y up).

| Wall | Rectangle (x0, y0) to (x1, y1) | Breaks in the wall |
| --- | --- | --- |
| South | (0, 0) to (40, 0.5) | Front door x 8.0-11.0. Windows x 14-17, 25-28, 33-36 |
| North | (0, 27.5) to (40, 28) | Windows x 5-8, 17-19, 27-30 |
| West | (0, 0.5) to (0.5, 27.5) | Windows y 4-7, 20-23 |
| East | (39.5, 0.5) to (40, 27.5) | Windows y 4-7, 20-23 |

Method: draw each wall as a closed rectangle with `REC` (or `PLINE` and `C` to close). Type `EXPLODE` if you need to trim. Where there is an opening, draw two short rectangles for the wall parts on each side. Do not draw a line across the opening.

### 2.2 Window symbols (layer A-WINDOW)

For each window opening, draw 4 lines inside the wall thickness:

- One line at 1/3 of the wall thickness, along the full opening.
- One line at 2/3 of the wall thickness, along the full opening.
- Two short lines across the wall thickness, one at each end of the opening.

Example, south wall window x 14-17 (wall y 0 to 0.5): lines at y = 0.167 and y = 0.333 from x = 14 to 17, plus lines at x = 14 and x = 17 from y = 0 to 0.5.
For a vertical wall (west or east), swap x and y.

### 2.3 Interior walls (layer A-WALL-INT, 4 in thick = 0.35 ft)

| Wall | Rectangle | Breaks in the wall |
| --- | --- | --- |
| Living / kitchen | (20.0, 0.5) to (20.35, 15.0) | Cased opening y 4.0-10.0 (no door) |
| South rooms / hall | (0.5, 15.0) to (39.5, 15.35) | Cased openings x 4.0-7.0 and x 27.0-30.0 (no doors) |
| Hall / north rooms | (0.5, 18.0) to (39.5, 18.35) | Doors x 9.0-11.67, 15.5-17.17, 23.5-26.17, 36.5-39.0 |
| Bedroom 1 / bath | (13.5, 18.35) to (13.85, 27.5) | None |
| Bath / bedroom 2 | (21.5, 18.35) to (21.85, 27.5) | None |
| Bedroom 2 / closet | (35.5, 18.35) to (35.85, 27.5) | None |

Cased openings have no door and no symbol. Leave the gap open.

### 2.4 Doors (layer A-DOOR)

Each door is two parts: a straight leaf line and a quarter-circle swing arc.

| Door | Opening | Hinge point | Leaf direction | Swing |
| --- | --- | --- | --- | --- |
| Front door | x 8.0-11.0, wall y 0.5 | (11.0, 0.5) | Up, to (11.0, 3.5) | Arc from leaf tip to (8.0, 0.5), into living room |
| Bedroom 1 | x 9.0-11.67, wall y 18.35 | (11.67, 18.35) | Up, length 2.67 | Arc to (9.0, 18.35) |
| Bath | x 15.5-17.17, wall y 18.35 | (15.5, 18.35) | Up, length 1.67 | Arc to (17.17, 18.35) |
| Bedroom 2 | x 23.5-26.17, wall y 18.35 | (26.17, 18.35) | Up, length 2.67 | Arc to (23.5, 18.35) |
| Closet | x 36.5-39.0, wall y 18.35 | (36.5, 18.35) | Up, length 2.5 | Arc to (39.0, 18.35) |

Method: `LINE` for the leaf. `ARC` then pick Center (the hinge), Start (the leaf tip), End (the latch point on the wall). Leaf length equals opening width.

### 2.5 Room names and areas (layer A-ROOM)

The area text sits 1.15 ft below the name.

| Text | Position (x, y) | Text height (ft) |
| --- | --- | --- |
| LIVING ROOM | (10.25, 12.6) | 0.85 |
| 283 SF NET | (10.25, 11.45) | 0.45 |
| KITCHEN / DINING | (29.9, 12.6) | 0.85 |
| 278 SF NET | (29.9, 11.45) | 0.45 |
| BEDROOM 1 | (5.3, 20.5) | 0.80 |
| 119 SF NET | (5.3, 19.4) | 0.45 |
| BATH | (19.45, 20.95) | 0.60 |
| 70 SF NET | (19.45, 20.05) | 0.45 |
| BEDROOM 2 | (29.5, 20.6) | 0.80 |
| 125 SF NET | (29.5, 19.5) | 0.45 |
| CLOSET | (37.7, 25.5) | 0.50 |
| 33 SF NET | (37.7, 24.7) | 0.40 |
| HALL  103 SF NET | (12.5, 16.25) | 0.50 |

Use middle-center alignment for all room text. Room areas come from the room schedule in `docs/draft-1-notes.md`.

---

## Part 3 - Draw the electrical devices

All shapes below are in feet. Draw them with `CIRCLE`, `LINE`, and `TEXT`.

| Symbol | Layer | How to draw it |
| --- | --- | --- |
| Ceiling light | E-LIGHT | Circle, radius 0.5. Two lines across the center at 45 degrees, each from -0.35 to +0.35 in x and y. Tag below at y - 0.98 |
| Switch | E-SWITCH | Circle, radius 0.22. Tag 0.45 ft to the right and up, or to the left for S3, S6, S7 |
| Duplex receptacle | E-RECEPT | Circle, radius 0.35. Two short lines 0.24 ft long at 0.12 ft on each side of center. On a horizontal wall the lines are vertical. On a vertical (side) wall the lines are horizontal |
| Smoke detector | E-SMOKE | Circle, radius 0.45. Text `SD` in the center, height 0.34 |
| Panel P1 | E-PANEL | Outer rectangle (31.4, 15.35) to (32.6, 16.55). Inner rectangle (31.52, 15.47) to (32.48, 16.43). Diagonal line from (31.52, 15.47) to (32.48, 16.43) |
| Switch leg | E-SWITCH-LEG | Polyline, dashed. Use `PLINE` with points from the switch to the light |

Text heights: device tags 0.42 (switch, panel), circuit tags 0.40, light tags 0.40, smoke text 0.34.

### 3.1 Panel P1 (layer E-PANEL)

- Outer rectangle: (31.4, 15.35) to (32.6, 16.55). It sits on the south wall of the hall.
- Inner rectangle and diagonal line, as in the table above.
- Text `P1  100A` at (33.0, 16.3), left aligned, height 0.42.
- Text `24-SPACE` at (33.0, 15.8), left aligned, height 0.42.
- Both text items go on layer E-DEVICE-TAG.

### 3.2 Ceiling lights (layer E-LIGHT)

Tag format: `L1 / C7`. Put the tag at (x, y - 0.98) on layer E-CIRCUIT-TAG.

| Tag | Center (x, y) | Room | Circuit |
| --- | --- | --- | --- |
| L1 / C7 | (6.5, 8.0) | Living | 7 |
| L2 / C7 | (14.0, 8.0) | Living | 7 |
| L3 / C8 | (26.0, 8.0) | Kitchen | 8 |
| L4 / C8 | (34.0, 8.0) | Kitchen / dining | 8 |
| L5 / C7 | (7.0, 16.7) | Hall | 7 |
| L6 / C7 | (26.0, 16.7) | Hall | 7 |
| L7 / C9 | (6.5, 23.4) | Bedroom 1 | 9 |
| L8 / C9 | (17.65, 23.3) | Bath | 9 |
| L9 / C9 | (28.5, 23.4) | Bedroom 2 | 9 |
| L10 / C9 | (37.7, 23.4) | Closet | 9 |

### 3.3 Switches (layer E-SWITCH)

Tag on layer E-DEVICE-TAG, height 0.42, at (x + 0.45, y + 0.4) unless noted.

| Tag | Center (x, y) | Where | Tag note |
| --- | --- | --- | --- |
| S1 | (11.8, 0.9) | Living, by front door | Right of symbol |
| S2 | (20.75, 11.3) | Kitchen, by opening | Right of symbol |
| S3 | (4.4, 15.85) | Hall, by living opening | Left of symbol: (3.95, 16.25) |
| S4 | (12.3, 18.7) | Bedroom 1, by door | Right of symbol |
| S5 | (17.4, 18.6) | Bath, by door | Right of symbol |
| S6 | (22.3, 18.6) | Bedroom 2, by door | Left of symbol: (21.85, 19.0) |
| S7 | (36.15, 22.0) | Closet, inside door | Below symbol: (36.15, 21.35) |

### 3.4 Switch legs (layer E-SWITCH-LEG, dashed)

Each switch leg is one polyline that starts at the switch and ends at the light. Add the Draft 2 changes from Part 5 before you finalize these.

| From | To | Points |
| --- | --- | --- |
| S1 (11.8, 0.9) | L1 (6.5, 8.0) | (11.8, 0.9) to (6.5, 8.0) |
| S1 (11.8, 0.9) | L2 (14.0, 8.0) | (11.8, 0.9) to (14.0, 8.0) |
| S2 (20.75, 11.3) | L3 (26.0, 8.0) | (20.75, 11.3) to (26.0, 8.0) |
| S2 (20.75, 11.3) | L4 (34.0, 8.0) | (20.75, 11.3) to (34.0, 8.0) |
| S3 (4.4, 15.85) | L5 (7.0, 16.7) | (4.4, 15.85) to (7.0, 16.7) |
| S3 (4.4, 15.85) | L6 (26.0, 16.7) | (4.4, 15.85), (4.4, 17.35), (26.0, 17.35), (26.0, 16.7) |
| S4 (12.3, 18.7) | L7 (6.5, 23.4) | (12.3, 18.7) to (6.5, 23.4) |
| S5 (17.4, 18.6) | L8 (17.65, 23.3) | (17.4, 18.6) to (17.65, 23.3) |
| S6 (22.3, 18.6) | L9 (28.5, 23.4) | (22.3, 18.6) to (28.5, 23.4) |
| S7 (36.15, 22.0) | L10 (37.7, 23.4) | (36.15, 22.0) to (37.7, 23.4) |

### 3.5 Receptacles (layer E-RECEPT)

All are 125V duplex. Tag on layer E-CIRCUIT-TAG, height 0.40, about 0.6 ft to the right of the symbol and 0.4 ft up, inside the room. On side walls, put the tag on the room side of the symbol.

| Circuit | Tag text | Positions (x, y) | Wall |
| --- | --- | --- | --- |
| C1 | `C1` | (3.0, 1.2) | South wall, living |
| C1 | `C1` | (18.5, 1.2) | South wall, living |
| C1 | `C1` | (1.2, 11.0) | West wall, living (side wall symbol) |
| C1 | `C1` | (15.0, 14.3) | North wall, living |
| C2 | `C2` | (22.0, 1.2) | South wall, kitchen |
| C3 | `C3` | (30.5, 1.2) | South wall, kitchen |
| C2 | `C2` | (38.8, 10.5) | East wall, kitchen (side wall symbol) |
| C3 | `C3` | (38.8, 12.8) | East wall, kitchen (side wall symbol) |
| C2 | `C2` | (26.0, 14.3) | North wall, kitchen |
| C3 | `C3` | (34.0, 14.3) | North wall, kitchen |
| C4 | `C4` | (3.0, 26.75) | North wall, bedroom 1 |
| C4 | `C4` | (1.2, 24.5) | West wall, bedroom 1 (side wall symbol) |
| C4 | `C4` | (8.0, 19.05) | South wall, bedroom 1 |
| C4 | `C4` | (12.8, 25.5) | East wall, bedroom 1 (side wall symbol) |
| C4 | `C4` | (24.0, 26.75) | North wall, bedroom 2 |
| C4 | `C4` | (34.8, 24.5) | East wall, bedroom 2 (side wall symbol) |
| C4 | `C4` | (28.5, 19.05) | South wall, bedroom 2 |
| C4 | `C4` | (22.55, 24.5) | West wall, bedroom 2 (side wall symbol) |
| C5 GFCI | `C5 GFCI` | (20.8, 23.0) | East wall, bath, by sink (side wall symbol) |

The 6 ft wall spacing check is NOT done in Draft 1. See `docs/draft-2-worksheets.md` and Part 5 before you place the final receptacles.

### 3.6 Smoke detectors (layer E-SMOKE, circuit C6)

| ID | Center (x, y) | Where |
| --- | --- | --- |
| SD1 | (17.0, 16.7) | Hall |
| SD2 | (6.5, 26.5) | Bedroom 1 |
| SD3 | (28.5, 26.5) | Bedroom 2 |

Draw the circle with radius 0.45 and the text `SD` in the middle, height 0.34. Add a note that they are hardwired and interconnected.

---

## Part 4 - Sheet frame, legend, schedule, notes

Draft 1 puts the frame, legend, schedule, notes, and title block in model space, around the plan. You can copy the same layout. Or make a paper-space layout for a 17x11 sheet and put these items in paper space. Pick one and stay with it.

### 4.1 Border and title (layer A-ANNO)

| Item | Position / size |
| --- | --- |
| Outer border | Rectangle (-3, -9) to (57, 38) |
| Inner border | Rectangle (-2.7, -8.7) to (56.7, 37.7) |
| Main title `RESIDENTIAL ELECTRICAL LAYOUT` | Center (20, 35.4), height 1.6 |
| Subtitle `FIRST DRAFT - SINGLE-STORY - 40'-0" x 28'-0" - 1,120 SQ FT GROSS` | Center (20, 33.4), height 0.52 |
| Title rule | Line from (1, 31.9) to (39, 31.9) |
| 40'-0" dimension | Line from (0, 30) to (40, 30), ticks at x = 0 and x = 40 (0.35 each way), text at (20, 30.6), height 0.55 |
| 28'-0" dimension | Line from (41.2, 0) to (41.2, 28), ticks at y = 0 and y = 28, text at (41.85, 14), height 0.55, rotated 90 degrees |

For true dimensions with arrows, use `DIMLINEAR` on layer A-ANNO instead of drawing lines. Set the dimension text height to about 0.5.

### 4.2 Legend (layer A-ANNO, symbols on their own layers)

Heading `LEGEND` at (42.8, 36.2), left aligned, height 0.62. Rule from (42.8, 35.6) to (47.5, 35.6).
Symbols at x = 43.55. Text at x = 45.0, height 0.38, left aligned. Rows from top to bottom:

| Row y | Symbol | Text |
| --- | --- | --- |
| 34.7 | Ceiling light, radius 0.45 | CEILING LIGHT (L1 / C7) |
| 33.4 | Duplex receptacle, radius 0.33 | DUPLEX RECEPTACLE, 125V |
| 32.1 | GFCI receptacle (same symbol) | GFCI RECEPTACLE (BATH, KITCHEN) |
| 30.8 | Switch, radius 0.22 | WALL SWITCH, 48" AFF |
| 29.5 | Dashed line 1.3 ft long | SWITCH LEG (DASHED) |
| 28.2 | Smoke detector, radius 0.42, text SD | SMOKE DETECTOR, INTERCONNECTED |
| 26.9 | Panel, 0.64 x 0.84, with diagonal | PANEL P1, 100A, 24-SPACE |

`AFF` means above finished floor. 48" AFF is the typical switch height.

### 4.3 Panel schedule (layer A-ANNO)

- Box: x from 42.8 to 56.0, top at y = 24.2, header row 0.85 high, 12 rows at 1.28 each. Bottom of the box is at y = 7.99.
- Column lines at x = 43.9 and x = 53.0.
- Heading `PANEL P1 - SCHEDULE` at (42.8, 25.3), height 0.58. Subtitle at (42.8, 24.62), height 0.34: `SERVICE: 120/240V, 1-PH, 3-WIRE, 100A MAIN`.
- Header text: `CKT` at x 43.35, `DESCRIPTION` at x 44.2 (left), `BREAKER` at x 54.5.

| CKT | DESCRIPTION | BREAKER |
| --- | --- | --- |
| 1 | Living room receptacles | 20A 1P |
| 2 | Kitchen counter rec. 1 | 20A GFCI |
| 3 | Kitchen counter rec. 2 | 20A GFCI |
| 4 | Bedroom receptacles | 20A AFCI |
| 5 | Bath receptacles | 20A GFCI |
| 6 | Smoke detectors (linked) | 15A AFCI |
| 7 | Lighting - living, hall | 15A 1P |
| 8 | Lighting - kitchen / dining | 15A 1P |
| 9 | Lighting - bedrooms, bath | 15A AFCI |
| 10 | Spare | 20A 1P |
| 11 | Spare | 20A 1P |
| 12 | Spare | 20A 1P |

Notes under the box, left aligned at x = 42.8: `ALL BRANCH BREAKERS 1-POLE.` at y = 7.29, and `SPARES 10-12: RANGE, WATER HEATER, DRYER.` at y = 6.74. These change in Draft 2; see the worksheets.

GFCI means ground-fault circuit interrupter. It trips when current leaks to ground, for example through water. AFCI means arc-fault circuit interrupter. It trips on a sparking fault.

### 4.4 General notes (layer A-ANNO)

Heading `GENERAL NOTES` at (-2.0, -1.7), height 0.6. Rule from (-2.0, -2.25) to (12, -2.25). Note text left aligned at x = -2.0, height 0.42, rows 0.72 apart, first row at y = -2.95.

1. FIRST DRAFT - LAYOUT ONLY. NOT FOR CONSTRUCTION. VERIFY ALL DIMENSIONS ON SITE.
2. 1 DRAWING UNIT = 1 FOOT. PLOT 3/16" = 1'-0" ON 17x11 SHEET (LANDSCAPE).
3. ALL RECEPTACLES 125V DUPLEX UNLESS NOTED. GFCI WHERE MARKED (NEC 210.8).
4. AFCI PROTECTION FOR BEDROOM AND BRANCH CIRCUITS (NEC 210.12).
5. SWITCHES AT 48" AFF; RECEPTACLES AT 12"-16" AFF (TYPICAL).
6. SMOKE DETECTORS HARDWIRED AND INTERCONNECTED (NEC 210.70 / IRC R314).
7. BEDROOM RECEPTACLES: NO POINT OVER 6 FT ALONG WALL (NEC 210.52(A)) - VERIFY.
8. CIRCUIT NUMBERS REFER TO PANEL P1 SCHEDULE. SWITCH LEGS SHOWN DASHED.

NEC means National Electrical Code. IRC means International Residential Code.

### 4.5 Title block (layer A-ANNO)

- Box from (34.5, -8.7) to (56.7, -1.4). Top band 1.8 ft high, split at y = -3.2.
- Top band line 1: `RESIDENTIAL ELECTRICAL LAYOUT` centered at (45.6, -2.12), height 0.62.
- Top band line 2: `FIRST DRAFT - FLOOR PLAN AND CIRCUIT LAYOUT` centered at (45.6, -2.82), height 0.40.
- Four rows below, split by a vertical line at x = 45.3. Left text at x = 34.8, right text at x = 56.4 (right aligned), height 0.4:

| Row | Left | Right |
| --- | --- | --- |
| 1 | PROJECT: RESIDENTIAL BLUEPRINT | DRAWN: ILEX |
| 2 | DRAWING: E-0.1  FLOOR PLAN + ELECTRICAL | DATE: (today's date) |
| 3 | SCALE: 3/16" = 1'-0" @ 17x11 | SHEET: 1 OF 1 |
| 4 | UNITS: FEET  NET: 1,011 SF | DRAFT - NOT FOR CONSTRUCTION |

Finish Part 1-4, save, and check your drawing against the Draft 1 PDF/PNG. That is the end of Step 3. Then do the design work in Part 5.

---

## Part 5 - Design changes for Draft 2 (Steps 4-9)

Do these in order. Each step changes both the plan and the sheet. The fill-in numbers and tables are in `docs/draft-2-worksheets.md`.

### Step 4 - Service load calculation, then pick 100A or 200A

1. Fill in the load worksheet in `docs/draft-2-worksheets.md` with typical values first, then with real nameplate values.
2. If the result is more than 100A, change the service to 200A:
   - Change the panel text to `P1  200A` and `40-SPACE`.
   - Change the schedule subtitle to `SERVICE: 120/240V, 1-PH, 3-WIRE, 200A MAIN`.
   - Change the general note that mentions the service, if any.
3. Write the result in `docs/draft-1-notes.md` or a new `docs/load-calculation.md`.
4. Say what changed on the sheet: panel text, panel size, service wire size (from the wire table in the worksheets).

The example numbers in the worksheet give about 107A when the range, water heater, and dryer are all electric. That is over 100A. With gas appliances it drops to about 32A, and 100A is fine. Use your own values.

### Step 5 - Kitchen counters and appliance circuits

1. Draw the counter outline on layer A-ANNO (or a new layer `A-CABINET`, color 9) with a thin line. Proposed layout that fits the current kitchen receptacles:
   - South counter: x 20.35 to 39.5, y 0.5 to 2.5 (2 ft deep).
   - East counter: x 37.5 to 39.5, y 0.5 to 13.5 (2 ft deep).
   - Sink under the east window, centered at y = 5.5. Range on the south wall between x 24 and x 28.
2. Check counter receptacle spacing. NEC 210.52(C)(1): no point along the counter wall line is more than 2 ft from a receptacle, and every counter space 12 in wide or more needs one. All counter receptacles must be on, above, or no more than 20 in above the countertop (2023 NEC 210.52(C)(3)). Receptacles below the counter do not count.
3. Move or add counter receptacles so the 2 ft rule passes. Mark C2 and C3 on the plan and in the schedule as GFCI.
4. Add the appliance circuits. Replace the spare rows 10-12 with real circuits, and add rows up to the spaces you need:

| New CKT | Load | Breaker (typical) | Wire (Cu) | Suggested plan note |
| --- | --- | --- | --- | --- |
| 10 | Electric range | 40A (use range nameplate) | 8 AWG (6 AWG for 50A) | Range at south wall |
| 11 | Water heater | 30A | 10 AWG | Water heater, location TBD |
| 12 | Dryer | 30A | 10 AWG | Dryer, laundry area TBD |
| 13 | Dishwasher | 20A | 12 AWG | Under counter (or on C2/C3) |
| 14 | Disposal | 20A | 12 AWG | Under sink (or on C2/C3) |
| 15 | Microwave / hood, if fixed in place | 20A | 12 AWG | Above range |

5. 240V loads (range, water heater, dryer) need a 2-pole breaker and a 3-wire or 4-wire circuit. Show them in the schedule as `2P`.
6. Add a note: `LAUNDRY CIRCUIT 20A REQUIRED IF A LAUNDRY AREA IS ADDED (NEC 210.11(C)(2)).` The plan has no laundry room yet.
7. Check the 12-row schedule box fits the new rows. If you add rows, make the box taller or use the empty space under the notes.

### Step 6 - Receptacle spacing check on every wall (6 ft rule)

1. Use the check table in `docs/draft-2-worksheets.md`. It lists each wall, the receptacles on it now, the longest gap, and the spots to add.
2. Add the new receptacles on the correct layer, with circuit tags. Assign each new one to a circuit that makes sense:
   - Living room and hall additions: C1 (rename it `Living / hall receptacles`).
   - Bedroom additions: C4.
3. Add one hall receptacle. NEC 210.52(H) requires at least one receptacle for a hallway 10 ft or longer. The hall is 39 ft and has none.
4. Add two exterior receptacles, one at the front and one at the back, at grade level (NEC 210.52(E)). Put them on a GFCI-protected circuit and mark them `WP` (weatherproof).
5. Add a 20A laundry circuit note if you add a laundry area (Step 5).
6. Update the general note 7 so it no longer says `VERIFY`. Change it to `RECEPTACLE SPACING CHECKED - NO POINT OVER 6 FT (NEC 210.52(A)).`

### Step 7 - 3-way switch for the hall

1. Add switch `S3A` at (38.2, 15.85) on the south wall of the hall, near the east end. Draw it like the other switches.
2. Delete the long switch leg from S3 to L6 that runs through the hall at y = 17.35.
3. Draw the new switch legs, all dashed:
   - S3 (4.4, 15.85) to S3A (38.2, 15.85): draw this as two parallel dashed lines about 0.08 ft apart, and label it `3-WAY TRAVELERS`.
   - S3A (38.2, 15.85) to L6 (26.0, 16.7): one dashed line.
   - S3 (4.4, 15.85) to L5 (7.0, 16.7): keep this line.
4. Wiring: circuit 7 hot goes to the common screw of S3. Two travellers run from S3 to S3A. The common screw of S3A feeds L5 and L6.
5. Tag both switches `S3` / `S3A`. In the schedule, circuit 7 description becomes `Lighting - living, hall (3-way hall)`.
6. Leave L5 and L6 on C7. If you want the hall lights on their own circuit, add a new 15A row and move L5, L6, S3, S3A to it.

### Step 8 - GFCI protection for the bath light

1. Move L8 and S5 to circuit 5. Change the light tag to `L8 / C5` and move the switch leg from S5 to L8 to layer E-SWITCH-LEG but note it is on C5. Change the switch tag to `S5`.
2. Move the S5 to L8 leg and the L8 tag to circuit C5. Change the schedule row 5 to `Bath receptacles and light` with `20A GFCI`.
3. Change row 9 to `Lighting - bedrooms, closet` and the breaker text to `15A AFCI`.
4. Optional: instead of moving L8, put a GFCI breaker on circuit 9 and write `15A GFCI/AFCI` in the breaker column. Pick one method; do not do both.
5. Check: a 20A bathroom circuit may feed lights and a fan in the same bathroom (NEC 210.11(C)(3)). It may not feed other rooms.

### Step 9 - Wire sizes, homerun notes, and riser diagram

1. Add a wire size column to the panel schedule, or put the wire size in the description. Use the wire table in `docs/draft-2-worksheets.md`.
2. Wire size rule of thumb for this house: 15A circuit = 14 AWG copper, 20A circuit = 12 AWG copper. Use the breaker table for the larger circuits.
3. Add a `WIRE SIZE` column header in the schedule box, or add a second line under each circuit description. Widen the box if needed.
4. Add a homerun mark at the panel: a short note `HR = HOMERUN TO PANEL P1` in the general notes, and a small arrow or tag on each circuit at the panel. A simple way is one dashed line from each circuit group to P1; a cleaner way is one note that says `ALL CIRCUITS HOMERUN TO P1`.
5. Draw a riser diagram on a free corner of the sheet, for example the empty space at the bottom left under the general notes, or on a second sheet `E-0.2`. The diagram is simple:

```
  SERVICE (overhead or underground)
        |
     METER  -->  MAIN BREAKER (100A or 200A, 2-pole)
                     |
          +----------+------------------- PANEL P1 BUS (120/240V)
          |
  1-pole 120V branch breakers: C1..C9, C13..C15
          |-- C1  20A 12 AWG --> living + hall receptacles
          |-- C2  20A GFCI 12 AWG --> kitchen counter receptacles 1
          |-- C3  20A GFCI 12 AWG --> kitchen counter receptacles 2
          |-- C4  20A AFCI 12 AWG --> bedroom receptacles
          |-- C5  20A GFCI 12 AWG --> bath receptacles + L8
          |-- C6  15A AFCI 14 AWG --> SD1, SD2, SD3 (interconnected)
          |-- C7  15A 14 AWG --> L1, L2, L5, L6, S1, S3, S3A
          |-- C8  15A 14 AWG --> L3, L4, S2
          |-- C9  15A AFCI 14 AWG --> L7, L9, L10, S4, S6, S7
  2-pole 240V branch breakers: C10..C12
          |-- C10 40A 8 AWG --> range
          |-- C11 30A 10 AWG --> water heater
          |-- C12 30A 10 AWG --> dryer
  GROUND: grounding electrode conductor to ground rod (8 AWG Cu for 100A, 4 AWG for 200A)
  NEUTRAL: white; GROUND: bare or green
```

6. Add the service wire size to the title block or the panel label: `SERVICE: 4 AWG Cu` for 100A, or `2/0 AWG Cu` for 200A (NEC Table 310.12).
7. Add a note: `CONFIRM ALL WIRE SIZES WITH NAME PLATE DATA AND LOCAL CODE.`

---

## Part 6 - Plot and share (Step 10)

### 10.1 Plot to PDF

**Option A - plot from model space (matches Draft 1):**
1. Type `PLOT`. Printer: `DWG To PDF.pc3`. Paper: `ISO full bleed A3` or a 17x11 sheet. Orientation: Landscape.
2. Plot area: `Window`, pick the outer border corners (-3, -9) and (57, 38). Or pick `Extents`.
3. Plot scale: `Fit to paper`, center the plot, and check `Plot with plot styles` off. The border is 60 x 47 ft, so fit gives about 0.23 in per foot. This is not exactly 3/16" = 1'-0".
4. To get exactly 3/16" = 1'-0" on the model-space border: use a custom scale so 1 drawing unit (1 foot) prints at 3/16 in. In the plot dialog choose `Custom` and set paper units = inches, drawing units = 1, scale 0.1875. The border then prints 11.25 in wide on a 17x11 sheet.
5. Save the PDF to `drawings/` only when you are ready to replace the Draft 1 file. Use a new name for Draft 2, for example `drawings/residential-electrical-draft-2.pdf`.

**Option B - paper-space layout (cleaner):**
1. Right-click a layout tab, then `New layout`.
2. Type `PAGESETUP`. Paper 17x11 landscape. Printer `DWG To PDF.pc3`.
3. Type `VIEWPORT`. Place a viewport around the plan in model space. Set the viewport scale to `3/16" = 1'-0"` in the Properties palette (if the drawing is in inches) or to a custom scale of 1:64 if needed.
4. Put the border, legend, schedule, notes, and title block in paper space on their own layers (`A-ANNO` or a `P-ANNO` layer). Lock the viewport.
5. Type `PLOT`. Paper 17x11, scale 1:1, plot the layout. The result is exactly the size shown on the sheet.

### 10.2 Final checks before you share

1. Every device has a tag and a circuit tag.
2. Every circuit in the panel schedule has at least one device on the plan. Every circuit tag on the plan is in the schedule.
3. Panel text says the correct amps and spaces. The schedule subtitle matches.
4. The title block has a name, a date, and says `DRAFT - NOT FOR CONSTRUCTION`.
5. The `VERIFY` note is gone or changed to what you checked.
6. The drawing opens with no errors. Type `AUDIT` then `Y`.
7. Type `PURGE` to remove unused layers and blocks.

### 10.3 Save and share

1. Type `SAVEAS` and save the DWG in `cad/`.
2. Plot the PDF into `drawings/`.
3. For a PNG preview, plot to `PublishToWeb PNG.pc3` or export the PDF page as an image, and save it in `renders/`.
4. Update `README.md` with Draft 2 and the new links.
5. Update `docs/draft-1-notes.md` or add `docs/draft-2-notes.md` with what changed.
6. Commit and push when you are satisfied. Example commit message: `Add Draft 2: load calc, kitchen circuits, spacing check, 3-way hall switch`.

Do not commit or push before you finish the checks in 10.2.

---

## Quick reference: commands used

| Task | Command |
| --- | --- |
| Units | `UNITS` |
| Limits | `LIMITS`, then `ZOOM` `ALL` |
| Layers | `LAYER` |
| Linetypes | `LINETYPE`, `LTSCALE` |
| Text style | `STYLE` |
| Rectangle | `REC` |
| Polyline | `PLINE` |
| Circle | `CIRCLE` |
| Arc | `ARC` |
| Trim | `TRIM` |
| Dimension | `DIMLINEAR` |
| Viewport | `VIEWPORT`, `PAGESETUP` |
| Plot | `PLOT` |
| Check file | `AUDIT`, `PURGE` |
| Save | `SAVEAS` |
