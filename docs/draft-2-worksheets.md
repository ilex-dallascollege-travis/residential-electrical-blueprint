# Draft 2 Worksheets - Fill These In Before You Draw

**Purpose:** Fill-in tables for Steps 4-9 of `docs/build-guide.md`. Use them to make the design decisions first. Then draw the changes in AutoCAD yourself.
**Code basis:** NEC 2023 (National Electrical Code) with common US residential rules. Confirm with your instructor and local code before you rely on it.
**Values marked "typical" are examples only.** Replace them with real nameplate values.

---

## Worksheet A - Service load calculation (NEC 220, standard method)

Use the outside dimensions of the house: 40 ft x 28 ft = 1,120 sq ft.

| Line | Item | Rule | Your VA |
| --- | --- | --- | --- |
| A1 | General lighting | 3 VA per sq ft x 1,120 sq ft | 3,360 |
| A2 | Small-appliance branch circuits (kitchen) | 2 x 1,500 VA | 3,000 |
| A3 | Laundry branch circuit | 1 x 1,500 VA | 1,500 |
| A4 | Subtotal (A1 + A2 + A3) | | 7,860 |
| A5 | Demand on A4 | First 3,000 VA at 100%, rest at 35% (NEC 220.42) | 4,701 |
| A6 | Range (electric) | Nameplate, or NEC 220.55 Table, Column C | 8,000 |
| A7 | Water heater (electric) | Nameplate | 4,500 |
| A8 | Dryer | Nameplate, but not less than 5,000 VA (NEC 220.54) | 5,500 |
| A9 | Dishwasher | Nameplate | 1,200 |
| A10 | Disposal | Nameplate | 800 |
| A11 | Microwave / hood, fixed in place | Nameplate | 1,000 |
| A12 | Heating or cooling | Larger of the two at 100% (NEC 220.60) | 0 (none in draft) |
| A13 | **Total VA** (A5 + A6 through A12) | | **25,701** |
| A14 | **Total amps** = A13 / 240 | | **107 A** |

**Example result:** about 107A with an electric range, water heater, and dryer. That is more than 100A.

**With gas appliances** (range, water heater, dryer gas: A6 = A7 = A8 = 0):
Total = 4,701 + 1,200 + 800 + 1,000 = 7,701 VA, or about 32A. 100A is fine.

**Decision:**

- [ ] Stay at 100A panel P1, 24-space. Reason: ______________________
- [ ] Move to 200A panel P1, 40-space. Reason: ______________________

**What to change on the sheet if 200A:**

1. Panel label: `P1  200A`, `40-SPACE`.
2. Schedule subtitle: `200A MAIN`.
3. Service wire size: see Worksheet D.
4. Grounding electrode conductor: see Worksheet D.

**Notes:**

- NEC 220.82 has an optional method for dwelling units. It often gives a smaller number. Ask your instructor which method they want. The standard method above is the one to show first.
- If you add a garage, add its floor area to A1 (3 VA per sq ft).
- NEC 230.79 requires at least 100A for a one-family dwelling service.

---

## Worksheet B - Kitchen counters and appliance circuits

### B1. Counter layout (proposal)

Draw the counters on layer `A-ANNO` or a new `A-CABINET` layer (color 9, thin line).

| Counter | Bounds (ft) | Notes |
| --- | --- | --- |
| South run | x 20.35-39.5, y 0.5-2.5 | Range on this run, x 24-28 |
| East run | x 37.5-39.5, y 0.5-13.5 | Sink under east window, center y = 5.5 |

Change these numbers if you want a different kitchen. Then redo B2.

### B2. Counter receptacle check (NEC 210.52(C))

Rule: no point along the counter wall line is more than 2 ft from a receptacle. Every counter space 12 in wide or more needs one. Do not count receptacles below the countertop.

| Counter wall line | Length (ft) | Counter receptacles now | Largest gap (ft) | Pass (2 ft max)? | Fix |
| --- | --- | --- | --- | --- | --- |
| South run, x 20.35-24 (left of range) | 3.65 | none | 3.65 | No | Add at x = 22.0 (already on plan) |
| Range, x 24-28 | - | - | - | Exempt | None (NEC 210.52(C) exception) |
| South run, x 28-39.5 (right of range) | 11.5 | (30.5, 1.2) | 9.0 | No | Add at x = 34.5 |
| East run, y 0.5-13.5, sink at y 5.5 (approx. 4.5-6.5) | split by sink | (38.8, 10.5), (38.8, 12.8) | 8.0 (y 0.5-8.5) | No | Add at y = 2.5 and y = 8.5 |
| North wall, x 20.35-27 (wall space, not counter) | 6.65 | (26.0, 14.3) | 5.65 | Yes | None |
| North wall, x 30-39.5 (wall space, not counter) | 9.5 | (34.0, 14.3) | 5.5 | Yes | None |
| West wall, y 0.5-4 | 3.5 | none | 3.5 | No | Add at (21.05, 2.25) |
| West wall, y 10-15 | 5.0 | none | 5.0 | No | Add at (21.05, 12.5) |

