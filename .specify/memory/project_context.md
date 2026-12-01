# Reunion Event Venue Map - Project Memory & Context

## 1. Project Overview & Vision
- **Project Name:** Reunion Event Venue Map
- **Core Purpose:** An interactive, realistic, and live event venue navigation system for reunion events (batches, alumni, families, friends), accessible via web and optimized for mobile to feel like a native maps app.

## 2. Verified Venue & Destination Memory Lock (100% Real-World Meter Calibrated)
- **Official Destination:** As-Sunnah Foundation Mosque Complex & China Field, Sunvalley Abashon.
- **Developer/Project:** Swadesh Properties Limited (Sunvalley Abashon), Satarkul, Badda, Dhaka - 1212.
- **Precise GPS Origin:** `23.790820° N, 90.441000° E`
- **Geodesic Scale Ratio:** 1° Lat = 110,755.19m | 1° Lon = 101,860.04m (1 Blender unit = Exactly 1.0 Real Meter).
- **Exact Meter-by-Meter Dimensions & Positions:**
  - 🕌 **Anchor 1 - Mosque Complex:** Center `(0.0m, 0.0m, 0.0m)` | Footprint: **`60.0m x 45.0m`** (`2,700 m²` / `29,063 sqft`) | Prayer Hall Height: `16.0m`, Dome: `32.0m`, 4 Minarets: `45.0m`.
  - ⚽ **Anchor 2 - China Field (Sports Ground):** Center `(+65.0m, -40.0m)` (South-East) | Footprint: **`115.0m x 80.0m`** (`9,200 m²` / `2.27 Acres`) | Full Tournament Cricket pitch + Football turf.
  - 🏫 **Anchor 3 - Madrasatus Sunnah Campus:** Center `(-45.0m, +10.0m)` (West) | Footprint: **`35.0m x 28.0m`** (`980 m²`) | Height: `18.0m` (5-story).
  - 🅿️ **Anchor 4 - North Parking Field:** Center `(+10.0m, +60.0m)` (North) | Footprint: **`80.0m x 50.0m`** (`4,000 m²`) | ~150-200 vehicle capacity.
  - 🛣️ **Internal Connecting Road:** Length: **`220.0m`** x Width: **`12.2m`** (Standard 40-ft road).
- **Access Routes & Navigation:**
  - Route A (West): Uttar Badda Bazar -> Satarkul Road -> Sunvalley Block-C Entrance (~1.2 km).
  - Route B (North-East): 100-feet Madani Avenue (US Embassy / United City) -> Swadesh Gate (~1.5 km).

## 3. Key Modules & Functional Requirements

### A. Realistic Interactive Venue Map (Venue Core)
- High visual fidelity / realistic representation of the venue architecture (isometric/vector/satellite hybrid).
- Key Zones & POIs:
  - Registration & Welcome / Kit Distribution
  - Main Stage / Cultural Auditorium
  - Dining / Food Court / Refreshments
  - Photo Booth / Selfie Zones
  - Washrooms & Prayer Areas
  - Seating & Batch Areas
  - Parking Zones

### B. Live System Capabilities
- **GPS Blue Dot Navigation:** Dynamic user location tracking inside the venue using mobile browser geolocation.
- **"Happening Now" Pulse:** Active zones glow/pulse based on the live program schedule or admin trigger.
- **Live Broadcast & Flash Ticker:** Instant push notifications/banners from the admin panel to all active attendees (using real-time engine: WebSockets / Supabase / Firebase).
- **Zone Crowd Status:** Real-time rush indicators (Available / Moderate / Busy).

### C. Nearby Amenities & Services Directory (CONFIRMED BY USER)
- **Automatic Data Enrichment via `google-maps-scraper-kit`:**
  - Nearby Hotels & Resorts (for attendees staying overnight).
  - Emergency Hospitals & 24/7 Pharmacies (e.g. around Badda/Satarkul/Bashundhara/Baridhara).
  - Nearby Fuel / Gas Stations & External Parking.
  - Cafes & Restaurants nearby for post-reunion hangouts.
- Scraped data directly populates the "Nearby Services" tab with names, addresses, phone numbers, and direct Google Maps navigation links.

## 4. Technology & Skills Stack
- **`google-maps-platform`:** Primary mapping, directions, custom styling, and routing.
- **`google-maps-scraper-kit`:** Local headless scraper for automated nearby business and amenity extraction without paid API limits.
- **Frontend / PWA:** Mobile-first responsive UI (React/Next.js/Tailwind CSS) with bottom sheets, pinch-to-zoom, and smooth search.
- **Spec Kit (SDD):** Governance and task-driven development under `.specify/`.

