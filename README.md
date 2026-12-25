# Residential Electrical Layout

**Status:** First draft in progress
**Phase:** Phase 1 - CAD & Electrical Foundations
**Tools:** AutoCAD / Electrical Schematics

## Objective
Architectural floor plan with full residential electrical circuit and wiring schematics.

## Design Scope & Specifications
- **Primary Focus:** Residential floor plan layered with breaker panel distribution, lighting circuits, and outlet load layouts.
- **Deliverables:** Source CAD or scanned manual sheets, annotated blueprints, and browser-viewable PNG/PDF renders.

## Milestones
- [ ] Research & reference specifications
- [ ] Initial rough layout & calculations
- [ ] Primary CAD or manual technical draft
- [ ] Final annotated blueprint & exported renders

## Directory Layout
- cad/ - Native CAD source files (.dwg, .dxf) and the draft generator script
- drawings/ - High-resolution scans or exported technical sheets (.pdf)
- renders/ - PNG/JPG blueprint snapshots embedded here
- docs/ - Calculations, component specs, wiring notes, and BOM

## Blueprints & Renders

### Draft 1 - first rough layout (not for construction)
40'-0" x 28'-0" single-story plan, 100A panel P1, 12-circuit schedule, 10 lights, 7 switches, 19 receptacles, 3 hardwired smoke detectors.

![Draft 1 electrical floor plan](renders/residential-electrical-draft.png)

- DXF for AutoCAD: [cad/residential-electrical-draft.dxf](cad/residential-electrical-draft.dxf)
- PDF sheet: [drawings/residential-electrical-draft.pdf](drawings/residential-electrical-draft.pdf)
- Notes, circuit schedule and device list: [docs/draft-1-notes.md](docs/draft-1-notes.md)
- Generator script: [cad/generate_draft.py](cad/generate_draft.py)

To open in AutoCAD: open the DXF, then use `SAVEAS` to save it as a `.dwg`. To change the layout, edit `cad/generate_draft.py` and run it again.

### Draft 2 planning docs (no CAD files yet)

Draft 2 is drawn by hand in AutoCAD. The docs below tell you what to draw and why. They do not change the CAD or render files.

- [docs/build-guide.md](docs/build-guide.md): step-by-step build guide for AutoCAD. Includes drawing setup, layers, drawing order, all coordinates, symbol sizes, sheet layout, plot steps, and the 10-step task list (load calc, kitchen circuits, spacing check, 3-way hall switch, bath GFCI, wire sizes and riser diagram).
- [docs/draft-2-worksheets.md](docs/draft-2-worksheets.md): fill-in worksheets for the service load calculation, kitchen counters and appliance circuits, the 6 ft receptacle spacing check, wire sizes, and a change checklist.
