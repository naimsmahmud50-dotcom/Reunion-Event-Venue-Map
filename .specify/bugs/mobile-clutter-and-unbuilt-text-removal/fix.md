# Bug Fix: Mobile View Clutter & Unbuilt Architecture Text Removal

- **Slug**: `mobile-clutter-and-unbuilt-text-removal`
- **Fixed**: 2026-11-08T16:15:00+06:00
- **Assessment**: ./assessment.md
- **Status**: applied

## Summary
Purged all unbuilt/fictional text badges and redundant overlays from the 3D map, retaining strictly the 6 verified real Google Maps architectural landmarks. Cleaned the mobile UI by hiding the text ticker and radar mini-map, making the 3D map spacious, uncluttered, and intuitive for smartphone participants.

## Changes

| File | Change | Notes |
|---|---|---|
| `web/app.js` | modified | Pruned `ZONES` from 18 to strictly the 6 verified architectural landmarks (`mosque`, `madrasa`, `chinafield`, `skill_institute`, `west_gate`, `sunvalley_lake`). Removed 12 unbuilt/fictional badges. Updated GLB query to `?v=25`. |
| `web/index.html` | modified | Updated category filter pills to reflect only verified architectural landmarks. Bumped CSS and JS cache busters to `v=25`. |
| `web/style.css` | modified | Hidden `#event-ticker` on mobile (`display: none !important`). Hidden `.mini-map-hud` on mobile. Redesigned `.map-marker-badge` into sleek, compact pills. Adjusted `.filter-bar-container` top offset to 56px. |
| `web/sw.js` | modified | Bumped cache name to `reunion-venue-v25`. |

## Verified Landmarks Retained
1. `mosque`: আস-সুন্নাহ কেন্দ্রীয় জামে মসজিদ (As-Sunnah Mosque Complex)
2. `madrasa`: মাদরাসাতুস সুন্নাহ ও হিফজুল কুরআন ক্যাম্পাস (Madrasatus Sunnah Campus - Road 3/B)
3. `chinafield`: চায়না ফিল্ড স্পোর্টস গ্রাউন্ড (চাইনিজ স্পোর্টস ক্লাব - ১২০মিঃ দক্ষিণ)
4. `skill_institute`: আস-সুন্নাহ স্কিল ডেভেলপমেন্ট ইনস্টিটিউট (সানভ্যালি শাখা, ব্লক-ডি)
5. `west_gate`: স্বদেশ সানভ্যালি ব্লক-সি প্রধান তোরণ ও সিকিউরিটি চেকপোস্ট
6. `sunvalley_lake`: সানভ্যালি পূর্ব জলাশয় ও লেকফ্রন্ট বোর্ডওয়াক

## Local Verification
- Headless Chrome Mobile CDP Test (`scripts/verify_mobile_uncluttered_mode.py`):
  - Viewport: 393 x 852 px, DPR 2.5, Touch enabled.
  - Visible 3D Badges: Exactly 6 (100% verified real architectural landmarks).
  - Ticker Hidden: `true`.
  - Mini-map HUD Hidden: `true`.
  - Captures: `mobile_clean_overview.png`, `mobile_clean_mosque_focus.png`, `mobile_clean_skill_institute_focus.png`, `mobile_clean_chinafield_focus.png`.
  - Composite artifact: `mobile_clean_uncluttered_quad_showcase.png`.
