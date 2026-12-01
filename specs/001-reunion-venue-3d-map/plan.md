# Implementation Plan: Sunvalley Reunion 3D Interactive Venue Map

**Feature Directory:** `specs/001-reunion-venue-3d-map/`  
**Target:** Combine 3D Mosque Complex + 3D Sports Fields into a unified live interactive web map application.

---

## 1. System Architecture & High-Level Flow

```mermaid
flowchart TD
    subgraph 3D Creation ["🎨 3D Modeling (Blender 4.2 LTS)"]
        M[User: Mosque Complex 3D Model<br/>mosque_complex.glb]
        F[Teammate: Fields & Grounds 3D Model<br/>fields_and_grounds.glb]
    end

    subgraph Assembly ["🧩 3D Scene Integration"]
        C[Shared World Origin & Metric Scale<br/>Scene Assembler]
        M --> C
        F --> C
    end

    subgraph WebEngine ["💻 Web 3D & Map Engine"]
        W[Three.js / React Three Fiber + Leaflet/MapLibre Hybrid]
        C -->|Load Optimized .glb| W
    end

    subgraph LiveEngine ["⚡ Realtime Backend Hub"]
        RT[Supabase / Firebase Realtime / WebSockets]
        Admin[Organizer Live Admin Panel] -->|Push Broadcasts & Status| RT
        RT -->|Realtime Events| W
    end

    subgraph UI ["📱 Mobile-First User Experience"]
        W --> View[Interactive Map & 3D Viewer]
        View --> Controls[Search, Category Chips, Bottom Sheet Drawer]
        View --> LiveHUD[GPS Blue Dot, Happening Now Glow, Flash Ticker]
    end
```

---

## 2. Team Work Division & Asset Handshake (Contract)

To ensure the **Mosque Complex** and the **Fields** seamlessly snap together in the web map without misalignments:

| Component | Responsibility | Deliverable Format | Coordinates / Origin |
|---|---|---|---|
| **Mosque Complex** | **You (Current Scope)** | `mosque_complex.glb` (Optimized, Draco compressed, PBR materials) | Centered at Local Origin (0,0,0) facing North, Ground at Z=0 |
| **Sports Fields (China Field, etc.)** | **Teammate** | `fields_and_grounds.glb` | Shared Metric Scale (1 unit = 1 meter), Turf & Pitch at Z=0 |
| **Assembly & Web App** | **Unified System** | Single composite scene or dynamically loaded separate GLBs | Position offset: Mosque at Block-C, Fields adjoining at East/South |

---

## 3. Technology Stack

- **3D Modeling & Export:** Blender 4.2.3 LTS (Hard-surface modeling, PBR materials, `io_scene_gltf2` export).
- **Web 3D Visualization:** React + Three.js (`@react-three/fiber` & `@react-three/drei`) with OrbitControls, touch gestures (pinch-to-zoom, pan, rotate).
- **Geographic Map Fallback/Hybrid:** Google Maps Platform / Leaflet with satellite tiles for external navigation.
- **Styling & UI:** Tailwind CSS + Lucide Icons + Framer Motion (Glassmorphic Bottom Sheets, responsive drawers).
- **Realtime Sync:** WebSockets / Supabase Realtime for instant zone status changes and announcement push.

---

## 4. Web Application Layout & User Experience

1. **Header / Floating Navigation:**
   - Event Title: "Grand Reunion 2024 - Sunvalley Venue Guide"
   - Live Ticker: Rolling alert for currently active programs.
   - Quick Search: Instant filter for "Mosque", "Cricket Match", "Dining", "Washrooms".
2. **Interactive 3D Viewport (Full Screen):**
   - High-fidelity 3D digital twin of the Mosque Complex and Fields.
   - Interactive POI Markers: Floating 3D pins over the Dome, Stage, Cricket Pitch, Food Pavilion.
   - Click / Tap Interaction: Touching any structure smoothly moves the camera and opens the Bottom Sheet.
3. **Interactive Bottom Sheet Drawer:**
   - **Mosque Complex Card:** Prayer times (Zuhr, Asr), Wudu & Washroom guidelines, Welcome Reception desk.
   - **China Field Card:** Live Sports Schedule, batch-wise team matchups, spectator seating areas.
   - **Madrasatus Sunnah Card:** Memorabilia & storytelling sessions, tea & refreshment corner.
4. **Nearby Services Drawer:**
   - Scraped directory of nearby hotels, emergency pharmacies, and parking facilities.

---

