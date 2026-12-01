# As-Sunnah Madrasa Bus Fleet (5 Buses) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

This plan details the addition of the **5 authentic As-Sunnah Madrasa student transport buses** (মাদরাসাতুস সুন্নাহ ছাত্র পরিবহন বাস বহর) into the open yard directly east of the Central High-Rise Tower, matching the user's uploaded reference photos (`media_1794281091427_b3466d97.png`, `media_1794281154345_219f88df.webp`, `media_1794281198121_04ad3da4.jpg`, `media_1794281224686_0eda886a.jpg`).

---

## 1. Architectural & Spatial Context

- **Target Location:** Open yard immediately east of Central High-Rise Tower (`X = -85m, Y = -38m` in Blender / Three.js `X = -85, Z = +38`).
- **Yard Coordinates:** `X = -52.0m, Y = -28.0m` (Three.js `X = -52.0m, Z = +28.0m`).
  - Distance from Central Tower east edge (`X = -72m`): 12 meters east.
  - Distance from Mosque west edge (`X = +22m`): 74 meters west.
  - Distance from Central Avenue south sidewalk (`Z = +7m`): 17 meters south (completely clear of all roads and sidewalks).
- **5 Buses Layout:**
  - Parked in a neat parallel row side-by-side facing north towards Central Avenue:
    - Bus 1: `X = -60.0m, Y = -28.0m` (Blue visor band)
    - Bus 2: `X = -56.0m, Y = -28.0m` (Amber / Golden visor band)
    - Bus 3: `X = -52.0m, Y = -28.0m` (Islamic Green visor band)
    - Bus 4: `X = -48.0m, Y = -28.0m` (Purple visor band)
    - Bus 5: `X = -44.0m, Y = -28.0m` (Teal / Turquoise visor band)
- **Minibus Dimensions (1:1 Metric Scale):**
  - Length: `7.4m`
  - Width: `2.3m`
  - Body Height: `2.7m` (Total height with AC roof unit: `2.95m`)
  - Ground Clearance: `0.35m`

---

## 2. Proposed Changes & Tasks

### Task 1: 3D Bus Generator in Blender Master Script
- **File:** `scripts/generate_reunion_venue_master_production.py`
- Add dedicated PBR materials:
  - White automotive gloss body: `mat_bus_body_white`
  - Tinted panoramic window glass: `mat_bus_glass`
  - Black rubber tires & trim: `mat_bus_rubber`
  - Silver wheels/rims: `mat_bus_rim`
  - Green Bangladesh license plate: `mat_bus_plate_green`
  - Front headlight glass & amber reflectors: `mat_bus_headlight`, `mat_bus_amber`
  - 5 authentic visor accent banner materials (Blue, Amber, Green, Purple, Teal).
- Implement modular helper `build_as_sunnah_minibus(name, location, visor_mat, ...)`:
  - Aerodynamic cabin chassis & roof.
  - Flush continuous tinted side windows & front panoramic windscreen.
  - Passenger entry door on left with handrail.
  - Front grille, crystal headlights, fog lights, and Bangladesh green license plate (`ঢাকা মেট্রো-চ`).
  - White elephant-ear side rear-view mirrors.
  - 4 rubber wheels with silver hubcaps and wheel arches.
  - Rooftop AC condenser unit pod and ventilation hatch.
  - Front emblem & side Arabic/Bengali decal strip.
- Implement `build_as_sunnah_bus_depot(location, collection, mats)`:
  - Gravel/paved parking apron base (`24m x 14m x 0.08m`).
  - Individual white parking bay divider lines.
  - 5 concrete wheel stops (`car stops`).
  - Places all 5 buses side-by-side.
- Integrate into collection `c_satellite_landmarks` around line 2230.

### Task 2: Web App Interactive Zone & Radar Mini-Map
- **File:** `web/app.js`
- Add `as_sunnah_buses` into `ZONES`:
  - Category, name in Bengali and English, icon `🚌`, badge, detailed description, coordinates, and dedicated camera viewpoint.
- Update `updateMiniMap()`:
  - Draw bus parking bay apron and 5 miniature bus icons at `X = -52, Z = +28`.
- Update GLB version string to `?v=45`.
- **File:** `web/index.html`
  - Update `app.js?v=45`.

### Task 3: Build & Verification
- Run Blender script with `SKIP_CYCLES_RENDERS=1` to compile and export master GLB to `models/` and `web/models/`.
- Verify using Chrome CDP script:
  - Capture front perspective showing all 5 buses.
  - Capture side-angle showing alignment next to Central Tower.
  - Capture top-down yard view.
  - Verify zero console errors and clean road clearance.
- Create composite verification graphic comparing against user's uploaded images.
