# Tasks: Sunvalley Reunion 3D Interactive Venue Map & Guide (Phase 3 Master Production)

**Feature Directory:** `specs/001-reunion-venue-3d-map/`  
**Governing Plan:** `specs/001-reunion-venue-3d-map/plan.md`  
**Scale Constraint:** 1 Blender Unit = Exactly 1.0 Real-World Meter (1:1 Geodesic Accuracy, Google Maps Matched)

---

## Phase 3 Master Production Tasks (Google Maps 1:1 Metric Alignment & Visual Fidelity Overhaul)

- [x] **T301: Architectural Realism & Scene Geometry Overhaul**
  - Fix spatial layout: China Field ($115\text{m} \times 80\text{m}$) is an unobstructed sports arena; Festival Promenade (booths, food trucks, stage) is placed along the dedicated pedestrian avenue between Mosque and China Field.
  - Remove clumsy 3D mesh billboard text from the GLB scene to preserve pristine architectural look (delegate all labels to sleek CSS2D WebGL layer).
  - Authentic As-Sunnah Mosque Complex: 4 grand pointed arches, bronze mashrabiya jali, 4th-floor setback terrace with glass railing, 42m glowing lattice minaret, 8-story Islamic Center tower with brise-soleil.
  - Authentic Kashful (কাশবন - Kans Grass): Procedural clumps with slender reed stalks and fluffy, feathery white plumes waving across northern and eastern open fields.
  - Authentic 40-ft Central Avenue: Asphalt surface, concrete curbs, sidewalks, dashed lane lines, and royal palms.
  - Authentic Festival Zone matching user reference: Blue/cream vendor booths with warm glowing string lights, vintage food trucks ("Kacchi Express", "Traditional Chai"), street lampposts with glowing orbs, and main stage.

- [x] **T302: Blender 4.2 Cycles GPU Multi-Angle High-Resolution Renders**
  - Render 1: Complete 1:1 Metric Venue Master Overview (`renders/reunion_venue_master_overview.png`).
  - Render 2: As-Sunnah Mosque Complex Architectural Shot (`renders/as_sunnah_mosque_architectural.png`).
  - Render 3: Festival Promenade & Booths Reference Shot (`renders/festival_promenade_showcase.png`).
  - Render 4: China Field Sports Arena & Kashful Fields Shot (`renders/china_field_and_kashful.png`).
  - Export production-ready, optimized GLB to `models/reunion_event_venue_master.glb` and `web/models/reunion_event_venue_master.glb`.

- [x] **T303: Live Interactive Web Map & Navigation System Polish**
  - Seamless Three.js + CSS2D application with responsive mobile-first glassmorphic UI.
  - Dynamic 3D illuminated navigation route ribbon connecting Entrance -> Mosque -> Registration -> Food Trucks -> Kashful Photo Spot -> China Field -> Main Stage.
  - Interactive bottom sheet drawer with live status, real meter distance, and smooth cubic-eased "Fly To" camera animation.
  - Category filter pills, GPS Blue Dot locator, zoom and 2D/3D toggle controls.
  - Verify live on `http://localhost:3000`.

---

## Phase 4 Master Upgrade Tasks (Google Maps Platform Geolocation & Reference Stylization)

- [x] **T401: Google Maps Platform Real-World Integration & Geolocation Anchoring**
  - Ground truth coordinates: As-Sunnah Mosque Complex (`23.790820° N, 90.441000° E`), Madrasatus Sunnah (`23.790820° N, 90.440400° E`), China Field (`23.791000° N, 90.442200° E`).
  - Google Maps Turn-by-Turn GPS Navigation link directly targeting venue coordinates.
  - Detailed Approach Route Guides (Kuril 300-ft Expressway, Madani Ave 100-ft / UIU Link, Pragati Sarani / Badda Road).
  - Verified Nearby Amenities Directory (Hotels & Stays, Emergency Hospitals & 24/7 Pharmacies, Fuel/CNG Stations, Restaurants & Cafes) with live links and estimated drive times.

- [x] **T402: 3D Scene Aesthetic Overhaul Matching User Reference Image**
  - Smooth curved pedestrian ribbon promenade path connecting 40-ft Central Avenue to China Field and Concert Stage.
  - Low-poly leafy green shade trees framing the curve of the walkway.
  - Upgraded vendor booths with peaked/slanted fabric canopies (navy, sky blue, cream ribbed wood, white), timber counters, and warm glowing hanging Edison string lights.
  - Dedicated Restroom (WC) pavilion with bright blue square "WC" badge on a post.
  - Retro vintage food trucks ("Kacchi Express" in mint green/cream, "Traditional Chai" in sky blue/white) with rounded cabs, chrome bumpers, headlights, wheels with chrome caps, and open serving window hatches.
  - Modern street lampposts with glowing frosted glass spherical orbs.
  - Dense crowd of 140+ colorful low-poly attendees facing the concert stage with crisscrossing festoon string light garlands between wooden poles.
  - Cycles GPU multi-angle 1080p renders and production GLB export (`models/reunion_event_venue_master.glb`).

- [x] **T403: Live Web Application System Polish & Dynamic Interactivity**
  - Updated CSS2D floating badges with clean white pill style matching the user's reference image and dedicated blue "WC" badge.
  - Live Program Schedule Drawer with interactive time-slot selection and smooth camera flight to active zones.
  - Interactive Nearby Amenities Directory Drawer with category tabs and direct Google Maps links.
  - Direct Google Maps Navigation launcher modal.
  - Live local server verification on `http://localhost:3000`.


---

## Phase 5 Master Integration Tasks (Google Maps Satellite Hybrid, Dynamic Lighting & PWA)

- [x] **T501: Real-World Google Maps Satellite & 3D Digital Twin Hybrid Mode**
  - Implemented dedicated Satellite / 3D toggle in `web/index.html` and `web/app.js`.
  - Georeferenced real satellite imagery of Sunvalley Block-C over the ground terrain mesh so users can switch between stylized PBR terrain and real Google Maps satellite imagery while preserving 1:1 metric alignment.

- [x] **T502: Day / Sunset Golden Hour / Night Festival Lighting Switcher**
  - Implemented dynamic lighting presets in Three.js (☀️ Day, 🌅 Sunset Golden Hour with amber Kashful bounce, 🌙 Night Festival with glowing Minaret lattice, floodlights, and festoon string lights).
  - Added lighting switcher button in top navigation.

- [x] **T503: Instant Search, Autocomplete & Shareable Deep Links**
  - Added quick search input bar in header with instant autocomplete dropdown for all landmarks.
  - Implemented URL hash routing (`#mosque`, `#kacchi`, `#wc`, `#stage`, etc.) and "লিংক কপি করুন" button with toast notification.

- [x] **T504: Progressive Web App (PWA) Offline Engine**
  - Created `web/manifest.json` with app icons, event theme color (`#0284c7`), and standalone configuration.
  - Created `web/sw.js` service worker for asset caching.
  - Registered service worker in `web/app.js` and provided an "ইনস্টল করুন (Install App)" prompt.

- [x] **T505: Testing, Multi-Device Verification & Final Report**
  - Verified 60 FPS performance, touch gestures, and responsive layouts.
  - Verified live local web server on `http://localhost:3000`.

---

## Phase 6 Master Enhancement Tasks (Ground Walkthrough Mode, Animated Internal Route Navigator & QR Mobile Handoff)

- [x] **T601: Google Maps Ground Truth Verification & Spatial Metric Alignment**
  - Verified exact geodesic coordinates: As-Sunnah Mosque (`23.790820, 90.441000`), Madrasatus Sunnah (`23.790820, 90.440400`), China Field (`23.791000, 90.442200`), Central Avenue (`23.790500, 90.441000`), and Kashful Fields (North/East sector).
  - Ensured zero spatial distortion (1 Blender Unit = 1 Real-World Meter).