## 5. Step-by-Step Implementation Phases

### Phase 1: Mosque Complex 3D Model Creation (Your Core Task)
- Generate parametric building blockout in Blender matching As-Sunnah Mosque architecture.
- Add central dome, minarets, entrance portico, and prayer hall facade.
- Apply PBR materials (white marble, gold/green dome, stone trim, glass windows).
- Export to `public/models/mosque_complex.glb`.

### Phase 2: Web App Scaffold & 3D Viewer Engine
- Setup Next.js / React project with Tailwind CSS.
- Configure Three.js / Canvas viewer with camera orbit limits, lighting, and shadow settings optimized for mobile GPUs.
- Load `mosque_complex.glb` with interactive hover and click raycasting.

### Phase 3: Integration with Teammate's Fields Model
- Establish positioning coordinates for China Field and adjoining grounds relative to the Mosque.
- Load both models into the unified scene.
- Add boundary roads, trees, walkways, and lighting poles.

### Phase 4: UI Overlays, Categories & Realtime Status
- Implement Floating Category Chips (🕌 Mosque, ⚽ Sports Field, 🍽️ Food, 🚻 Washroom).
- Implement slide-up Bottom Sheet for POI details.
- Add Admin broadcast ticker and "Happening Now" pulse animations.

### Phase 5: Testing, Optimization & Deployment
- Mobile performance audit (target 60 FPS on mid-range Android/iOS devices).
- PWA setup (installable to mobile home screen without app store).
- Deploy to Vercel / Netlify with public live link.

---

## 6. Phase 27 Verified Completion (Drone Video Alignment)
- **Mosjid Complex:** Redesigned into authentic 4-5 story under-construction RCC post-and-beam frame, 40 structural concrete columns, protruding steel rebar starter rods, Bangladeshi red clay brick infill walls with window cutouts, bamboo scaffolding, north entrance stairs, and green banner `"আস-সুন্নাহ মসজিদ কমপ্লেক্স (নামাজের স্থান)"`.
- **As-Sunnah Madrasa:** Redesigned into authentic 2-story U-shaped academic compound with bright blue corrugated pitched tin roofs (`#0284C7`), rooftop photovoltaic solar panel array, courtyard colonnade, and cream masonry.
- **Swadesh Cricket Field:** 120m long grass outfield directly west of Madrasa with regulation 22-yard clay pitch, wickets, crease lines, and scoreboard.
- **China Field Football Arena:** 127m south of Mosque with regulation football turf, goalposts, netting, and indoor sports shed.
- **Universal Naming:** Updated all UI, minimap, modals, search, and audio guides to **"Mosjid Complex"** (`মসজিদ কমপ্লেক্স` / `আস-সুন্নাহ মসজিদ কমপ্লেক্স`).

---

## 7. Phase 28 Implementation Plan: Event-Day Live Navigation & Deployment Readiness

### Goal
Transform the verified 3D Digital Twin into an active, event-day mobile assistant with live GPS geolocation mapping, smart batch meetup finder, live crowd/facility indicators, and HTTPS deployment.

```mermaid
flowchart TD
    subgraph InputLayer ["📡 Real-World Inputs"]
        GPS[Smartphone GPS Sensor<br/>Lat/Lon/Heading]
        Admin[Organizer Dashboard<br/>Queue & Crowd States]
        User[Attendee Input<br/>Batch Year / Landmark Search]
    end

    subgraph CoreEngine ["⚡ Venue Map Engine (Web)"]
        Mat[Geodesic Matrix<br/>WGS84 -> Three.js 1:1 Metric]
        Store[Reactive Facility State<br/>Available / Moderate / Busy]
        BatchIdx[Batch Directory Index<br/>2004 - 2024 Mapping]
    end

    subgraph OutputLayer ["📱 Mobile User Experience"]
        Dot[Live Blue Dot on 3D Map<br/>Real-Time Movement]
        HUD[Crowd Ticker & Alerts]
        Nav[Point-to-Point 3D Ribbon<br/>Turn-by-Turn Guidance]
    end

    GPS --> Mat --> Dot
    Admin --> Store --> HUD
    User --> BatchIdx --> Nav
```

### Key Milestones
1. **M28.1: Geodesic to 3D Coordinate Mapping (`transformGeoToLocal`)**
   - Calibrated mathematical matrix converting real-world GPS coordinates (`23.790820, 90.441000`) to local Three.js coordinates $(X, Z)$.
   - Real-time GPS tracking loop with smoothing and compass heading orientation.
