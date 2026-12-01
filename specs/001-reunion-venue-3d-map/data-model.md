# Data Model: Phase 28 Venue Maps Production Layer

**Feature Directory:** `specs/001-reunion-venue-3d-map/`  
**Governing Plan:** `specs/001-reunion-venue-3d-map/plan.md`  

---

## 1. Entity Definitions

### 1.1 `GeoCoordinate`
Represents a WGS-84 real-world geographical position.

| Field | Type | Description | Example |
| :--- | :--- | :--- | :--- |
| `latitude` | `Float` | Latitude in decimal degrees | `23.790513` |
| `longitude` | `Float` | Longitude in decimal degrees | `90.460636` |
| `accuracy` | `Float` | GPS circle accuracy in meters | `4.5` |
| `heading` | `Float?` | Compass heading (0°–360°) | `185.0` |
| `timestamp` | `Integer` | Milliseconds epoch | `1731134000000` |

### 1.2 `LocalVector3`
Represents Three.js 3D world coordinates (1 unit = 1 meter).

| Field | Type | Description | Example |
| :--- | :--- | :--- | :--- |
| `x` | `Float` | Meters East from origin | `15.0` |
| `y` | `Float` | Meters Elevation above ground | `1.8` |
| `z` | `Float` | Meters North(-)/South(+) | `28.0` |

### 1.3 `BatchLocation`
Represents designated alumni batch meeting zones within the Course / Batch Pavilion.

| Field | Type | Description | Example |
| :--- | :--- | :--- | :--- |
| `batchId` | `String` | Unique batch identifier | `'batch-2016'` |
| `batchNameBn` | `String` | Bengali display label | `'ব্যাচ ২০১৬ (দ্বাদশ রিইউনিয়ন)'` |
| `batchYear` | `Integer` | Graduation / joining year | `2016` |
| `tentCode` | `String` | Marquee tent quadrant | `'Tent-B'` |
| `tableRange` | `String` | Assigned tables | `'Table 6–10'` |
| `position` | `LocalVector3` | 3D coordinate of the tent | `{ x: 65.0, y: 1.5, z: 20.0 }` |
| `coordinator` | `String` | Batch lead contact | `'তানভীর আহমেদ (017XXXXXXXX)'` |

### 1.4 `FacilityStatus`
Represents real-time operational status for key venue amenities.

| Field | Type | Description | Values / Examples |
| :--- | :--- | :--- | :--- |
| `facilityId` | `String` | Target venue zone ID | `'dining'`, `'mosque_wudu'`, `'parking'` |
| `nameBn` | `String` | Bengali facility title | `'কাচ্চি ডাইনিং ভ্যান'` |
| `state` | `Enum` | Real-time queue volume | `'available'`, `'moderate'`, `'busy'` |
| `estimatedWaitMin` | `Integer` | Average wait time in minutes | `8` |
| `capacityNote` | `String` | Current capacity status | `'২০০+ প্যাকেট প্রস্তুত, লাইন সচল'` |
| `lastUpdated` | `String` | Formatted timestamp | `'০১:১৫ PM'` |

### 1.5 `RoutePath`
Represents a calculated walking route between two points on the map.

| Field | Type | Description | Example |
| :--- | :--- | :--- | :--- |
| `fromId` | `String` | Starting landmark ID | `'mosque'` |
| `toId` | `String` | Destination landmark ID | `'kacchi'` |
| `distanceMeters` | `Float` | Walkable path distance | `42.5` |
| `durationSeconds` | `Integer` | Walk duration at 1.2 m/s | `35` |
| `splinePoints` | `Array<LocalVector3>` | 3D Catmull-Rom spline control points | `[...]` |
| `instructions` | `Array<String>` | Step-by-step turn directions | `['সেন্ট্রাল এভিনিউ ধরে পূর্বে এগিয়ে যান']` |