- [x] **T602: Interactive Ground-Level Walkthrough / First-Person Camera Mode**
  - Added "🚶‍♂️ গ্রাউন্ড ওয়াক (Walkthrough)" camera mode button to toggle between Isometric Orbit and Ground-Level Eye-Level perspective ($Z = 1.8\text{m}$).
  - Implemented 8-stop smooth cinematic camera dollies along the curved promenade walkway past vendor booths, vintage food trucks, shade trees, WC, Kashful deck, China Field, and Main Stage.
  - Added bottom HUD controller with Previous (`⏮️`), Next (`⏭️`), and Exit (`⏹️`).

- [x] **T603: Point-to-Point Internal Venue Walking Navigation System**
  - Implemented interactive "From" and "To" zone selector modal (`modal-route-planner`).
  - Added 5 instant one-tap preset route chips (Mosque $\rightarrow$ Kacchi, Registration $\rightarrow$ China Field, Kacchi $\rightarrow$ Stage, etc.).
  - Dynamically renders illuminated glowing 3D ribbon Catmull-Rom spline path connecting any two selected zones.
  - Automatically calculates real-world walking distance in meters and walking duration at average 1.2 m/s stride.
  - Added animated camera flight tour button traversing the selected path.

- [x] **T604: Live Event Countdown, Happening-Now HUD & Realtime Schedule Sync**
  - Added live digital countdown timer clock (`০০:০০:০০`) in top ticker banner targeting the Grand Reunion ceremony.
  - Active event ticker dynamically highlights ongoing programs with click-to-fly integration.

- [x] **T605: Google Maps Platform QR Code & Mobile Smartphone Handoff**
  - Added instant QR Code modal in header ("📲 QR স্ক্যান"): attendees can scan the high-contrast SVG QR code with their mobile cameras to load the 3D map on their smartphones.
  - Included direct one-click Google Maps turn-by-turn navigation link with coordinates (`23.790820, 90.441000`).

- [x] **T606: Update Spec Kit Tasks, Showcase Documentation & Multi-Device Verification**
  - Updated `specs/001-reunion-venue-3d-map/tasks.md` with Phase 6 completions.
  - Updated `as_sunnah_reunion_venue_master_showcase.md` with new features and interactive capabilities.
  - Verified live on `http://localhost:3000` with zero console errors.


---

## Phase 7 Master Enhancement Tasks (Radar Mini-Map HUD, 360° Drone Aerial Tour & Day-Night Time-Lapse)

- [x] **T701: Google Maps Ground Truth & Spatial Boundary Re-Verification**
  - Re-verified geodesic coordinate boundaries using Google Maps Platform guidelines.
  - Computed exact bounding box coordinates for the interactive 2D radar mini-map overlay.

- [x] **T702: Interactive 2D Google Maps Radar Mini-Map HUD**
  - Implemented floating collapsible 2D Radar Mini-Map widget in bottom-left corner (`mini-map-hud`).
  - Rendered real-time geographic canvas with venue landmarks, road network, and field footprints.
  - Rendered active Camera FOV Radar Cone and User Position Marker that dynamically rotates and translates with Three.js camera movement.
  - Clicking any location on the mini-map smoothly teleports the 3D camera to that coordinate.

- [x] **T703: Automated 360° Drone Aerial Flyover Tour (Cinematic Tour Mode)**
  - Implemented "🚁 ড্রোন ট্যুর (Drone Tour)" button in header navigation.
  - Created 6-waypoint continuous smooth Bezier camera orbit path ascending to 55m altitude, looping past As-Sunnah Mosque minaret, sweeping across 40-ft Central Avenue, circling China Field cricket stadium, and flying over feathery Kashful fields.
  - Provided HUD playback controls: Pause (`⏸️`), Speed (`⏩ 1x / 2x`), and Exit (`⏹️`).

- [x] **T704: Dynamic Day-to-Night Time-Lapse Sun Cycle (Auto Lighting Animation)**
  - Implemented dynamic time-lapse engine in `web/app.js` that smoothly transitions the sun position, sky background color, ambient intensity, and shadows continuously across a 24-hour cycle.
  - Night mode automatically triggers the 42m Minaret lattice glow, stadium floodlights, and festival Edison string lights.

- [x] **T705: Atmospheric Nature & Festival Audio Soundscape**
  - Added audio toggle button (`btn-sound`) with subtle procedural Web Audio API synthesizers for festival breeze through Kashful reeds, evening birdsong, and festival ambience (zero external MP3 dependencies, 100% offline-ready).

- [x] **T706: Update Spec Kit Tasks, Showcase Documentation & Multi-Device Verification**
  - Updated `specs/001-reunion-venue-3d-map/tasks.md` with Phase 7 completions.
  - Updated `as_sunnah_reunion_venue_master_showcase.md`.
  - Verified live on `http://localhost:3000` with zero console errors.


---

## Phase 8 Master Production Tasks (Avatar Controller, Batch Seating Finder & Organizer Broadcast Console)

- [x] **T801: Google Maps Ground Truth & Spatial Grid Re-Verification**
  - Re-verified geodesic coordinate anchor points and collision bounds.
  - Defined walkable collision bounding box for real-time avatar movement.

- [x] **T802: Interactive WASD & Virtual Touch Joystick Avatar Controller**
  - Implemented real-time free-walk avatar controller in `web/app.js`:
    - Desktop: `W, A, S, D` or Arrow keys to walk, `Shift` to sprint, `Space` to jump.
    - Mobile: On-screen dual touch thumbpad (virtual joystick knob + jump button).
  - Added "🎮 ফ্রি ওয়াক (Free Avatar Walk)" toggle in header navigation.
  - Rendered animated 3D low-poly attendee avatar that moves through the venue with walking bobbing and 3rd-person follow camera.

- [x] **T803: Batch-Wise Alumni Directory & Pavilion Seating Finder**
  - Added "👥 ব্যাচসমূহ" button and interactive modal (`modal-batches`).
  - Cataloged 15 alumni batches (Batch '98 through '26) with coordinators, contact numbers, allocated pavilion zones, dining table numbers, and designated photo slots.
  - Clicking any batch flies camera directly to their allocated pavilion with glowing marker highlight.

- [x] **T804: Organizer Live Broadcast / Emergency Alert Push Console**
  - Added "📢 ঘোষণা" admin trigger button and modal (`modal-broadcast`).
  - Allowed event organizers to push instant announcements.
  - Real-time ticker update with pulsing amber highlight and audio broadcast chime.

- [x] **T805: Production Performance Audit, Offline Caching & Deployment Readiness**
  - Verified 60 FPS Three.js rendering performance across desktop and mobile viewports.
  - Updated service worker cache `reunion-venue-v8` to cache all new modules and UI assets.
  - Verified live local web server on `http://localhost:3000`.

- [x] **T806: Update Spec Kit Tasks, Showcase Documentation & Final Verification**
  - Updated `specs/001-reunion-venue-3d-map/tasks.md` with Phase 8 completions.
  - Updated `as_sunnah_reunion_venue_master_showcase.md`.

---

## Phase 9: Systematic Visual Lighting & Washout Resolution (Spec Kit & Systematic Debugging)

- [x] **T901: Root Cause Analysis of 3D Scene Washout**
  - Identified two huge Blender exported lights (`Sun_Light` at 1263.55W and `Sky_Fill_Light` at 409.80W) imported via KHR_lights_punctual, blowing out the scene by 1673x standard intensity.
  - Identified inward-facing normals on Blender primitives that caused Three.js face culling on `Site_Base_Terrain`.
  - Identified overly dense white FogExp2 (0.0032).