Check the exceptions for sinks and ranges in the edition your area uses. The 2023 NEC allows a receptacle to be "as near as practical" when the normal spot is blocked. That exception does not remove the need for the receptacles.

The extra counter receptacles go on C2 or C3 (alternate them left to right). All must be GFCI. This is a proposal; the exact spots depend on your final counter.

### B3. Appliance circuits

Fill in the breaker and wire size from the nameplate. The values below are typical.

| Load | Circuit | Breaker | Poles | Wire (Cu) | Nameplate VA or W | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| Electric range | C10 | 40A | 2 | 8 AWG | 8,000 | Use the nameplate: 40A or 50A circuit |
| Water heater | C11 | 30A | 2 | 10 AWG | 4,500 | Tank type, typical 30 gal |
| Dryer | C12 | 30A | 2 | 10 AWG | 5,500 | Check nameplate: some dryers need 30A, some 40A |
| Dishwasher | C13 | 20A | 1 | 12 AWG | 1,200 | Dedicated, or share C2/C3 per local rule |
| Disposal | C14 | 20A | 1 | 12 AWG | 800 | Dedicated, or share with dishwasher |
| Microwave / hood | C15 | 20A | 1 | 12 AWG | 1,000 | Dedicated if fixed in place and not on a counter circuit |
| Laundry (if a laundry area is added) | C16 | 20A | 1 | 12 AWG | 1,500 | Required by NEC 210.11(C)(2) if there is a laundry area |
| Outdoor receptacles (if added) | C1 or C5 | 20A | 1 | 12 AWG | - | GFCI, weatherproof (WP) |

Check these items when you add a circuit:

- [ ] The row is added to the panel schedule, and the schedule box is tall enough.
- [ ] The device or note is on the plan. A note is fine for an appliance that is not drawn.
- [ ] The 240V circuits say `2P` in the breaker column.
- [ ] The spare rows 10-12 are gone or changed to real loads.

---

## Worksheet C - Receptacle spacing check (6 ft rule, NEC 210.52(A))

Rule: measure along the floor line of every wall. No point may be more than 6 ft from a receptacle. Wall space 2 ft or wider needs a receptacle. Doorways, cased openings, and floor-to-ceiling windows break the wall space. Regular windows do not.

The tables below show Draft 1 as drawn. `Gap` means the longest distance from a corner, door edge, or opening edge to the nearest receptacle.

### C1. Living room (x 0.5-20.0, y 0.5-15.0)

| Wall | Segment (ft) | Receptacle(s) now | Largest gap (ft) | Pass? | Suggested fix (add on C1) |
| --- | --- | --- | --- | --- | --- |
| South, y = 0.5 | x 0.5-8.0 (left of front door) | x = 3.0 | 5.0 | Yes | None |
| South, y = 0.5 | x 11.0-20.0 (right of front door) | x = 18.5 | 7.5 | **No** | Add at (15.0, 1.2) |
| North, y = 15.0 | x 0.5-4.0 (left of opening) | none | 3.5 | **No** | Add at (2.25, 14.3) |
| North, y = 15.0 | x 7.0-20.0 (right of opening) | x = 15.0 | 8.0 | **No** | Add at (9.5, 14.3) |
| West, x = 0.5 | y 0.5-15.0 | y = 11.0 | 10.5 | **No** | Add at (1.2, 5.0) |
| East, x = 20.0 | y 0.5-4.0 (below opening) | none | 3.5 | **No** | Add at (19.3, 2.3) |
| East, x = 20.0 | y 10.0-15.0 (above opening) | none | 5.0 | **No** | Add at (19.3, 12.5) |

Result: 6 new receptacles in the living room (C1 total goes from 4 to 10).

### C2. Bedroom 1 (x 0.5-13.5, y 18.35-27.5)

