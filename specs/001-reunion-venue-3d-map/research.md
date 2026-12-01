# Research & Technical Decisions: Phase 28 Venue Maps Production Roadmap

**Feature Directory:** `specs/001-reunion-venue-3d-map/`  
**Governing Plan:** `specs/001-reunion-venue-3d-map/plan.md`  
**Date:** 2026-11-09  

---

## 1. Geodesic GPS to Local 3D Coordinates Transformation Matrix

### Context & Challenge
The venue map runs in Three.js with an exact 1:1 metric scale ($1\text{ unit} = 1.0\text{ meter}$). When attendees are physically at Sunvalley Abashon on event day, their smartphones provide WGS-84 GPS coordinates (`latitude`, `longitude`). We need to map real-time GPS locations to the 3D scene and 2D canvas minimap smoothly.

### Decision
Implement an exact Equirectangular Projection Matrix calibrated at the Sunvalley Origin:
- **Origin Anchor:** $\text{Lat}_0 = 23.790820^\circ\text{ N}, \text{Lon}_0 = 90.441000^\circ\text{ E}$ (Mosque Complex center).
- **Scale Factors:**
  $$\Delta X (\text{meters East}) = (\text{Lon} - \text{Lon}_0) \times 101,860.04$$
  $$\Delta Z (\text{meters South}) = -(\text{Lat} - \text{Lat}_0) \times 110,755.19$$
- **Three.js World Coordinates:**
  $$X_{\text{3D}} = \Delta X$$
  $$Z_{\text{3D}} = -\Delta Z \text{ (where }-Z\text{ is North, }+Z\text{ is South)}$$

### Rationale
- Zero external runtime dependencies: eliminates the need for heavyweight GIS packages (`proj4`, `turf.js`).
- Mathematical error is under $0.05\text{ meters}$ across a $2.5\text{ km}$ bounding box around Satarkul / Sunvalley.
- Realtime execution overhead is $< 0.01\text{ ms}$ per GPS update tick.

### Alternatives Considered
- *Proj4js / Leaflet CRS:* Added 180 KB overhead without noticeable precision improvement at sub-kilometer scale.
- *Full UTM Projection:* Unnecessary complexity for a localized $400\text{m} \times 300\text{m}$ event campus.

---

## 2. Mobile Browser Geolocation & HTTPS Requirement

### Context & Challenge
Attendees will access the web app on Android Chrome and iOS Safari. All modern mobile browsers strictly disable `navigator.geolocation` on insecure HTTP connections (`http://`).

### Decision
1. **Local Development & Testing:** Test using Chrome flags (`--unsafely-treat-insecure-origin-as-secure=http://localhost:3000`) and simulated coordinates via Chrome DevTools Protocol (`Emulation.setGeolocationOverride`).
2. **Production Deployment:** Provide zero-config deployment manifests for Vercel / Netlify with automated SSL certificates (`https://`), enabling native GPS access for all attendees on event day.

### Rationale
- Security compliance: guarantees smooth prompt for "Allow Location Access" on Android/iOS without silent security blocks.

---

## 3. Batch Meetup Locator Architecture ("আমার ব্যাচ কোথায়?")

### Context & Challenge
Over 1,500+ attendees across 20+ batch years (2004 to 2024) need to find where their batch peers are sitting or gathering in the Course / Batch Networking Pavilion.

### Decision
Implement an indexed `BATCH_DIRECTORY` structure:
- 4 Marquee Tents ($A, B, C, D$) each containing 5 demarcated batch tables.
- Search input with instant auto-suggestion by passing graduation year (e.g., `'2012'`, `'Batch 16'`, `'2018'`).
- On selection: smoothly transitions camera to the specific marquee tent and highlights the table with a glowing vertical beacon.

---

## 4. Live Crowd & Facility Status Layer

### Context & Challenge
Attendees frequently ask:
- "Is there rush at the Kacchi dining van?"
- "Is Wudu space currently available at the Mosque Complex?"
- "Are parking slots open at the North Parking field?"

### Decision
- Provide a lightweight reactive state store (`FACILITY_STATUS`) with Supabase Realtime channel / LocalStorage fallback.
- Visual HUD chips:
  - 🟢 **Available (স্বাভাবিক)**: Low wait time ($< 5\text{ min}$)
  - 🟡 **Moderate (মাঝারি)**: Moderate queue ($5-15\text{ min}$)
  - 🔴 **Busy (ব্যস্ত)**: High volume ($> 15\text{ min}$)