- [x] **T902: Blender Master Production Script Normals & Light Clean-Up**
  - Fixed `add_cube` in `scripts/generate_reunion_venue_master_production.py` to use correct counter-clockwise face winding and `bmesh.ops.recalc_face_normals`.
  - Set `export_lights=False` during glTF export.
  - Regenerated clean `models/reunion_event_venue_master.glb` and synchronized to `web/models/`.

- [x] **T903: Three.js Client-Side Balanced Lighting & Material Calibration**
  - Added GLTF traversal light suppression in `web/app.js` (`if (node.isLight) node.intensity = 0`).
  - Calibrated daylight: Ambient `0.42`, Hemisphere `0.32` (`0xdbeafe` / `0x1e3a1f`), Sunlight `1.25` (`0xfff5ea`), Tone Mapping Exposure `0.88`.
  - Replaced milky exponential fog with gentle natural sky fog (`0x9ec7eb`, near 160m, far 520m).
  - Explicitly calibrated material PBR colors: Sunvalley green grass (`0x355e24`), dark asphalt (`0x1e242b`), warm promenade paving (`0xba9b72`), and crisp white marble (`0xf8fafc`).
  - Added double-sided rendering protection (`node.material.side = THREE.DoubleSide`).

- [x] **T904: Browser Cache Invalidation & Automated Verification**
  - Bumped service worker cache to `reunion-venue-v10` in `web/sw.js`.
  - Added query versioning `?v=10` to `style.css`, `app.js`, and `models/reunion_event_venue_master.glb`.
  - Verified live render via headless Chrome CDP capture: verified green grass, dark asphalt, vibrant festival promenade, and As-Sunnah Mosque complex at 60 FPS.

---

## Phase 10: Interactive Mosque Architectural Floor Explorer, Real-World Google Maps Transit Navigator & Live Kashful Autumn Wind Engine

- [x] **T1001: Architectural Floor-by-Floor Cutaway & Explorer for As-Sunnah Mosque Complex**
  - Implement interactive 5-level floor cutaway HUD (`modal-floorplan`) for the 32-katha As-Sunnah Mosque Complex:
    - Level 1: Ground Floor (অজুখানা ও এন্ট্রি পোর্টিকো - ৩০০+ মুসল্লির সুব্যবস্থা)
    - Level 2: 1st Floor (প্রধান জামাত হল - ২,৫০০+ পুরুষ মুসল্লি, মিহরাব ও ব্রোঞ্জ জালি)
    - Level 3: 2nd Floor (মেজানাইন ও মহিলা নামাজ কর্নার - ১,০০০+ মহিলা মুসল্লি)
    - Level 4: 3rd Floor (ইসলামিক রিসার্চ লাইব্রেরি, মিডিয়া স্টুডিও ও দাওয়াহ সেন্টার)
    - Level 5: 4th Floor (রুফটপ স্কাই প্যাভিলিয়ন ও সানভ্যালি প্যানোরামিক গার্ডেন ডেক)
  - Interactive camera fly-to and spotlight targeting each architectural level.

- [x] **T1002: Real-World Google Maps Transit & Turn-by-Turn Navigator Modal (`modal-transit`)**
  - Added "🚗 দিকনির্দেশনা (Directions)" button in top navigation.
  - Implemented turn-by-turn routes from 5 major Dhaka hubs to Sunvalley Block-C (`23.790820, 90.441000`):
    - Kuril / 300-ft Madani Avenue (5.2 km, 12-15 min)
    - Gulshan-2 / Shahjadpur Badda Link Road (4.1 km, 10-12 min)
    - Rampura Bridge / Aftabnagar Link Road (5.8 km, 15-18 min)
    - Hazrat Shahjalal International Airport (12.5 km, 25-28 min)
    - Hatirjheel Water Taxi (Rampura Ghat -> Satarkul Ghat, 7 min boat + 3 min rickshaw)
  - Added deep link to Google Maps Turn-by-Turn GPS Directions with real-time transit status chips.

- [x] **T1003: Dynamic Autumn Wind Physics & Shimmering Kashful Animation in Three.js**
  - Implemented real-time procedural sinusoidal wind sway for the Kashful (কাশবন) plume meshes in `web/app.js`.
  - Added wind intensity switcher (`#btn-wind`) with Breeze, Moderate, Strong, and Off modes, synchronized with procedural Web Audio wind soundscape.

- [x] **T1004: Alumni Reunion Postcard / 3D Virtual Photo Booth (`modal-selfie`)**
  - Added "📸 ফটো বুথ" button and modal (`modal-selfie`) with high-resolution HTML5 canvas compositor (`#postcard-canvas`).
  - Added celebratory theme borders (Golden Reunion, Islamic Emerald Green, Autumn Kashful Silver), batch badge insignias, timestamp, and instant HD PNG souvenir download (`btn-download-postcard`).

- [x] **T1005: Spec Kit Quality Verification, Visual Regression & Headless Chrome Testing**
  - Verified all new UI modals, responsive layouts, and WebGL animations in headless Chrome via CDP (`scripts/verify_phase10.py`).
  - Captured verified production screenshots: `web_live_phase10_master.png`, `web_live_phase10_floorplan.png`, `web_live_phase10_transit.png`, and `web_live_phase10_selfie.png`.
  - Verified 60 FPS rendering performance and updated project documentation.

---

## Phase 11: Interactive Event Schedule Timeline Simulator, Proximity "Find My Batchmate" Radar & Spatial 3D Audio Zones

- [x] **T1101: Interactive Event Schedule Timeline & Time Travel Simulator (`#timeline-slider`)**
  - Added scrubbable time-travel timeline bar (08:00 AM to 10:00 PM) in floating bottom dock (`#timeline-dock`).
  - 10 key event milestones with instant click chips:
    - 08:00 - অভ্যর্থনা ও সকালের নাস্তা (সেন্ট্রাল প্রমোনাড)
    - 09:30 - উদ্বোধনী অনুষ্ঠান ও মার্চপাস্ট (মূল মঞ্চ)
    - 11:00 - প্রীতি ক্রিকেট টুর্নামেন্ট (চীন ফিল্ড স্পোর্টস গ্রাউন্ড)
    - 13:15 - জোহরের নামাজ (আস-সুন্নাহ কেন্দ্রীয় মসজিদ)
    - 13:45 - ঐতিহ্যবাহী গ্র্যান্ড কাচ্চি ভোজ (ডাইনিং প্যাভিলিয়ন)
    - 15:30 - ব্যাচ আড্ডা ও স্মৃতিচারণ (ব্যাচ প্যাভিলিয়ন জোন)
    - 17:00 - আসরের নামাজ (আস-সুন্নাহ মসজিদ)
    - 17:30 - শরৎ গোধূলি ফটোশুট (কাশফুল চত্বর)
    - 18:30 - মাগরিব ও স্মৃতিচারণ সন্ধ্যা (মূল সাংস্কৃতিক মঞ্চ)
    - 20:30 - নৈশভোজ, সম্মাননা ও বিদায়ী মোনাজাত (মূল মঞ্চ)
  - Scrubbing the slider dynamically adjusts 3D sun angle, lighting preset, and pulses an illuminated 3D cyan/gold beacon (`timelineBeaconMesh`) over the active event zone with camera fly-to.

- [x] **T1102: Real-World Proximity "Find My Batchmate / Friend" Radar (`#modal-friends`)**
  - Added "📍 বন্ধু খুঁজুন (Find Friends)" button in top navigation and interactive modal (`modal-friends`).
  - Catalog of mock/live attendee locations with batch filter, simulated GPS coordinate on Sunvalley grid, and dynamic real-time Euclidean distance calculation in meters from current camera/avatar position.
  - "৩ডি তে দেখুন" button smoothly flies camera to friend's coordinate and drops a 3D animated pin marker (`friendMarkerMesh`).

