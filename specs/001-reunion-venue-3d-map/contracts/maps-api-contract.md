# Interface Contracts: Phase 28 Venue Maps API Layer

**Feature Directory:** `specs/001-reunion-venue-3d-map/`  
**Governing Plan:** `specs/001-reunion-venue-3d-map/plan.md`  

---

## 1. Geolocation Bridge Service Contract

```typescript
export interface IGeoLocationBridge {
  /**
   * Transforms WGS-84 GPS coordinates into Three.js 1:1 metric local coordinates
   */
  transformGeoToLocal(lat: number, lon: number): { x: number; y: number; z: number };

  /**
   * Transforms local Three.js coordinates back to WGS-84 GPS coordinates
   */
  transformLocalToGeo(x: number, z: number): { lat: number; lon: number };

  /**
   * Initializes real-time continuous GPS tracking via mobile browser
   */
  startLiveTracking(
    onLocationUpdate: (pos: { x: number; z: number; accuracy: number; heading?: number }) => void,
    onError: (err: GeolocationPositionError) => void
  ): number;

  /**
   * Stops active GPS watch listener
   */
  stopLiveTracking(watchId: number): void;
}
```

---

## 2. Batch Meetup Locator Contract

```typescript
export interface IBatchLocator {
  /**
   * Searches alumni batches by year or keyword
   */
  searchBatches(query: string): BatchLocation[];

  /**
   * Fetches the precise tent coordinate and details for a specific batch
   */
  getBatchDetails(batchId: string): BatchLocation | null;

  /**
   * Triggers a smooth camera flight tour to the selected batch table
   */
  focusBatchIn3D(batchId: string): void;
}
```

---

## 3. Realtime Facility & Status Service Contract

```typescript
export interface IFacilityStatusService {
  /**
   * Fetches latest queue and availability states for all registered facilities
   */
  getAllStatuses(): Record<string, FacilityStatus>;

  /**
   * Subscribes to real-time status updates broadcast by event organizers
   */
  subscribeToStatusChanges(callback: (facilityId: string, status: FacilityStatus) => void): () => void;
}
```
