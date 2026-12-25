# Draft 1 - Residential Electrical Layout Notes

**Status:** First draft - layout only. Not for construction.
**Files:** `cad/residential-electrical-draft.dxf`, `drawings/residential-electrical-draft.pdf`, `renders/residential-electrical-draft.png`
**Generator:** `cad/generate_draft.py` (1 drawing unit = 1 foot, all coordinates in feet)

## 1. Design assumptions

- Single-story house, rectangular footprint: 40'-0" x 28'-0" (1,120 sq ft gross, about 1,011 sq ft net).
- 120/240V, single-phase, 3-wire service. 100A main breaker, 24-space panel (P1), mounted in the hall.
- Exterior walls 6" thick, interior walls 4" thick. Wall thickness is drawn but not structurally sized.
- 10 ceiling lights, 7 switches, 19 receptacles, 3 hardwired smoke detectors.
- Appliances (range, water heater, dryer) are not drawn or calculated yet. Circuits 10-12 are spare.

## 2. Room schedule

| Room | Bounds (ft) | Size | Net area |
| --- | --- | --- | --- |
| Living room | x 0.5-20.0, y 0.5-15.0 | 19'-6" x 14'-6" | 283 sq ft |
| Kitchen / dining | x 20.35-39.5, y 0.5-15.0 | 19'-2" x 14'-6" | 278 sq ft |
| Hall | x 0.5-39.5, y 15.35-18.0 | 39'-0" x 2'-8" | 103 sq ft |
| Bedroom 1 | x 0.5-13.5, y 18.35-27.5 | 13'-0" x 9'-2" | 119 sq ft |
| Bath | x 13.85-21.5, y 18.35-27.5 | 7'-8" x 9'-2" | 70 sq ft |
| Bedroom 2 | x 21.85-35.5, y 18.35-27.5 | 13'-8" x 9'-2" | 125 sq ft |
| Closet | x 35.85-39.5, y 18.35-27.5 | 3'-8" x 9'-2" | 33 sq ft |

Openings (draft only - check against real framing):

- Front door: south wall, x 8.0-11.0.
- Windows: south x 14-17, 25-28, 33-36; north x 5-8, 17-19, 27-30; west and east y 4-7 and y 20-23.
- Cased openings: living to kitchen (x = 20 wall, y 4-10), living to hall (x 4-7), kitchen to hall (x 27-30).
- Interior doors: 2'-8" wide (closet door 2'-6").

## 3. Panel P1 schedule

| CKT | Description | Breaker | Devices |
| --- | --- | --- | --- |
| 1 | Living room receptacles | 20A 1P | 4 duplex |
| 2 | Kitchen counter receptacles 1 | 20A GFCI | 3 duplex |
| 3 | Kitchen counter receptacles 2 | 20A GFCI | 3 duplex |
| 4 | Bedroom receptacles | 20A AFCI | 8 duplex |
| 5 | Bath receptacles | 20A GFCI | 1 duplex |
| 6 | Smoke detectors (linked) | 15A AFCI | 3 detectors |
| 7 | Lighting - living, hall | 15A 1P | L1, L2, L5, L6; S1, S3 |
| 8 | Lighting - kitchen / dining | 15A 1P | L3, L4; S2 |
| 9 | Lighting - bedrooms, bath, closet | 15A AFCI | L7-L10; S4-S7 |
| 10-12 | Spare | 20A 1P | Reserved for range, water heater, dryer |

## 4. Device list

| ID | Type | Location (ft) | Circuit | Control |
| --- | --- | --- | --- | --- |
| L1 | Ceiling light | (6.5, 8.0) living | C7 | S1 |
| L2 | Ceiling light | (14.0, 8.0) living | C7 | S1 |
| L3 | Ceiling light | (26.0, 8.0) kitchen | C8 | S2 |
| L4 | Ceiling light | (34.0, 8.0) kitchen / dining | C8 | S2 |
| L5 | Ceiling light | (7.0, 16.7) hall | C7 | S3 |
| L6 | Ceiling light | (26.0, 16.7) hall | C7 | S3 |
| L7 | Ceiling light | (6.5, 23.4) bedroom 1 | C9 | S4 |
| L8 | Ceiling light | (17.65, 23.3) bath | C9 | S5 |
| L9 | Ceiling light | (28.5, 23.4) bedroom 2 | C9 | S6 |
| L10 | Ceiling light | (37.7, 23.4) closet | C9 | S7 |
| S1 | Switch | (11.8, 0.9) living, by front door | C7 | - |
| S2 | Switch | (20.75, 11.3) kitchen, by opening | C8 | - |
| S3 | Switch | (4.4, 15.85) hall, by living opening | C7 | - |
| S4 | Switch | (12.3, 18.7) bedroom 1, by door | C9 | - |
| S5 | Switch | (17.4, 18.6) bath, by door | C9 | - |
| S6 | Switch | (22.3, 18.6) bedroom 2, by door | C9 | - |
| S7 | Switch | (36.15, 22.0) closet, inside door | C9 | - |
| SD1-SD3 | Smoke detector | (17.0, 16.7) hall; (6.5, 26.5) BR1; (28.5, 26.5) BR2 | C6 | Interconnected |
| P1 | Panel | (31.4-32.6, 15.35-16.55) hall | Service | 100A main |