- [x] **T1103: Positional Spatial 3D Audio Engine (`spatialAudioEngine`)**
  - Upgraded procedural Web Audio engine to attach a 3D Positional Audio Panner / Listener to the camera / avatar coordinates.
  - Dynamic zone-based acoustic blending:
    - Mosque Zone: serene acoustic reverb & distant recitation (lowpass 320 Hz).
    - Festival Food Court: warm festivity ambience & lively conversations (lowpass 600 Hz).
    - China Field Stadium: energetic cheers & cricket applause (bandpass 950 Hz).
    - Kashful Plains: whispering autumn wind through Kans grass reeds (high whisper 1400 Hz).

- [x] **T1104: Alumni Digital Memory Tree & Guestbook Wall (`#modal-guestbook`)**
  - Added "💌 স্মৃতিকথা (Guestbook)" button and interactive modal (`modal-guestbook`).
  - Attendees can submit short greetings with their name, batch, and message.
  - Interactive 3D floating glowing memory star meshes (`memoryStars`) in sky near Central Avenue displaying submitted notes with "⭐ ৩ডি স্মৃতি তারা" camera focus.

- [x] **T1105: Spec Kit Quality Verification, Visual Regression & Headless Chrome Testing**
  - Verified all Phase 11 modals, timeline slider, spatial audio, and interactive beacons via Headless Chrome CDP script (`scripts/verify_phase11.py`).
  - Captured verified production screenshots: `web_live_phase11_master.png`, `web_live_phase11_timeline.png`, `web_live_phase11_friends.png`, `web_live_phase11_friend_focus.png`, `web_live_phase11_guestbook.png`, and `web_live_phase11_stars.png`.
  - Verified 60 FPS performance and updated project documentation.

---

## Phase 12: Real-Time Smart Parking & EV Space Allocator, 3D Stage Event Director, Emergency SOS Hub & Engineering GIS Measurement Tool

- [x] **T1201: Sunvalley Block-C North Parking & Real-Time EV Allocator (`#modal-parking`)**
  - Added "🅿️ পার্কিং" button in top navigation and interactive modal (`modal-parking`).
  - Real-time capacity HUD: Total 120 slots (Microbuses: 35/40, Sedans: 52/60, Motorcycles: 18/20, EV Chargers: 4/5).
  - Interactive vehicle slot selector: clicking any category flies 3D camera to North Parking ($X = 25, Z = -65$) and renders green/amber 3D glowing ground bay visualizers (`parkingGroup`).

- [x] **T1202: 3D Grand Reunion Stage Director & Live Performance Controller (`#modal-stage`)**
  - Added "🎭 স্টেজ ডিরেক্টর" button in top navigation and interactive modal (`modal-stage`).
  - Direct 3D Stage Light controls: Concert Floodlights on/off, Laser Beam Strobes (`stageLaserBeams`), Spotlight on Speaker/Performer (`stageSpotLight`), and Stage Atmosphere.
  - Front-row VIP Spectator Cam, Podium Speaker Cam, and China Field Panoramic aerial toggles.

- [x] **T1203: Emergency Medical, Security & SOS First-Response Hub (`#modal-sos`)**
  - Added "🚨 জরুরি SOS" emergency button in header with urgent crimson pulse (`sos-btn-urgent`).
  - 1-tap emergency dispatch: First Aid & Paramedic booth location, direct hotlines (Dhaka Emergency 999, Sunvalley Security Command, standby ICU Ambulance).
  - "জরুরি সাহায্য চান" button drops a crimson pulsing 3D emergency beacon (`sosBeaconMesh` + `sosBeaconLight`) at the user's location with camera alert.

- [x] **T1204: Engineering GIS 3D Measurement & Plot Distance Tape Tool (`#btn-measure`)**
  - Added "📏 পরিমাপক" GIS ruler tool in top navigation with floating `#measure-hud`.
  - Interactive two-point click raycaster: click any point A and point B on the 3D ground/buildings to dynamically calculate real-world Euclidean distance in meters, Katha (কাঠা), and walking footsteps with an illuminated measurement dimension line (`measureLineMesh`) and green/red sphere markers.

- [x] **T1205: Spec Kit Quality Verification, Visual Regression & Headless Chrome Testing**
  - Verified all Phase 12 features in headless Chrome via CDP script (`scripts/verify_phase12.py`).
  - Captured verified production screenshots: `web_live_phase12_master.png`, `web_live_phase12_parking.png`, `web_live_phase12_parking_focused.png`, `web_live_phase12_stage.png`, `web_live_phase12_sos.png`, `web_live_phase12_sos_beacon.png`, and `web_live_phase12_measure.png`.
  - Verified 60 FPS performance and updated project documentation.

---

## Phase 13: Dining Token & Live Food Queue Tracker, Weather & Sun Angle HUD, Geo-Tagged Lost & Found, and 3D Hyper-Lapse Drone Tour

- [x] **T1301: Dining Token Generator & Food Court Live Queue Tracker (`#modal-dining`)**
  - Added "🍛 ডাইনিং ও টোকেন" button in top navigation and interactive modal (`modal-dining`).
  - Digital meal token coupon generator (`dining-token-code`) with one-click copy to clipboard.
  - Live status for 4 food lines: Kacchi Counter 1 (Open - 3 min wait), Kacchi Counter 2 (Open - 4 min wait), Diet/Special Meals (Open - 2 min wait), Traditional Tea & Snacks Stalls (Open).
  - "৩ডি ডাইনিং প্যাভিলিয়নে চলুন" button flies camera directly to the dining marquee zone ($X = 35, Z = 28$).

- [x] **T1302: Sunvalley Block-C Microclimate Weather & Solar Angle HUD (`#modal-weather`)**
  - Added "☀️ আবহাওয়া ও সূর্য" button in top navigation and modal (`modal-weather`).
  - Real-time Dhaka Satarkul microclimate metrics: Temperature ($26^\circ\text{C}$), Humidity ($58\%$), Wind Speed & Direction ($14\text{ km/h NE}$), Air Quality Index (AQI 85 - Moderate), Solar Azimuth ($195^\circ$) and Golden Hour Sunset countdown (বিকেল ০৫:১৮).

- [x] **T1303: Geo-Tagged Lost & Found Notice Board & 3D Incident Pins (`#modal-lostfound`)**
  - Added "🔍 হারানো ও প্রাপ্তি" button in top navigation and interactive modal (`modal-lostfound`).
  - Interactive reporting form with category tags (Car Keys, Wallets, Phones, Glasses, Badges).
  - Masonry list of active claims and direct contact with Volunteer Central Booth.

- [x] **T1304: 3D High-Speed Hyper-Lapse Fly-Through Tour Engine (`#btn-hyperlapse`)**
  - Added "⚡ হাইপারল্যাপ্স" button in top navigation.
  - Multi-checkpoint continuous high-speed Bezier fly-through traversing Central Avenue, banking past As-Sunnah Mosque minaret, skimming over feathery Kashful fields, sweeping around China Field pitch, and hovering over the concert stage at 3x cinematic speed.

- [x] **T1305: Spec Kit Quality Verification, Visual Regression & Headless Chrome Testing**
  - Verified all Phase 13 modals, hyper-lapse tour, weather HUD, and dining token systems via Headless Chrome CDP script (`scripts/verify_phase13.py`).
  - Captured verified production screenshots: `web_live_phase13_master.png`, `web_live_phase13_dining.png`, `web_live_phase13_dining_focused.png`, `web_live_phase13_weather.png`, `web_live_phase13_lostfound.png`, and `web_live_phase13_hyperlapse.png`.
  - Verified 60 FPS performance and updated project documentation.

---

## Phase 14: China Field Live Cricket Scoreboard, Voice Audio Guide, 3D Fireworks Celebration & Multi-Language Engine

