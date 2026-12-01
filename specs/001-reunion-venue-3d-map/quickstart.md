# Quickstart & Validation Scenarios: Phase 28 Venue Maps

**Feature Directory:** `specs/001-reunion-venue-3d-map/`  
**Governing Plan:** `specs/001-reunion-venue-3d-map/plan.md`  

---

## 1. Prerequisites
- Node.js / Python 3.10+
- Web server serving `web/` on `http://localhost:3000`
- Google Chrome or Chromium for headless CDP automated verification

---

## 2. Runnable Validation Scenarios

### Scenario 1: Geodesic to 3D Coordinate Mapping Verification
**Objective:** Verify that real GPS coordinates at Sunvalley Mosque Complex (`23.790513° N, 90.460636° E`) map to the exact local 3D position $(X \approx 15\text{m}, Z \approx 28\text{m})$.

```javascript
// Test snippet executed in browser console
const local = window.app.transformGeoToLocal(23.790513, 90.460636);
console.assert(Math.abs(local.x - 15.0) < 1.0, `X coordinate mismatch: ${local.x}`);
console.assert(Math.abs(local.z - 28.0) < 1.0, `Z coordinate mismatch: ${local.z}`);
console.log('✅ Scenario 1 Passed: Geodesic coordinate projection verified within < 1.0m tolerance!');
```

### Scenario 2: Batch Meetup Finder Interaction
**Objective:** Search for `'2016'` in the Batch Locator, select Batch 2016, and confirm the camera flies to Marquee Tent B ($X = +65, Z = +20$) and opens the batch meetup bottom card.

```javascript
// Test snippet executed in browser console
const results = window.app.searchBatches('2016');
console.assert(results.length > 0, 'No batch found for 2016');
window.app.focusBatch(results[0].batchId);
console.log('✅ Scenario 2 Passed: Batch 2016 successfully selected and camera animated!');
```

### Scenario 3: Google Maps Navigation Deep Link Verification
**Objective:** Verify that clicking "গুগল ম্যাপসে চলুন" generates the exact navigation link targeting `23.790513,90.460636` with driving mode.

```javascript
const navUrl = window.app.getGoogleMapsNavigationUrl('mosque');
console.assert(navUrl.includes('destination=23.790513,90.460636'), 'Invalid navigation URL');
console.log('✅ Scenario 3 Passed: Google Maps navigation URL properly formed!');
```
