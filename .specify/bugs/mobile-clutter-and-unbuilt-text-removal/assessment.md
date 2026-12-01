# Bug Assessment: Mobile View Clutter & Unbuilt Architecture Text Removal

- **Slug**: `mobile-clutter-and-unbuilt-text-removal`
- **Date**: 2026-11-08
- **Reporter**: User Feedback
- **Severity**: High (UX / Ground Truth Integrity)
- **Status**: Triaged

## Problem Description
1. **Screen Clutter ("pura lekha diye vhor pur")**: On mobile devices, the 3D map viewport is heavily congested by excessive UI text overlays: multi-line event ticker banner, floating banners, crowded top header with 30+ icon buttons, and oversized floating badges.
2. **Unbuilt / Fictional Architecture Text Overlays**: In the 3D space, floating CSS2D text badges were placed for venues that have no real Google Maps architecture (e.g. `registration`, `batch04`, `souvenirs`, `yearbook`, `wc`, `kacchi`, `chai`, `stage`, duplicate `minaret`, duplicate `academy`). The user explicitly demanded removing all text/badges for anything without real architecture, keeping strictly those that exist on Google Maps and have real 3D models.

## Ground Truth Architecture Audit
- **Retained Real Architectural Landmarks (Real 3D Mesh + Verified Google Maps)**:
  1. `mosque`: আস-সুন্নাহ কেন্দ্রীয় জামে মসজিদ (As-Sunnah Mosque Complex)
  2. `madrasa`: মাদরাসাতুস সুন্নাহ ও হিফজুল কুরআন (Madrasatus Sunnah Campus - Road 3/B)
  3. `chinafield`: চায়না ফিল্ড স্পোর্টস গ্রাউন্ড (Chinese Sports Club - 120m South)
  4. `skill_institute`: আস-সুন্নাহ স্কিল ডেভেলপমেন্ট ইনস্টিটিউট (Block-D, Shadhinata Sharani Road 10)
  5. `west_gate`: স্বদেশ সানভ্যালি ব্লক-সি প্রধান তোরণ ও সিকিউরিটি চেকপোস্ট (Central Avenue West Portal)
  6. `sunvalley_lake`: সানভ্যালি পূর্ব জলাশয় ও লেকফ্রন্ট (Sunvalley Eastern Lake)
- **Removed Fictional / Redundant Unbuilt Overlays**:
  - `academy`, `minaret` (redundant duplicates on mosque complex)
  - `registration`, `batch04`, `souvenirs`, `yearbook`, `wc`, `kacchi`, `chai`, `stage`, `parking`, `kashbon` (unbuilt / fictional event overlays cluttering 3D space)

## Proposed Remediation
1. Prune `ZONES` in `web/app.js` to strictly contain the 6 verified architectural landmarks.
2. Update filter pills in `web/index.html` to reflect only verified architectural landmarks.
3. Clean mobile viewport in `web/style.css`:
   - Hide the text ticker banner (`#event-ticker`) on mobile screens (`max-width: 768px`) or streamline it to keep the 3D map open.
   - Clean top header: show only Brand Title, Search Input, and a single Menu/Toolbox button on mobile, moving secondary tools into a sleek expandable drawer.
   - Make floating map controls minimalist Google Maps style (Compass, 2D/3D, Day/Night, Zoom).
   - Collapse 2D radar mini-map by default on mobile so it doesn't obstruct view.
4. Verify with automated headless Chrome mobile emulation (393x852).

## Files to Change
- `web/app.js`: Clean `ZONES` definition and map marker rendering.
- `web/index.html`: Streamline filter bar and mobile navigation.
- `web/style.css`: Mobile-first styling rules, text-clutter removal, responsive clean layout.