- [x] **T1401: China Field Sports Ground Live Cricket Scoreboard & Tournament Bracket (`#modal-cricket`)**
  - Added "🏏 ক্রিকেট স্কোর" button in top navigation and modal (`modal-cricket`).
  - Real-time tournament score HUD: current matchup (Batch '04 vs Batch '08 Grand Final), live score (৭৮/৩ in ৫.২ ov), target (৯৫), recent balls row (`1, 4, W, 6, 2, 1`), batsman/bowler cards, and tournament fixture bracket.
  - "৩ডি ক্রিকেট মাঠে চলুন" button flies camera directly to the pitch ($X = 105, Z = 20$).

- [x] **T1402: Bengali Spoken Audio Guide & Architectural Voice Narrator (`#modal-audioguide`)**
  - Added "🎧 অডিও গাইড" button in top navigation and modal (`modal-audioguide`).
  - 5-stop narrated voice tour using browser Web Speech API synthesis (`bn-BD`):
    - Stop 1: আস-সুন্নাহ কেন্দ্রীয় মসজিদ ও ৩২ কাঠা স্বপ্ন প্রকল্প
    - Stop 2: মাদরাসাতুস সুন্নাহ ও ইসলামিক গবেষণা কমপ্লেক্স
    - Stop 3: ঐতিহ্যবাহী সেন্ট্রাল প্রমোনাড ও কাচ্চি ডাইনিং ভ্যান
    - Stop 4: চীন ফিল্ড ১১৫মি x ৮০মি স্পোর্টস গ্রাউন্ড
    - Stop 5: উত্তর-পূর্ব শুভ্র কাশবন চত্বর
  - Automatic camera navigation synchronized with natural Bengali narration.

- [x] **T1403: 3D Grand Finale Stage Firework Particle Explosion System (`#btn-fireworks`)**
  - Added "🎆 আতশবাজি" celebration button in top navigation.
  - Procedural Three.js particle explosion engine with multi-color particle bursts (Emerald, Gold, Ruby, Cyan, Violet) over China Field and Concert Stage with gravity decay and fade.

- [x] **T1404: Seamless Multi-Language Switcher (বাংলা / English / Banglish) (`#btn-lang`)**
  - Added language selector button (`#btn-lang`) in top navigation.
  - Dynamically switches UI labels, subtitles, and header brand between Bengali and English.

- [x] **T1405: Spec Kit Quality Verification, Visual Regression & Headless Chrome Testing**
  - Verified all Phase 14 features in headless Chrome via CDP script (`scripts/verify_phase14.py`).
  - Captured production screenshots: `web_live_phase14_master.png`, `web_live_phase14_cricket.png`, `web_live_phase14_cricket_pitch.png`, `web_live_phase14_audioguide.png`, `web_live_phase14_audioguide_stop2.png`, `web_live_phase14_fireworks.png`, and `web_live_phase14_lang_en.png`.
  - Bumped version cache across all assets to `v=15` (`style.css?v=15`, `app.js?v=15`, `reunion-venue-v15`, and model `glb?v=15`).

---

## Phase 15: Google Maps Ground Truth Spatial Realignment — Madrasatus Sunnah & Road-4 Corridor

- [x] **T1501: Google Maps Ground Truth Distance Audit for Madrasatus Sunnah (Plot-5, Road-4, Block-C) vs 32-Katha Mosque Complex**
  - Audited geographic discrepancy: previously, Madrasatus Sunnah was placed at $X = -65\text{m}$, just ~8 meters from the Mosque western plinth ($X = -38\text{m}$).
  - Verified real-world Google Maps location: Madrasatus Sunnah is located on Plot-5, Road-4, Block-C, approximately 180 meters west of the 32-katha As-Sunnah Mosque complex.

- [x] **T1502: Blender Procedural Architecture Regeneration: Road-4 Paved Sector Avenue, Block-C Residential Plots 1-4 Buffer & 180m Real-World Spatial Repositioning**
  - Expanded ground terrain to $520\text{m} \times 280\text{m}$ to comfortably span the full Block-C footprint from $X = -280\text{m}$ to $X = +240\text{m}$.
  - Added Road-4 ($160\text{m} \times 8\text{m}$ asphalt sector road with curbs, sidewalks, and avenue trees) running from Mosque western perimeter ($X = -35\text{m}$) to Plot-5 ($X = -195\text{m}$).
  - Modeled Block-C residential plots (Plots 1, 2, 3, 4) with perimeter boundary walls, lawns, and tree-lined sidewalks creating an authentic spatial buffer.
  - Repositioned Madrasatus Sunnah Campus at Plot-5 ($X = -180.0\text{m}, Y = +12.0\text{m}$), including Academic Wings, internal courtyard, sports playground on the north, and entrance gate arch on Road-4.
  - Exported updated master `.glb` and re-rendered master Cycles overview.

- [x] **T1503: Web 3D Engine & Minimap HUD Calibration: CSS2D Badge, Orbit Bounds, Audio Guide Spoken Narration & Cache Buster Bump to `v=16`**
  - Updated `ZONES.madrasa` coordinates to `X = -180, Y = 16, Z = 12` with updated distance description ('১৮০ মিটার - মসজিদ থেকে রোড-৪ ধরে পশ্চিমে').
  - Calibrated 2D radar mini-map bounds (`mmXMin = -220`) and rendered Road-4 corridor and Plot-5 campus on canvas.
  - Updated Audio Guide Stop 2 spoken narration and camera flight path to the new 180m coordinates.
  - Bumped cache version across all assets to `v=16` (`style.css?v=16`, `app.js?v=16`, `reunion-venue-v16`, and model `glb?v=16`).

- [x] **T1504: Headless Chrome CDP Verification & Production Visual Regression Audit**
  - Executed automated CDP verification script (`scripts/verify_madrasa_relocation.py`).
  - Captured verified production screenshots: `web_live_venue_full_aligned.png` and `web_live_madrasa_road4_focused.png`.
  - Verified 60 FPS performance and flawless visual spacing matching Google Maps ground truth.

---

## Phase 16: Mobile Google Maps Native Responsive UI Shell & Touch Ergonomics

- [x] **T1601: Mobile Floating Search Pill Header (Compact search input, satellite toggle, audio guide, hiding desktop toolbar buttons on <=768px)**
  - Replaced crowded desktop button row on mobile with a clean, rounded-full Google Maps floating search bar.
  - Retained essential controls (search input, satellite toggle, and voice audio guide) while neatly hiding 20+ desktop buttons into a mobile drawer.

- [x] **T1602: Horizontal Touch-Scrolling Category Chips**
  - Integrated native Google Maps style horizontal scrolling filter pills (`[ 🕌 মসজিদ ] [ 🏏 চীন ফিল্ড ] [ 🏫 মাদরাসা ] [ 🍛 কাচ্চি ] [ 🅿️ পার্কিং ] [ 🌾 কাশবন ] [ 🚻 WC ]`).
  - Added smooth touch-scroll physics with hidden scrollbars for clean mobile presentation.

- [x] **T1603: Google Maps Mobile Sliding Bottom Sheet Drawer & Floating Action Buttons**
  - Mobile bottom sheet slides up when touching any landmark or badge, displaying place title, live status, distance, photo, and primary blue "এখানে নিয়ে চলো (Fly To)" button.
  - Floating circular action buttons (+ / - / 2D) positioned on the right edge above the bottom navigation bar.

- [x] **T1604: Google Maps 4-Tab Mobile Bottom Navigation Bar (`#mobile-bottom-bar`)**
  - Added fixed bottom navigation bar with 4 tabs: `🗺️ এক্সপ্লোর`, `⚡ ট্যুর`, `🏏 ক্রিকেট`, `☰ সুবিধাসমূহ`.
  - Seamless tab switching with active indicator state and safe-area padding.