| Wall | Segment (ft) | Receptacle(s) now | Largest gap (ft) | Pass? | Suggested fix (add on C4) |
| --- | --- | --- | --- | --- | --- |
| North, y = 27.5 | x 0.5-13.5 | x = 3.0 | 10.5 | **No** | Add at (8.5, 26.75) |
| South, y = 18.35 | x 0.5-9.0 (left of door) | x = 8.0 | 7.5 | **No** | Add at (4.5, 19.05) |
| South, y = 18.35 | x 11.67-13.5 (right of door) | none | 1.83 | No need (under 2 ft) | None |
| West, x = 0.5 | y 18.35-27.5 | y = 24.5 | 6.15 | **No** (just over 6) | Add at (1.2, 21.8) |
| East, x = 13.5 | y 18.35-27.5 | y = 25.5 | 7.15 | **No** | Add at (12.8, 21.5) |

Result: 4 new receptacles in bedroom 1.

### C3. Bedroom 2 (x 21.85-35.5, y 18.35-27.5)

| Wall | Segment (ft) | Receptacle(s) now | Largest gap (ft) | Pass? | Suggested fix (add on C4) |
| --- | --- | --- | --- | --- | --- |
| North, y = 27.5 | x 21.85-35.5 | x = 24.0 | 11.5 | **No** | Add at (30.0, 26.75) |
| South, y = 18.35 | x 21.85-23.5 (left of door) | none | 1.65 | No need (under 2 ft) | None |
| South, y = 18.35 | x 26.17-35.5 (right of door) | x = 28.5 | 7.0 | **No** | Add at (31.8, 19.05) |
| West, x = 21.85 | y 18.35-27.5 | y = 24.5 | 6.15 | **No** (just over 6) | Add at (22.55, 21.8) |
| East, x = 35.5 | y 18.35-27.5 | y = 24.5 | 6.15 | **No** (just over 6) | Add at (34.8, 21.8) |

Result: 4 new receptacles in bedroom 2.

### C4. Hall, bath, kitchen, outside, laundry

| Area | Rule | Now | Action |
| --- | --- | --- | --- |
| Hall (39 ft long) | NEC 210.52(H): at least one receptacle for a hallway 10 ft or longer | none | Add one at (13.5, 17.65) on C1. Rename C1 `Living / hall receptacles` |
| Bath | At least one receptacle within 3 ft of the basin edge, on a 20A circuit (NEC 210.52(D)) | one at (20.8, 23.0), C5 | Check the distance once you draw the sink. The sink is at the east wall, so check the basin edge |
| Kitchen | Wall space rule + counter rule | counter points go to Worksheet B | Do Worksheet B2 |
| Outside | NEC 210.52(E): one receptacle at the front and one at the back, at grade level, not more than 6.5 ft above grade | none | Add one at the front (south wall, about x 17.5) and one at the back (north wall, about x 22.0). Use `WP` and GFCI. Put both on C1 or C5 |
| Laundry | NEC 210.11(C)(2): one 20A laundry circuit where there is a laundry area | no laundry area in the plan | Note it, or add a laundry area and a circuit |
| Smoke detectors | One in each bedroom and in the hall, hardwired and interconnected (IRC R314) | SD1 hall, SD2 BR1, SD3 BR2 | Pass |

### C5. What to update on the sheet after Worksheet C

- Add the new receptacle symbols and tags on layer E-RECEPT / E-CIRCUIT-TAG.
- Update the panel schedule: C1 becomes `Living / hall receptacles` (and outside if you put them there). Count the duplexes in the device list.
- Change general note 7 to `RECEPTACLE SPACING CHECKED - NO POINT OVER 6 FT (NEC 210.52(A)).`
- Add a note for the outside receptacles: `EXTERIOR RECEPTACLES: GFCI, WEATHERPROOF, AT GRADE LEVEL (NEC 210.52(E)).`

---

## Worksheet D - Wire sizes and circuits (Draft 2)

### D1. Branch circuits

