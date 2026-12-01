# Regulation 3D Football Goalposts Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Replace the indistinct, dark-blocked goal cubes in China Field with two high-fidelity, regulation-spec 3D football goalposts featuring glossy white uprights and crossbars, rear stanchion stays, ground base perimeter frames, and soft white semi-transparent nylon net meshes.

**Architecture:**
1. A modular procedural 3D builder `build_regulation_football_goal` in Blender (`scripts/generate_reunion_venue_master_production.py`) creating authentic 7.32m x 2.44m goalposts with 0.85m top runback, 2.10m ground depth, diagonal support stanchions, and tapered 5-surface net geometry.
2. PBR material assignment: `Sports_Goal_White` (high-gloss white powder coat) and `Sports_Goal_Net` (pure white semi-transparent mesh with `blend_method='BLEND'`).
3. Three.js material tuning in `web/app.js`: Ensure `Goal_Net` renders double-sided with soft opacity (0.45) without depth-write glitches, and glossy white finish for posts and crossbars.
4. Camera & UI alignment in `web/app.js`: Reposition `ZONES.chinafield` marker above the North fence so the entire pitch and both goalposts are 100% visible and unblocked.

**Tech Stack:** Blender 4.2+ LTS (`bpy`, `bmesh`), Python 3.11+, Three.js WebGL runtime, Chrome DevTools CDP.

---

## Global Constraints
- Preserve all existing venue structures: Mosque Complex, As-Sunnah Madrasa, Central Tower, Bus Depot, Cricket Ground, Stage, Dining, and Lake must remain 100% intact.
- FIFA / Regulation outdoor dimensions: `7.32m` (24 ft) wide between inner posts, `2.44m` (8 ft) clear crossbar height.
- Net must NOT be a solid or black block; must render as realistic white mesh.
- GLB version bumped to `?v=47` across `web/app.js` and `web/index.html`.

---

## Tasks

### Task 1: Procedural Goalpost Generator Function & Material Setup
**Files:**
- Modify: `scripts/generate_reunion_venue_master_production.py:1660-1670` (PBR material `Sports_Goal_Net`)
- Modify: `scripts/generate_reunion_venue_master_production.py:1480-1520` (add `build_regulation_football_goal`)

- [ ] **Step 1: Define `Sports_Goal_Net` PBR material with alpha blend**
- [ ] **Step 2: Implement `build_regulation_football_goal` with uprights, crossbar, top stays, diagonal stanchions, ground frame, and tapered net**
- [ ] **Step 3: Test generation in isolation using test script**

### Task 2: Replace China Field Goal Geometry in Master Script
**Files:**
- Modify: `scripts/generate_reunion_venue_master_production.py:1960-1970`

- [ ] **Step 1: Replace old thin cylinders and glass cube net with `build_regulation_football_goal` for West and East goals**
- [ ] **Step 2: Run headless Blender to verify error-free execution and export GLB**

### Task 3: Three.js Material Hooks & Zone Camera Optimization
**Files:**
- Modify: `web/app.js` (`chinafield` zone camera and `Goal_Net` material properties)
- Modify: `web/index.html` (bump cache query to `?v=47`)

- [ ] **Step 1: Add Three.js material handling for `Goal_Net` (double-sided, soft opacity, no depth write)**
- [ ] **Step 2: Update `ZONES.chinafield` camera target `(-14, 2, 155)` and elevated angle `(-14, 38, 222)`**
- [ ] **Step 3: Reposition floating badge above the North boundary fence (`Z = 122`) so the field is unblocked**

### Task 4: Asset Sync & Web Server Validation
**Files:**
- Sync: `models/reunion_venue_master_production.glb` -> `web/models/` and `web/public/models/`

- [ ] **Step 1: Copy updated GLB to web directories**
- [ ] **Step 2: Check web server HTTP 200 response on `http://localhost:3008/?v=47`**

### Task 5: End-to-End Visual Verification via Headless Chrome CDP
**Files:**
- Test Script: `scripts/verify_football_goals.py`
- Screenshots: West goal closeup, East goal closeup, pitch overview, topdown view

- [ ] **Step 1: Run headless Chrome script to capture all 4 perspectives**
- [ ] **Step 2: Validate visually that both goalposts are distinct, white, authentic, and unblocked**
- [ ] **Step 3: Generate composite proof graphic and walkthrough artifact**