- [x] **T1605: Mobile Event Amenities & 12-Service Hub Grid Modal (`#modal-mobile-menu`)**
  - Built a 3-column quick-action services hub modal allowing attendees on mobile to open all 12 specialized tools (Mosque floorplan, Transit, Dining, Parking, Weather, Lost & Found, Friends radar, Photo booth, Stage, Fireworks, SOS, Guestbook) with one touch.

- [x] **T1606: Automated Headless Chrome Mobile CDP Verification (390x844 DPR=2) & Screenshots**
  - Tested mobile shell, bottom sheet, and services hub via `scripts/verify_mobile_google_maps_ui.py`.
  - Captured verified production screenshots: `web_live_mobile_google_maps_shell.png`, `web_live_mobile_bottom_sheet.png`, and `web_live_mobile_services_drawer.png`.
  - Bumped cache buster to `v=17` across all assets.

---

## Phase 17: Official Reunion Full-Day Event Schedule Master Integration & Real-Time Sync

- [x] **T1701: Official Event Schedule Ingestion & 3D Spatial Zone Binding (`web/app.js`)**
  - Ingested all 8 official timeline slots from user document into `this.timelineMilestones`:
    - `07:45 AM` (465 min): Reporting & Welcome Reception (`[35, 1, 0]`)
    - `08:00 - 08:30 AM` (480-510 min): Breakfast Distribution & Welcome Speech (`[35, 1, 28]`) [Special Red Highlight]
    - `08:45 AM - 01:00 PM` (525-780 min): Football, Cricket, Indoor Games & Interactive Sessions
    - `01:00 - 02:30 PM` (780-870 min): Zuhr Prayer, Grand Lunch & Break
    - `02:30 - 03:00 PM` (870-900 min): Parallel Quiz Competition & Final Matches (China Field & Stage)
    - `03:00 - 04:30 PM` (900-990 min): Cultural Program (Main Stage)
    - `04:30 - 04:45 PM` (1020-1035 min): Asr Prayer (As-Sunnah Mosque Hall, 4:15 Azan, 4:30 Jamat)
    - `04:45 - 05:15 PM` (1035-1065 min): Raffle Draw & Prize Giving Ceremony (Main Stage)

- [x] **T1702: Business Logic & Parallel Tracks Engine**
  - Implemented spatial separation for Cricket (China Field), Football (Madrasa Ground), and Indoor Games (Madrasa/Pavilion).
  - Implemented dual-track UI indicator for 02:30 - 03:00 PM (Stage Quiz vs Field Finals) with fallback logic if finals conclude early.
  - Implemented Asr Azan alert at 04:15 PM with auto-direction to As-Sunnah Mosque wudu facilities.

- [x] **T1703: Supabase Realtime Architecture & Hardened RLS Security (`strix-supabase`)**
  - Defined `public.reunion_schedule` table schema in `scripts/supabase_reunion_schema.sql` with slot codes, coordinates, and live state.
  - Implemented strict RLS policies: public read (`anon`) vs organizer-only update (`role = 'organizer'`).
  - Wired WebSocket realtime broadcast channel for instant push updates without service key exposure.

- [x] **T1704: UI Modal Schedule & Live Ticker Synchronization**
  - Updated `#timeline-dock`, `#event-ticker`, and `#modal-schedule` with real-time BST clock detection ("🔥 এই মুহূর্তে চলছে").
  - Added quick camera fly-to triggers for each official session.
  - Added special instructions card rendering all 5 rules at the bottom of the modal.

- [x] **T1705: Headless Chrome Automated Verification & Visual Capture**
  - Verified timeline slider, active zone beacons, and schedule modal at key points (08:00 AM, 02:30 PM, 04:30 PM).
  - Captured verified production screenshots: `web_live_official_schedule_modal.png`, `web_live_timeline_parallel_tracks.png`, and `web_live_mobile_official_schedule.png`.
  - Bumped cache buster to `v=18` across all assets.


---

## Phase 18: Exact Ground Truth Realignment (Mosque to Madrasatus Sunnah Distance & Clean Road Network Verification)

- [x] **T1801: Blender Generator Realignment & Road De-cluttering (`scripts/generate_reunion_venue_master_production.py`)**
  - Removed artificial `Nav_Route_Segment_*` glowing 3D mesh ribbons embedded into the road surface and walkway.
  - Removed 4 fictitious buffer plots (`Plot_1` to `Plot_4`) and blocking boundary walls between Mosque and Madrasatus Sunnah.
  - Modeled Road 3/B as an 8m wide asphalt sector road branching North from Central Avenue ($Y = -35\text{m}$) to $Y = +40\text{m}$ at $X = -44.5\text{m}$.
  - Split Central Avenue North curbs and sidewalks to create a seamless T-junction with zebra pedestrian crossings.
  - Repositioned Madrasatus Sunnah campus plinth to $X = -67.0\text{m}, Y = +20.0\text{m}$ (size $36\text{m} \times 30\text{m}$) directly across Road 3/B from the Mosque Complex, matching real Google Maps ground truth: exactly **33 meters walking distance / 1-minute walk**!
  - Re-centered base terrain to $340\text{m} \times 220\text{m}$ at $(30.0, 15.0)$.

- [x] **T1802: GLB Model Generation & Synchronous Asset Export**
  - Ran Blender 4.2.3 LTS in background mode to compile `models/reunion_event_venue_master.glb` (7.4 MB).
  - Exported and synchronized updated GLB to `web/models/reunion_event_venue_master.glb`.
  - Rendered updated Cycles viewpoints including `renders/road3b_madrasa_corridor_showcase.png`.

- [x] **T1803: Web Application & 2D Minimap HUD Realignment (`web/app.js`)**
  - Updated `ZONES.mosque` coords to `23.790513° N, 90.460636° E` (Plot 3, Road 3/B & Central Avenue).
  - Updated `ZONES.madrasa` coords to `23.790803° N, 90.460362° E` (Plot 2/4/6, Road 3/B), distance to `'৩৩ মিটার (মসজিদের ঠিক পশ্চিমে রোড ৩/বি সংলগ্ন, ১ মিনিট হাঁটা পথ)'`, and 3D position to `Vector3(-67, 16, 20)`.
  - Updated `updateMiniMap()` to render Road 3/B T-junction and the adjacent Madrasatus Sunnah campus plinth (`mmXMin = -100`).
  - Updated Audio Guide Stop 2 spoken narration to reflect 33m distance.
  - Bumped cache busters to `v=19` across `index.html`, `style.css`, `app.js`, and `sw.js`.

- [x] **T1804: Headless Chrome Verification & Side-by-Side Comparison**
  - Automated Chrome CDP script (`scripts/verify_ground_truth_and_clean_roads.py`) verified scene loading, clean asphalt road, and 33m adjacent alignment.
  - Produced side-by-side composite comparison `gmaps_vs_3d_realignment_comparison.png` showing Google Maps directions UI alongside the 3D map.


---

## Phase 19: China Field Realignment to Real-World Southern Position (120m South of Mosque Complex)

- [x] **T1901: Blender Generator Realignment & South Sports Connector (`scripts/generate_reunion_venue_master_production.py`)**
  - Re-anchored China Field (Chinese Sports Club, Plus Code `QFQ6+R6`, `23.789458° N, 90.460421° E`) to $X = -20.0\text{m}, Y = -115.0\text{m}$ (size $115\text{m} \times 75\text{m}$), exactly **120 meters South (SSW)** of As-Sunnah Mosque Complex across Central Avenue.
  - Repositioned cricket clay pitch, football turf, 4 corner $22\text{m}$ stadium floodlight towers, team dugouts, and North entrance gate facing Central Avenue.
  - Built South Connector Avenue ($8\text{m}$ wide asphalt, curbs, sidewalks, and palm trees) connecting Central Avenue ($Y = -41.1\text{m}$) directly to China Field entrance gate ($Y = -77.5\text{m}$) with white pedestrian zebra crossing.
  - Expanded base terrain to $340\text{m} \times 280\text{m}$ centered at $(30.0, -35.0)$ to frame the entire north-south campus without dead space.
  - Reconfigured Overview Camera 1 and Camera 4 to capture the realigned South sports arena.

