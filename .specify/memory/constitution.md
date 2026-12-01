# Project Constitution: Sunvalley Reunion Interactive 3D Venue Map

## 1. Project Governance & Absolute Rules
- **Project Scope:** High-fidelity 3D Digital Twin and Live Venue Navigation System for the Grand Reunion at Sunvalley Abashon.
- **Strict Quality Rule (Winning Against Competitors):** The final product must outperform flat 2D maps by delivering an interactive 3D WebGL experience, 60 FPS mobile optimization, realtime live status updates, and zero-confusion spatial navigation.
- **Spec-Driven Discipline:** Every implementation step must adhere strictly to the specs and plans defined under `.specify/`.

## 2. Destination & Geographical Memory Lock (Exact Real-World Metric Calibration)

```text
================================================================================
GEOGRAPHICAL DESTINATION & METER-ACCURATE SPATIAL COORDINATES
================================================================================
Project:        Sunvalley Abashon (Swadesh Properties Ltd.)
Location:       Block-C, Satarkul, Badda, Dhaka - 1212, Bangladesh
GPS Origin:     Latitude: 23.790820° N | Longitude: 90.441000° E
Geodesic Scale: 1° Lat = 110,755.19m | 1° Lon = 101,860.04m (at Lat 23.79082°)
Blender Scale:  1.0 Blender Unit = Exactly 1.0 Real-World Meter (1:1 Ratio)

METRIC BOUNDS & SPATIAL POSITIONS (Relative to (0,0,0) Mosque Center):
--------------------------------------------------------------------------------
1. [Anchor 1] AS-SUNNAH FOUNDATION MOSQUE COMPLEX:
   - Local Center:      (X: 0.0m, Y: 0.0m, Z: 0.0m)
   - GPS Coordinates:   Lat 23.790820° N, Lon 90.441000° E
   - Metric Footprint:  60.0m (Width, East-West) x 45.0m (Length, North-South)
   - Real-World Area:   2,700 m² (29,063 sqft / ~13.5 Katha)
   - Height Parameters: Prayer Hall = 16.0m | Central Dome Apex = 32.0m | 4 Minarets = 45.0m

2. [Anchor 2] CHINA FIELD / SUNVALLEY SPORTS GROUND:
   - Local Center:      (X: +65.0m, Y: -40.0m, Z: 0.0m) [South-East of Mosque]
   - GPS Coordinates:   Lat 23.790459° N, Lon 90.441638° E
   - Metric Footprint:  115.0m (Width) x 80.0m (Length)
   - Real-World Area:   9,200 m² (99,028 sqft / 2.27 Acres / ~6.86 Bigha)
   - Layout:            Tournament Cricket Pitch (20.12m pitch) + Standard Football Turf

3. [Anchor 3] MADRASATUS SUNNAH CAMPUS BUILDING (Plot-5, Road-4):
   - Local Center:      (X: -45.0m, Y: +10.0m, Z: 0.0m) [West of Mosque]
   - GPS Coordinates:   Lat 23.790910° N, Lon 90.440558° E
   - Metric Footprint:  35.0m x 28.0m (980 m² / 10,549 sqft)
   - Height Parameter:  18.0m (5-story structure)

4. [Anchor 4] NORTH OPEN FIELD / GUEST PARKING ZONE:
   - Local Center:      (X: +10.0m, Y: +60.0m, Z: 0.0m) [North of Mosque]
   - GPS Coordinates:   Lat 23.791362° N, Lon 90.441098° E
   - Metric Footprint:  80.0m x 50.0m (4,000 m² / 43,056 sqft)
   - Capacity:          ~150-200 vehicles with dedicated drop-off aisle

5. [Connecting Road] SUNVALLEY 40-FT MAIN INTERNAL ACCESS ROAD:
   - Local Center:      (X: 0.0m, Y: -25.0m, Z: 0.0m)
   - Metric Dimensions: 220.0m (Length) x 12.2m (Width, 40-ft standard)
   - Surface Area:      2,684 m²
================================================================================
```

## 3. Team Asset Handshake Protocol
- **Metric Scale Standard:** 1 Blender Unit = 1 Real-World Meter (1.0m scale).
- **World Orientation:** Z-Up, Y-Forward (North), X-Right (East).
- **User Deliverable:** `mosque_complex.glb` (Mosque architecture, dome, minarets, courtyard).
- **Teammate Deliverable:** `fields_and_grounds.glb` (China Field, pitch, spectator area, fences).
- **Integration Rule:** Both models share origin offsets so they snap together in the WebGL scene without manual vertex repositioning.

## 4. Performance & Mobile Standards
- Target: 60 FPS on mobile web browsers (Android Chrome, iOS Safari).
- Geometry Budget: Maximum 100k - 150k triangles for the combined venue scene.
- Textures: 1k/2k PBR compressed WebP/KTX2 textures; Draco mesh compression enabled.
- PWA Compliant: Fully responsive, offline cached fallback, installable home-screen app.