Receptacles (all 125V duplex):
C1 living: (3.0, 1.2), (18.5, 1.2), (1.2, 11.0), (15.0, 14.3).
C2 kitchen: (22.0, 1.2), (38.8, 10.5), (26.0, 14.3).
C3 kitchen: (30.5, 1.2), (38.8, 12.8), (34.0, 14.3).
C4 bedrooms: (3.0, 26.75), (1.2, 24.5), (8.0, 19.05), (12.8, 25.5), (24.0, 26.75), (34.8, 24.5), (28.5, 19.05), (22.55, 24.5).
C5 bath: (20.8, 23.0) - GFCI.

## 5. Code notes used for the draft

These are draft checks against common US residential rules (NEC 2023 and IRC). Confirm with your local code and instructor before you rely on them.

- **NEC 210.11(C)(1):** kitchen needs two 20A small-appliance branch circuits (C2, C3).
- **NEC 210.8:** GFCI for kitchen counter, bathroom, and other wet locations (C2, C3, C5 marked GFCI).
- **NEC 210.12:** AFCI for bedroom and other branch circuits (C4, C6, C9 marked AFCI). Check the edition your area uses.
- **NEC 210.52(A):** receptacle spacing - no point on a wall more than 6 ft from a receptacle. Bedroom and living room spacing in this draft is close but NOT fully checked yet.
- **NEC 210.70:** lighting outlet required in each room; switch-controlled. Hall lights are on one switch (S3) - a second switch or 3-way may be better for a 39 ft hall.
- **IRC R314 / NEC 210.70:** smoke alarms in each bedroom and in the hall, hardwired and interconnected (C6).
- **NEC 210.52(C):** kitchen counter receptacle placement depends on the final counter layout. Counters are not drawn yet.

## 6. Open items / next steps

Draft 1 is the base. The next work is Draft 2, done by hand in AutoCAD. The plan for it is in two docs:

- `docs/build-guide.md`: how to draw the plan in AutoCAD by hand, in order, with all coordinates, symbol sizes, sheet layout, and the Step 4-9 design changes.
- `docs/draft-2-worksheets.md`: fill-in tables for the load calculation, kitchen counters and appliance circuits, receptacle spacing check, wire sizes, and a change checklist.

Short list of the open items:

1. Run a real service load calculation (NEC 220) to confirm 100A or move to 200A.
2. Draw the kitchen counter and appliance layout, then place counter receptacles and dedicated circuits (range, water heater, dryer, dishwasher, disposal).
3. Check receptacle spacing on every wall (6 ft rule) and add the missing receptacles. The current draft fails this check on several walls.
4. Add a 3-way switch pair for the 39 ft hall.
5. Add GFCI protection for the bath light.
6. Add wire sizes, homerun notes, and a wiring riser diagram.
7. Add the missing hall receptacle (NEC 210.52(H)) and the front and back outside receptacles (NEC 210.52(E)).
8. Set up a layout (17x11) in AutoCAD and plot to PDF.
9. In AutoCAD: open `cad/residential-electrical-draft.dxf`, save as `.dwg` (`SAVEAS`), then edit layers as needed.

## 7. Layers in the DXF

| Layer | Contents | Color (ACI) |
| --- | --- | --- |
| A-WALL-EXT | Exterior walls | 7 |
| A-WALL-INT | Interior walls | 8 |
| A-DOOR | Door leaves and swings | 7 |
| A-WINDOW | Window symbols | 4 |
| A-ROOM | Room names and areas | 9 |
| A-ANNO | Border, title, legend, schedule, notes | 7 |
| E-LIGHT | Ceiling lights | 2 |
| E-SWITCH | Switches | 4 |
| E-SWITCH-LEG | Switch legs (dashed) | 4 |
| E-RECEPT | Receptacles | 3 |
| E-PANEL | Panel P1 | 1 |
| E-SMOKE | Smoke detectors | 6 |
| E-DEVICE-TAG | Device IDs | 6 |
| E-CIRCUIT-TAG | Circuit tags | 6 |

## 8. Regenerate

```bash
python3 -m venv .venv
.venv/bin/pip install ezdxf matplotlib
.venv/bin/python cad/generate_draft.py
```