2. **M28.2: Smart Batch Meetup Finder ("আমার ব্যাচ কোথায়?")**
   - Searchable index of 20+ batch years (2004 to 2024) mapped to the 4 marquee tents in the Course/Batch Pavilion.
   - One-tap selection that smoothly flies the camera to the designated tent and highlights the table with a vertical beacon.
3. **M28.3: Live Facility Status & Queue Indicators**
   - Real-time queue volume chips for Dining Van, Mosque Wudu area, and North Parking slots.
4. **M28.4: Google Maps App Deep Linking & Plus Code Direct Navigation**
   - One-click button to open Google Maps turn-by-turn navigation directly targeting the Mosque Complex (`23.790513, 90.460636`) or North Parking (`23.791362, 90.441098`).
5. **M28.5: HTTPS Production Deployment Configuration**
   - Configuration files for Vercel/Netlify with automated SSL so browser geolocation permissions work natively.

---

## 6. Phase 29: Real-World Metric Coordinate Architecture (1:1 Ground Truth Calibration)

### 6.1 Blender vs Three.js Coordinate Transformation Matrix
- **Blender Coordinate Frame:**
  - $+X$: East, $-X$: West
  - $+Y$: North, $-Y$: South
  - $+Z$: Up (Elevation)
- **Three.js WebGL Coordinate Frame:**
  - $X_{\text{three}} = X_{\text{blender}}$
  - $Y_{\text{three}} = Z_{\text{blender}}$ (Up)
  - $Z_{\text{three}} = -Y_{\text{blender}}$

### 6.2 Metric Spatial Mapping Table
| Landmark | Blender Coordinates $(X, Y, Z)$ | WebGL Coordinates $(X, Y, Z)$ | Orientation / Footprint |
| :--- | :--- | :--- | :--- |
| **Swadesh Eidgah & Khelar Math** | $(-125.0, +28.0, 0.0)$ | $(-125.0, 0.1, -28.0)$ | $120\text{m} \times 50\text{m}$ sports outfield |
| **Madrasatus Sunnah Campus** | $(-45.0, +28.0, 0.0)$ | $(-45.0, 9.0, -28.0)$ | $38\text{m} \times 32\text{m}$ U-shaped blue roof |
| **As-Sunnah Mosjid Complex** | $(+25.0, +28.0, 0.0)$ | $(+25.0, 17.0, -28.0)$ | $66\text{m} \times 42\text{m}$ 5-story RCC/brick frame |
| **As-Sunnah Eastern Campus Wing**| $(+85.0, +28.0, 0.0)$ | $(+85.0, 7.0, -28.0)$ | $36\text{m} \times 28\text{m}$ courtyard structure |
| **Central Avenue (40-ft)** | $(0.0, 0.0, 0.0)$ | $(0.0, 0.1, 0.0)$ | $300\text{m} \times 12.2\text{m}$ asphalt corridor |
| **GOLPHAGRIHO Pavilion** | $(-65.0, -32.0, 0.0)$ | $(-65.0, 6.0, +32.0)$ | $38\text{m} \times 30\text{m}$ green turf & clubhouse |
| **Central Angled High-Rise Tower**| $(+5.0, -35.0, 0.0)$ | $(+5.0, 24.0, +35.0)$ | 7-story tower rotated $-28.0^\circ$ |
| **Middle Sector Road** | $(0.0, -60.0, 0.0)$ | $(0.0, 0.1, +60.0)$ | $235\text{m} \times 7.5\text{m}$ asphalt road |
| **Prime Tower Construction** | $(-120.0, -85.0, 0.0)$ | $(-120.0, 16.0, +85.0)$| 6-story RCC frame under construction |
| **South Avenue** | $(0.0, -120.0, 0.0)$ | $(0.0, 0.1, +120.0)$ | $235\text{m} \times 8.0\text{m}$ asphalt road |
| **Rehana Pravin Plot** | $(-115.0, -155.0, 0.0)$ | $(-115.0, 3.0, +155.0)$| $38\text{m} \times 30\text{m}$ demarcated plot |
| **As-Sunnah Central Kitchen** | $(-55.0, -155.0, 0.0)$ | $(-55.0, 6.0, +155.0)$ | $48\text{m} \times 36\text{m}$ catering compound |
| **Chinese Sports Club (China Field)**| $(+45.0, -155.0, 0.0)$ | $(+45.0, 6.0, +155.0)$ | $115\text{m} \times 80\text{m}$ turf & indoor shed |