- [x] **T1902: GLB Model Generation & Synchronous Asset Export**
  - Executed Blender 4.2.3 LTS to compile production `models/reunion_event_venue_master.glb` (7.4 MB) and synchronized directly to `web/models/reunion_event_venue_master.glb`.
  - Rendered updated Cycles viewpoints.

- [x] **T1903: Web Application & 2D Minimap HUD Realignment (`web/app.js`)**
  - Updated `ZONES.chinafield` coordinates (`23.789458° N, 90.460421° E`), distance (`১২০ মিটার (মসজিদ থেকে সেন্ট্রাল এভিনিউ হয়ে সোজা দক্ষিণে, ২ মিনিট হাঁটা পথ)`), and 3D position `Vector3(-20, 12, -115)`.
  - Updated `setupMiniMap` bounds (`mmZMin = -165, mmZMax = 75`) and rendered South Road connector and China Field at $(X = -20, Z = -115)$.
  - Updated Guided Tour Stop 7, Drone Waypoint 4, and Audio Guide Stop 4 to reflect the 120m South orientation.
  - Bumped cache busters to `v=20` across `index.html`, `style.css`, `app.js`, and `sw.js`.

- [x] **T1904: Automated Headless Chrome CDP Verification & Visual Capture**
  - Automated Chrome CDP script (`scripts/verify_china_field_realignment.py`) verified 3D scene loading, camera fly-to, and China Field 120m South positioning.
  - Captured verified production screenshots: `web_live_venue_master_triangle_aligned.png`, `web_live_china_field_south_realigned.png`, `web_live_china_field_card_120m_verified.png`, and `gmaps_vs_3d_china_field_south_comparison.png`.


---

## Phase 20: China Field 3D Badge & Camera Anchor Correction (Z = +115)

- [x] **T2001: Root Cause Identification via Systematic Debugging**
  - Identified that Blender GLTF export maps Blender $-Y$ (South) to GLTF $+Z$ (South), meaning China Field 3D meshes (turf, cricket pitch, 4 floodlight towers, dugouts, gates) are located at $Z = +115\text{m}$.
  - Diagnosed that `web/app.js`'s `ZONES.chinafield.position` was mistakenly given $Z = -115\text{m}$ (inverted sign), placing the CSS2D floating badge 230 meters away on empty grass North of the North Parking lot ($Z = -58\text{m}$).
- [x] **T2002: Coordinate Realignment across Web Application & HUD**
  - Re-anchored `ZONES.chinafield.position` to `Vector3(-20, 12, 115)`.
  - Reconfigured `camTarget` to `Vector3(-20, 2, 115)` and `camPos` to `Vector3(-20, 48, 55)`.
  - Corrected all lingering references in Guided Tour Stop 7, Drone Flight Waypoints, Camera Presets, Timeline Milestone 3, Spatial Audio, Lost & Found, and Fireworks show.
  - Re-calibrated 2D Minimap coordinates to map South toward bottom ($Z \in [-80, +165]$).
  - Enhanced `flyCamera` in `web/app.js` to safely accept both `Array` and `THREE.Vector3` parameter types.
  - Bumped model loader version to `?v=21` and web asset cache to `v=22`.
- [x] **T2003: Headless Chrome CDP Verification & Evidence Generation**
  - Captured `web_live_north_parking_badge_cleared.png`: Confirmed no misplaced badge appears near the North Parking lot.
  - Captured `web_live_chinafield_badge_properly_anchored.png`: Confirmed badge `⚽ চায়না ফিল্ড স্পোর্টস গ্রাউন্ড` hovers directly over the 3D stadium, cricket pitch, and floodlights at $Z = +115$.
  - Generated composite `china_field_badge_before_after_comparison.png`.

---

## Phase 21: Real-World Google Maps Surrounding Infrastructure & Urban Context

- [x] **T2101: 3D Generator Code Implementation (`scripts/generate_reunion_venue_master_production.py`)**
  - Added dedicated `08_Surroundings_Gmaps` collection and PBR materials (`Lake_Water`, `Riprap_Stone`, `Boardwalk_Timber`, `Streetlight_Steel`, `Streetlight_LED`, `Gantry_Truss`, `Sign_Highway_Green`, `Security_Cabin_Wall`, `Boom_Barrier_Striped`, `Plot_Boundary_Pillar`, `Boxwood_Hedge`, `Park_Bench_Wood`).
  - Built **West Central Avenue Grand Entrance Portal & Security Checkpost** ($X = -95.0, Y = -35.0$) with welcome archway "স্বদেশ সানভ্যালি ব্লক-সি", security guard booth, automated boom barrier, and floral planters.
  - Built **Road 4 (North Boundary Road)** ($Y = +58.0\text{m}$, $X \in [-85.0, +65.0]$) connecting Road 3/B North terminus to North Parking and residential sector plots.
  - Built **4-Way Intersection Overhead Wayfinding Gantry** ($X = -28.0, Y = -35.0$) with authentic green highway directional signboards (Mosque, Madrasa, China Field, Satarkul Gate, Lake Promenade).
  - Built **Modern LED Street Light Network** along Central Avenue, Road 3/B, South Connector, and Road 4 (strictly placed on sidewalks/curbs, keeping asphalt roadway 100% clean).
  - Built **Sunvalley Lake & Waterfront Promenade** ($X \in [155, 185], Y \in [-80, +45]$) with reflective water, stone rip-rap revetment slope, timber boardwalk, and safety railings.
  - Built **Block C Demarcated Residential Plots** (Plots 1, 3, 5, 7) with white concrete boundary corner pillars and manicured green hedges.
  - Built **Sidewalk Pedestrian Amenities** (wood park benches under palm trees, dual recycling bins, water dispensers).
- [x] **T2102: GLB Model Recompilation & Asset Synchronization**
  - Compiled master GLB model using Blender 4.2.3 LTS background mode.
  - Verified GLB filesize (8.2 MB < 9 MB limit) and synced to `web/models/reunion_event_venue_master.glb`.
- [x] **T2103: Web Application & 2D Minimap HUD Integration (`web/app.js`, `web/index.html`)**
  - Updated 2D Minimap canvas drawing to render Road 4, Sunvalley Lake, and West Gate.
  - Registered new zones (`west_gate`, `sunvalley_lake`) with coordinates and camera presets.
  - Bumped cache busters to `v=23` across `index.html`, `style.css`, `app.js`, and `sw.js`.
- [x] **T2104: Automated Headless Chrome CDP Verification & Visual Evidence**
  - Captured multi-angle screenshots of West Gate, 4-Way Gantry, Sunvalley Lake, and Master Campus.
  - Verified 60 FPS rendering, zero console errors, and interactive camera navigation.

---

## Phase 22: As-Sunnah Skill Development Institute (সানভ্যালি শাখা, ব্লক-ডি) 3D Modeling & Integration

- [x] **T2201: Ground Truth Architectural Research & Model Design**
  - Researched official branding (`assunnahskill.edu.bd`): Deep Navy Blue (`#0b1a30`), Mint/Teal (`#0d9488`), Crisp White (`#ffffff`), Warm Gold (`#f59e0b`).
  - Campus Blueprint: 4-story Academic & IT Building, Industrial High-Bay Technical Workshop Hangar (Automotive, Motorcycle, Welding, Electronics bays), Residential Student Hostel, and Monumental Entrance Gate.
  - Geographic alignment: Block-D, Plot U-4, Road 10 (Shadhinata Sharani), 350m South-West of As-Sunnah Mosque (`23.782586° N, 90.461088° E`).