| CKT | Load | Breaker | Wire (copper) | Notes |
| --- | --- | --- | --- | --- |
| 1 | Living / hall / outside receptacles | 20A 1P | 12 AWG | Outside receptacles must be GFCI |
| 2 | Kitchen counter receptacles 1 | 20A GFCI | 12 AWG | 20A small-appliance circuit (NEC 210.11(C)(1)) |
| 3 | Kitchen counter receptacles 2 | 20A GFCI | 12 AWG | 20A small-appliance circuit |
| 4 | Bedroom receptacles | 20A AFCI | 12 AWG | AFCI (NEC 210.12) |
| 5 | Bath receptacles + L8 | 20A GFCI | 12 AWG | Same-bathroom light is allowed (NEC 210.11(C)(3)) |
| 6 | Smoke detectors | 15A AFCI | 14 AWG | Interconnected |
| 7 | Lighting - living, hall (3-way) | 15A 1P | 14 AWG | S3 and S3A are 3-way switches |
| 8 | Lighting - kitchen / dining | 15A 1P | 14 AWG | |
| 9 | Lighting - bedrooms, closet | 15A AFCI | 14 AWG | AFCI |
| 10 | Range | 40A 2P | 8 AWG | 6 AWG and 50A if the nameplate needs it |
| 11 | Water heater | 30A 2P | 10 AWG | |
| 12 | Dryer | 30A 2P | 10 AWG | |
| 13 | Dishwasher | 20A 1P | 12 AWG | GFCI if required by the edition you use |
| 14 | Disposal | 20A 1P | 12 AWG | |
| 15 | Microwave / hood | 20A 1P | 12 AWG | If fixed in place |
| 16 | Laundry (only if added) | 20A 1P | 12 AWG | NEC 210.11(C)(2) |

Rule of thumb: 15A = 14 AWG copper, 20A = 12 AWG copper. NEC 240.4(D) limits 14 AWG to 15A and 12 AWG to 20A. Do not put a larger breaker on these wires.

### D2. Service and grounding

| Item | 100A service | 200A service | Code basis |
| --- | --- | --- | --- |
| Service conductors (copper) | 4 AWG | 2/0 AWG | NEC Table 310.12, dwelling 83% rule |
| Service conductors (aluminum) | 2 AWG | 4/0 AWG | Same table |
| Main breaker | 100A, 2-pole | 200A, 2-pole | |
| Panel spaces | 24 | 40 | Give at least 2 spare spaces |
| Grounding electrode conductor (copper) | 8 AWG | 4 AWG | NEC Table 250.66 |
| Neutral | Same size or smaller, per NEC 220.61 | | |
| Equipment ground (branch circuits) | 14 AWG on 15A, 12 AWG on 20A, 10 AWG on 30A, 8 AWG on 40A | | NEC Table 250.122 (with the circuit wires) |

### D3. Panel schedule changes to draw

| Old row | New row |
| --- | --- |
| 1 Living room receptacles | 1 Living / hall / outside receptacles - 20A 1P - 12 AWG |
| 5 Bath receptacles | 5 Bath receptacles and light - 20A GFCI - 12 AWG |
| 7 Lighting - living, hall | 7 Lighting - living, hall (3-way) - 15A 1P - 14 AWG |
| 9 Lighting - bedrooms, bath | 9 Lighting - bedrooms, closet - 15A AFCI - 14 AWG |
| 10-12 Spare | 10 Range, 11 Water heater, 12 Dryer (20A 2P each shown as 40A / 30A / 30A), 13 Dishwasher, 14 Disposal, 15 Microwave / hood |
| Subtitle 100A | 200A if Worksheet A says so |
| Panel label 100A / 24-SPACE | 200A / 40-SPACE if Worksheet A says so |

---

## Worksheet E - Draft 2 change list (tick as you draw)

- [ ] Panel P1: amps and spaces match Worksheet A
- [ ] Panel schedule: new rows 1, 5, 7, 9, 10-15; subtitle matches service
- [ ] Kitchen counters drawn; counter receptacles pass the 2 ft rule
- [ ] Kitchen counter receptacles tagged GFCI; appliance circuits added
- [ ] Living room: 6 new receptacles (C1)
- [ ] Bedroom 1: 4 new receptacles (C4)
- [ ] Bedroom 2: 4 new receptacles (C4)
- [ ] Hall: 1 receptacle (C1)
- [ ] Outside: front and back receptacles (GFCI, WP)
- [ ] L8 and S5 moved to C5 (or GFCI breaker on C9)
- [ ] Hall: S3A added at (38.2, 15.85); travellers and legs drawn
- [ ] Wire size column or text added to the schedule
- [ ] Homerun note and riser diagram added
- [ ] General note 7 updated (spacing checked)
- [ ] General note 3 updated (GFCI locations)
- [ ] Title block date and sheet title updated
- [ ] `AUDIT` shows no errors; `PURGE` is clean
- [ ] PDF and PNG exported with new names; README and notes updated