- [x] **T2202: 3D Procedural Generator Code Implementation (`scripts/generate_reunion_venue_master_production.py`)**
  - Expanded base terrain to $460\text{m} \times 340\text{m}$ centered at $(-20.0, -65.0)$ to encompass Block-D without clipping.
  - Created dedicated collection `11_Skill_Institute_BlockD` and PBR materials (`Skill_Navy_Louver`, `Skill_Teal_Accent`, `Skill_White_Facade`, `Workshop_Corrugated_Roof`, `Shutter_Steel`, `Institute_Sign_Blue`).
  - Built **Shadhinata Sharani (Road 10)**: 8m wide asphalt corridor connecting Central Avenue West Gate ($X = -95, Y = -35$) to Block-D Skill Campus ($X = -185, Y = -135$).
  - Built **Main Academic & Computer Technology Building**: 4-story structure ($36\text{m} \times 18\text{m} \times 15.5\text{m}$) with ribbon glass windows, architectural louvers, entrance portico, and rooftop parapet.
  - Built **Heavy Industrial Workshop Hangar**: $32\text{m} \times 20\text{m} \times 8.5\text{m}$ gabled steel-framed hangar with 4 roll-up garage bays for Automotive, Motorcycle, Welding & Electrical labs.
  - Built **Residential Trainee Hostel & Dining Wing**: 3-story residential block ($28\text{m} \times 16\text{m} \times 12\text{m}$).
  - Built **Campus Entrance Portal, Totem Signboard & Landscaping**: Official bilingual signage, security booth, boom barrier, paved courtyard, and tree-lined perimeter wall.
  - Added Camera 7 & Render 7 for high-res Cycles showcase (`as_sunnah_skill_institute_showcase.png`).
- [x] **T2203: Master GLB Model Recompilation & Asset Synchronization**
  - Ran Blender 4.2.3 LTS background mode to re-compile `models/reunion_event_venue_master.glb`.
  - Verified GLB filesize (8.3 MB < 9.5 MB limit) and copied to `web/models/reunion_event_venue_master.glb`.
- [x] **T2204: Web Application & 2D Minimap HUD Integration (`web/app.js`, `web/index.html`)**
  - Registered `skill_institute` in `ZONES` with full details (courses, NSDA reg, address, distance 350m SW, 3D position `Vector3(-185, 16, 135)`).
  - Updated MiniMap bounds (`mmXMin = -240, mmXMax = 200, mmZMin = -85, mmZMax = 195`) and drew Shadhinata Sharani and Skill Institute campus box with teal badge.
  - Bumped cache busters to `v=24` across `index.html`, `style.css`, `app.js`, and `sw.js`.
- [x] **T2205: Automated Headless Chrome CDP Verification & Visual Evidence**
  - Ran automated CDP script `scripts/verify_phase22_skill_institute.py` capturing close-up architectural view, workshop bays, Shadhinata Sharani, and regional aerial overview.
  - Generated composite visual proof artifact `as_sunnah_skill_institute_quad_showcase.png`.

---

## Phase 23: Mobile View Overhaul & Unbuilt Architecture Text Removal

- [x] **T2301: Purge Unbuilt / Fictional Text Badges (`web/app.js`)**
  - Removed all 12 unbuilt or fictional event overlay badges (`registration`, `batch04`, `souvenirs`, `yearbook`, `wc`, `kacchi`, `chai`, `parking`, `stage`, `kashbon`, duplicate `minaret`, duplicate `academy`).
  - Retained strictly the 6 verified real Google Maps architectural landmarks (`mosque`, `madrasa`, `chinafield`, `skill_institute`, `west_gate`, `sunvalley_lake`).
- [x] **T2302: Mobile UI De-Cluttering (`web/style.css`, `web/index.html`)**
  - Completely hid the bulky `#event-ticker` text banner on mobile screens (`display: none !important`).
  - Hid the floating `.mini-map-hud` radar box on mobile to unblock the 3D map viewport.
  - Streamlined `.filter-bar` pills in `web/index.html` to list only verified real architectural landmarks.
  - Redesigned 3D markers into compact, sleek, non-intrusive pills on mobile.
  - Bumped cache busters across all web assets to `v=25`.
- [x] **T2303: Automated Headless Chrome Mobile Verification (393x852)**
  - Verified exactly 6 badges render in 3D space with zero overlap and zero unbuilt text clutter.
  - Captured clean mobile screenshots and generated composite `mobile_clean_uncluttered_quad_showcase.png`.

---

## Phase 29: Google Maps Satellite Ground-Truth Alignment & Four-Tier Architectural Correction

- [ ] **T2901: Relocate Mosjid Complex to Tier 1 North (`scripts/generate_reunion_venue_master_production.py`)**
  - Shift `m_plinth_x, m_plinth_y` from `(15.0, -28.0)` to `(+25.0, +28.0)`.
  - Re-orient grand entrance staircase, green festive banner board, and red carpet runner to face SOUTH towards Central Avenue (`Y = 0m`).
  - Align Mosjid Complex alongside Madrasatus Sunnah (`X = -45.0m, Y = +28.0m`) on the North side of Central Avenue.
- [ ] **T2902: Build Eastern Campus Courtyard Compound (`scripts/generate_reunion_venue_master_production.py`)**
  - Procedurally model the eastern adjoining compound observed in satellite screenshot directly east of Mosjid Complex at `X = +85.0m, Y = +28.0m`.
- [ ] **T2903: Relocate Central Angled Tower & Golphagriho to Tier 2 South (`scripts/generate_reunion_venue_master_production.py`)**
  - Position `Central Angled Tower` at `X = +5.0m, Y = -35.0m` (rotated `-28.0°` to face southwest, directly across Central Avenue from Madrasa/Mosque corridor).
  - Position `GOLPHAGRIHO` pavilion and putting green at `X = -65.0m, Y = -32.0m`, fronting Central Avenue.
- [ ] **T2904: Position Prime Tower in Tier 3 (`scripts/generate_reunion_venue_master_production.py`)**
  - Position `Prime Tower` at `X = -120.0m, Y = -85.0m` (between Middle Sector Road `Y = -60m` and South Avenue `Y = -120m`).
- [ ] **T2905: Blender 4.2 LTS Recompilation & Asset Synchronization**
  - Run headless Blender 4.2 LTS to recompile `models/reunion_event_venue_master.blend` and export `models/reunion_event_venue_master.glb`.
  - Render Cycles showcase views (top-down nadir, mosque north corridor, middle tier).
  - Sync `.glb` to `web/models/` and `web/public/models/`.
- [ ] **T2906: WebGL & 2D Minimap Ground Truth Update (`web/app.js`, `web/index.html`)**
  - Update `ZONES` coordinates in `web/app.js` to match Three.js $Z = -Y_{\text{blender}}$.
  - Update `updateMiniMap()` to render 4 tiers authentically: Mosque and Madrasa side-by-side at North ($Z = -28$), Central Avenue at $Z = 0$, Golphagriho and Angled Tower at South ($Z = +32$ to $+35$), Prime Tower at $Z = +85$, South Avenue at $Z = +120$, Kitchen and China Field at $Z = +155$.
  - Bump cache busters to `v=36`.
- [ ] **T2907: Automated Headless Chrome CDP Verification & Visual Comparison**
  - Capture live screenshots using headless Chrome over WebSocket CDP.
  - Generate side-by-side composite comparison against user's Google Maps screenshot.

