#!/usr/bin/env python3
"""
Phase 24: Satellite Ground-Truth Realignment Script
Applies exact real-world spatial coordinates from user's Google Maps screenshots:
1. Madrasatus Sunnah in North-West quadrant (X = -45, Y = +28).
2. Swadesh Eidgah & As-Sunnah Relief Field directly WEST of Madrasatus Sunnah (X = -125, Y = +28, 120m long).
3. Central Avenue at Y = 0.0m passing between Madrasa (North) and Mosque (South).
4. Road 3/B at X = -20.0m running North from Central Avenue.
5. As-Sunnah Mosque Complex in South-East quadrant (X = +15, Y = -28).
6. China Field locked directly SOUTH of Mosque along the exact same vertical line (X = +15, Y = -155, 127m South).
7. South Connector Road from Central Avenue straight South to China Field along X = +15.
"""

import os
import re

MASTER_SCRIPT = os.path.abspath("scripts/generate_reunion_venue_master_production.py")

with open(MASTER_SCRIPT, "r", encoding="utf-8") as f:
    content = f.read()

# Let's inspect where PART 1 begins
part1_marker = "# PART 1: 40-FT CENTRAL AVENUE (MAIN SPINE) & ROAD 3/B T-JUNCTION"
part9_marker = "# PART 9: STUDIO LIGHTING & OPTIMIZED MULTI-ANGLE CAMERAS"

idx_part1 = content.find(part1_marker)
idx_part9 = content.find(part9_marker)

if idx_part1 == -1 or idx_part9 == -1:
    raise ValueError("Could not find PART 1 or PART 9 markers!")

# Back up to the line right before PART 1 banner
prefix = content[:content.rfind("# ====", 0, idx_part1)]
suffix = content[content.rfind("# ====", 0, idx_part9):]

new_parts_code = '''    # =========================================================================
    # PART 1: 40-FT CENTRAL AVENUE (MAIN SPINE) & ROAD 3/B T-JUNCTION
    # Google Maps Ground Truth: East-West spine passing between Madrasa & Mosque
    # =========================================================================
    print("1. Central Avenue Spine (Y=0.0m), Road 3/B T-Junction & South Sports Connector...")
    road_y = 0.0
    add_cube("Avenue_Asphalt_Road", (380.0, 12.2, 0.16), (-20.0, road_y, 0.05), material=mat_asphalt, collection=c_infra)
    
    # North curb split cleanly at Road 3/B junction (X = -24.0m to -16.0m)
    add_cube("Avenue_Curb_North_West", (186.0, 0.35, 0.28), (-117.0, road_y + 6.1, 0.15), material=mat_curb, collection=c_infra)
    add_cube("Avenue_Curb_North_East", (186.0, 0.35, 0.28), (77.0, road_y + 6.1, 0.15), material=mat_curb, collection=c_infra)
    # South curb split cleanly at South Connector junction leading to China Field (X = 11.0m to 19.0m)
    add_cube("Avenue_Curb_South_West", (221.0, 0.35, 0.28), (-99.5, road_y - 6.1, 0.15), material=mat_curb, collection=c_infra)
    add_cube("Avenue_Curb_South_East", (151.0, 0.35, 0.28), (94.5, road_y - 6.1, 0.15), material=mat_curb, collection=c_infra)
    
    # North sidewalk split cleanly at Road 3/B junction
    add_cube("Avenue_Sidewalk_North_West", (186.0, 2.6, 0.22), (-117.0, road_y + 7.4, 0.10), material=mat_paving, collection=c_infra)
    add_cube("Avenue_Sidewalk_North_East", (186.0, 2.6, 0.22), (77.0, road_y + 7.4, 0.10), material=mat_paving, collection=c_infra)
    # South sidewalk split cleanly at South Connector junction
    add_cube("Avenue_Sidewalk_South_West", (221.0, 2.6, 0.22), (-99.5, road_y - 7.4, 0.10), material=mat_paving, collection=c_infra)
    add_cube("Avenue_Sidewalk_South_East", (151.0, 2.6, 0.22), (94.5, road_y - 7.4, 0.10), material=mat_paving, collection=c_infra)
    
    # White dashed center lines on Central Avenue
    for i in range(32):
        cx = -160.0 + i * 10.5
        add_cube(f"Avenue_Dash_{i}", (4.5, 0.22, 0.02), (cx, road_y, 0.22), material=mat_white_line, collection=c_infra)

    # Road 3/B pedestrian crossing zebra stripes at North T-junction
    for z_i in range(7):
        zx = -23.0 + z_i * 1.0
        add_cube(f"Road3B_Zebra_{z_i}", (0.55, 3.0, 0.02), (zx, road_y + 4.6, 0.14), material=mat_white_line, collection=c_infra)

    # South Connector pedestrian crossing zebra stripes towards China Field
    for z_s in range(7):
        zx = 12.0 + z_s * 1.0
        add_cube(f"SouthConn_Zebra_{z_s}", (0.55, 3.0, 0.02), (zx, road_y - 4.6, 0.14), material=mat_white_line, collection=c_infra)

    # =========================================================================
    # PART 2: AS-SUNNAH FOUNDATION MOSQUE COMPLEX (SOUTH-EAST QUADRANT)
    # Real Google Maps Ground Truth: South of Central Avenue, East of Road 3/B
    # Exact Coordinates: X = +15.0m, Y = -28.0m | 32-Katha Grand Campus
    # =========================================================================
    print("2. As-Sunnah Mosque Complex (South-East Quadrant: X=+15m, Y=-28m)...")
    m_plinth_x, m_plinth_y = 15.0, -28.0
    add_cube("Mosque_Plinth", (66.0, 40.0, 1.2), (m_plinth_x, m_plinth_y, 0), material=mat_granite_dark, collection=c_mosque)
    add_cube("Mosque_Plinth_GrandSteps", (38.0, 4.0, 0.6), (m_plinth_x - 12.0, m_plinth_y + 20.0 - 2.0, 0), material=mat_granite_dark, collection=c_mosque)
    
    # West Wing: 4-Story Prayer Hall
    hall_x, hall_y = m_plinth_x - 17.0, m_plinth_y  # X = -2.0m, Y = -28.0m
    add_cube("Mosque_PrayerHall_Mass", (32.0, 26.0, 15.5), (hall_x, hall_y, 1.2), material=mat_stone_white, collection=c_mosque)
    add_cube("Mosque_WestWall_Flank", (2.2, 28.0, 16.0), (hall_x - 16.0, hall_y, 1.2), material=mat_stone_grey, collection=c_mosque)
    
    # 4 Grand Pointed Islamic Arches on North Facade (Facing Central Avenue)
    arch_spacing = 7.0
    arch_w, arch_h = 5.2, 11.5
    for i in range(4):
        ax = hall_x - 10.5 + i * arch_spacing
        ay = hall_y + 13.0  # North facade facing Central Avenue!
        build_pointed_arch(f"Mosque_ArchPortal_{i+1}", arch_w, arch_h, 2.0, (ax, ay, 1.2), material=mat_stone_white, collection=c_mosque)
        add_cube(f"Mosque_JaliScreen_{i+1}", (arch_w - 0.7, 0.15, arch_h - 1.2), (ax, ay - 1.0, 1.2), material=mat_bronze_jali, collection=c_mosque)
        add_cube(f"Mosque_ArchGlass_{i+1}", (arch_w - 0.8, 0.1, arch_h - 1.4), (ax, ay - 1.2, 1.2), material=mat_arch_glass, collection=c_mosque)
        add_cube(f"Mosque_EntranceDoor_{i+1}", (2.4, 0.3, 3.2), (ax, ay - 0.6, 1.2), material=mat_granite_dark, collection=c_mosque)
        
    # 4th-Floor Setback Terrace & Glass Pavilion
    add_cube("Mosque_Terrace_Deck", (30.0, 24.0, 0.35), (hall_x, hall_y, 16.7), material=mat_granite_dark, collection=c_mosque)
    add_cube("Mosque_Terrace_GlassRailing_N", (29.6, 0.1, 1.15), (hall_x, hall_y + 11.9, 17.05), material=mat_arch_glass, collection=c_mosque)
    add_cube("Mosque_Terrace_GlassRailing_S", (29.6, 0.1, 1.15), (hall_x, hall_y - 11.9, 17.05), material=mat_arch_glass, collection=c_mosque)
    add_cube("Mosque_Terrace_GlassRailing_W", (0.1, 23.6, 1.15), (hall_x - 14.9, hall_y, 17.05), material=mat_arch_glass, collection=c_mosque)
    add_cube("Mosque_Penthouse_GlassPavilion", (22.0, 16.0, 3.8), (hall_x, hall_y - 1.5, 17.05), material=mat_arch_glass, collection=c_mosque)
    add_cube("Mosque_Penthouse_FlatRoof", (23.2, 17.2, 0.4), (hall_x, hall_y - 1.5, 20.85), material=mat_stone_white, collection=c_mosque)
    add_cube("Mosque_Fascia_Header", (32.2, 0.8, 1.4), (hall_x, hall_y + 13.0, 15.5), material=mat_stone_grey, collection=c_mosque)

    # Monumental 42m Square Minaret
    min_x, min_y = m_plinth_x + 2.0, m_plinth_y + 3.0  # X = +17.0m, Y = -25.0m
    add_cube("Mosque_Minaret_LowerShaft", (5.0, 5.0, 27.0), (min_x, min_y, 1.2), material=mat_stone_white, collection=c_mosque)
    add_cube("Mosque_Minaret_LatticeCrown", (4.6, 4.6, 12.0), (min_x, min_y, 28.2), material=mat_bronze_jali, collection=c_mosque)
    add_cube("Mosque_Minaret_GlowingCore", (3.8, 3.8, 11.6), (min_x, min_y, 28.4), material=mat_minaret_glow, collection=c_mosque)
    add_cube("Mosque_Minaret_PyramidCap", (4.8, 4.8, 1.6), (min_x, min_y, 40.2), material=mat_stone_grey, collection=c_mosque)
    spire = add_cylinder("Mosque_Minaret_GoldSpire", radius=0.18, depth=2.5, location=(min_x, min_y, 41.8), vertices=12, material=mat_gold_spire, collection=c_mosque)

    # East Wing: 8-Story Islamic Center & Academic Tower
    acad_x, acad_y = m_plinth_x + 23.0, m_plinth_y  # X = +38.0m, Y = -28.0m
    add_cube("IslamicCenter_MainTower", (20.0, 24.0, 28.0), (acad_x, acad_y, 1.2), material=mat_stone_white, collection=c_mosque)
    add_cube("IslamicCenter_GlassCurtain", (18.0, 0.15, 25.0), (acad_x, acad_y + 12.05, 3.0), material=mat_arch_glass, collection=c_mosque)
    for flr in range(1, 8):
        lz = 1.2 + flr * 3.5
        add_cube(f"IslamicCenter_Louver_{flr}", (18.6, 0.85, 0.18), (acad_x, acad_y + 12.4, lz), material=mat_bronze_jali, collection=c_mosque)
    add_cube("IslamicCenter_AngledRoof", (21.0, 25.0, 0.8), (acad_x, acad_y, 29.2), material=mat_stone_grey, collection=c_mosque)

    # Royal Palm Trees along Mosque Front Promenade on Central Avenue South Sidewalk
    for i in range(7):
        px = -10.0 + i * 9.5
        build_palm_tree(f"Mosque_Avenue_Palm_{i}", (px, road_y - 8.5, 0.12), scale=1.05, collection=c_infra, trunk_mat=mat_palm_trunk, frond_mat=mat_palm_frond)

    # =========================================================================
    # PART 3: ROAD 3/B, MADRASATUS SUNNAH & WEST EIDGAH FIELD (NORTH-WEST QUADRANT)
    # Real Google Maps Ground Truth:
    # 1. Madrasatus Sunnah in North-West quadrant (X = -45m, Y = +28m)
    # 2. Swadesh Eidgah & As-Sunnah Relief Field directly WEST of Madrasa (X = -125m, Y = +28m)
    # =========================================================================
    print("3. Road 3/B Corridor, Madrasatus Sunnah Campus & Western Eidgah/Relief Field...")
    
    # 3.1 Road 3/B Asphalt Sector Road (8m wide connecting Central Ave North to Road 4)
    r3b_w = 8.0
    r3b_x = -20.0
    r3b_y_start = road_y + 6.1  # +6.1m
    r3b_y_end = 58.0  # Road 4
    r3b_len = r3b_y_end - r3b_y_start  # 51.9m
    r3b_center_y = (r3b_y_start + r3b_y_end) / 2.0  # 32.05m

    # Seamless asphalt road surface
    add_cube("Road3B_Asphalt_Road", (r3b_w, r3b_len, 0.16), (r3b_x, r3b_center_y, 0.05), material=mat_asphalt, collection=c_infra)
    # West and East curbs along Road 3/B
    add_cube("Road3B_Curb_West", (0.35, r3b_len, 0.28), (r3b_x - r3b_w / 2, r3b_center_y, 0.15), material=mat_curb, collection=c_infra)
    add_cube("Road3B_Curb_East", (0.35, r3b_len, 0.28), (r3b_x + r3b_w / 2, r3b_center_y, 0.15), material=mat_curb, collection=c_infra)
    # Sidewalks flanking Road 3/B
    add_cube("Road3B_Sidewalk_West", (2.2, r3b_len, 0.22), (r3b_x - r3b_w / 2 - 1.25, r3b_center_y, 0.10), material=mat_paving, collection=c_infra)
    add_cube("Road3B_Sidewalk_East", (2.2, r3b_len, 0.22), (r3b_x + r3b_w / 2 + 1.25, r3b_center_y, 0.10), material=mat_paving, collection=c_infra)

    # Road 3/B Center White Dashed Lines
    for d_idx in range(6):
        dash_y = r3b_y_start + 4.0 + d_idx * 8.0
        add_cube(f"Road3B_Dash_{d_idx}", (0.22, 4.0, 0.02), (r3b_x, dash_y, 0.22), material=mat_white_line, collection=c_infra)

    # Road 3/B Avenue Trees along East Sidewalk
    for t_idx in range(3):
        ty = 16.0 + t_idx * 16.0
        build_palm_tree(f"Road3B_Tree_{t_idx}", (r3b_x + r3b_w / 2 + 2.8, ty, 0.10), scale=0.88, collection=c_infra, trunk_mat=mat_palm_trunk, frond_mat=mat_palm_frond)

    # 3.2 Madrasatus Sunnah Campus (Plot 2/4/6, Block-C)
    mad_x, mad_y = -45.0, 28.0
    # Plinth base
    add_cube("Madrasa_Plinth", (36.0, 30.0, 0.8), (mad_x, mad_y, 0), material=mat_granite_dark, collection=c_madrasa)
    # 4-Story Academic Wings
    add_cube("Madrasa_NorthWing", (32.0, 7.5, 15.0), (mad_x, mad_y + 11.25, 0.8), material=mat_stone_white, collection=c_madrasa)
    add_cube("Madrasa_SouthWing", (32.0, 7.5, 15.0), (mad_x, mad_y - 11.25, 0.8), material=mat_stone_white, collection=c_madrasa)
    add_cube("Madrasa_WestWing", (7.5, 30.0, 15.0), (mad_x - 14.25, mad_y, 0.8), material=mat_stone_white, collection=c_madrasa)
    # Courtyard
    add_cube("Madrasa_Courtyard", (20.0, 15.0, 0.1), (mad_x + 3.0, mad_y, 0.85), material=mat_paving, collection=c_madrasa)
    for c_idx in range(7):
        cx = mad_x - 7.0 + c_idx * 3.0
        add_cylinder(f"Madrasa_Colonnade_{c_idx}", radius=0.24, depth=3.5, location=(cx, mad_y - 6.0, 0.8), vertices=8, material=mat_stone_grey, collection=c_madrasa)

    # Madrasatus Sunnah Entrance Gate Arch facing East directly onto Road 3/B
    add_cube("Madrasa_Gate_Pillar_L", (0.8, 0.8, 4.2), (mad_x + 18.0, mad_y - 3.5, 0), material=mat_stone_white, collection=c_madrasa)
    add_cube("Madrasa_Gate_Pillar_R", (0.8, 0.8, 4.2), (mad_x + 18.0, mad_y + 3.5, 0), material=mat_stone_white, collection=c_madrasa)
    add_cube("Madrasa_Gate_Header", (0.9, 8.2, 0.8), (mad_x + 18.0, mad_y, 4.2), material=mat_stone_white, collection=c_madrasa)

    # 3.3 Swadesh Eidgah & As-Sunnah Relief Field (Directly WEST of Madrasa, extending along North of Central Ave)
    # Google Maps Reference: স্বদেশ ঈদগাহ এবং খেলার মাঠ + আস সুন্নাহ ত্রাণ কার্যক্রম মাঠ
    # Dimensions: 120m long (East-West) x 32m wide (North-South)
    field_w, field_d = 120.0, 32.0
    field_x, field_y = -125.0, 28.0  # Center: X = -125.0m, Y = +28.0m (Starts from Madrasa west wall at X=-65m to X=-185m)
    add_cube("Madrasa_West_Eidgah_Relief_Field", (field_w, field_d, 0.12), (field_x, field_y, 0.04), material=mat_sports_turf, collection=c_madrasa)
    # White regulation chalk boundary line
    add_cube("Eidgah_Field_Chalk_Line", (field_w - 4.0, field_d - 4.0, 0.02), (field_x, field_y, 0.11), material=mat_white_line, collection=c_madrasa)
    
    # Swadesh Eidgah Mihrab & Boundary Wall on West end
    add_cube("Eidgah_West_Mihrab_Wall", (0.6, 28.0, 2.8), (field_x - field_w / 2 + 0.5, field_y, 0.1), material=mat_stone_white, collection=c_madrasa)
    add_cube("Eidgah_Mihrab_Arch", (1.2, 4.0, 3.8), (field_x - field_w / 2 + 0.6, field_y, 0.1), material=mat_stone_grey, collection=c_madrasa)
    
    # As-Sunnah Relief Operations Structured Tents & Aid Hub
    mat_relief_tent = create_pbr_material("Relief_Tent_White", (0.96, 0.96, 0.96, 1.0), roughness=0.35)
    for ti in range(4):
        tx = field_x - 30.0 + ti * 16.0
        ty = field_y + 8.0
        add_cube(f"Relief_Supply_Tent_{ti}", (10.0, 7.0, 3.2), (tx, ty, 0.1), material=mat_relief_tent, collection=c_madrasa)
    
    # Sports Goalposts on East and West ends of the field
    mat_goal_white = create_pbr_material("Sports_Goal_White", (0.95, 0.95, 0.95, 1.0), metallic=0.7, roughness=0.3)
    add_cube("Eidgah_Goalpost_East", (0.2, 7.32, 2.44), (field_x + field_w / 2 - 4.0, field_y - 4.0, 0.1), material=mat_goal_white, collection=c_madrasa)
    add_cube("Eidgah_Goalpost_West", (0.2, 7.32, 2.44), (field_x - field_w / 2 + 6.0, field_y - 4.0, 0.1), material=mat_goal_white, collection=c_madrasa)

    # Perimeter Hedge and Greenery along Central Avenue North Sidewalk
    for hi in range(12):
        hx = -180.0 + hi * 10.0
        add_cube(f"Eidgah_Border_Hedge_{hi}", (9.2, 1.2, 1.2), (hx, road_y + 9.5, 0.1), material=mat_plot_hedge, collection=c_madrasa)

    # =========================================================================
    # PART 4: CHINA FIELD (CHINESE SPORTS CLUB TOURNAMENT ARENA)
    # Real Google Maps Ground Truth: Exactly LOCKED SOUTH of As-Sunnah Mosque Complex!
    # Vertical Axis: Same X = +15.0m line | Distance: ~127m South (Y = -155.0m)
    # Plus Code: QFQ6+R6 | Exact Coords: 23.789458° N, 90.460421° E
    # =========================================================================
    print("4. China Field Sports Arena (LOCKED SOJA SOUTH OF MOSQUE: X=+15m, Y=-155m)...")
    cf_x, cf_y = 15.0, -155.0
    cf_w, cf_d = 115.0, 75.0
    add_cube("ChinaField_Turf_Pitch", (cf_w, cf_d, 0.12), (cf_x, cf_y, 0.04), material=mat_sports_turf, collection=c_chinafield)
    add_cube("ChinaField_Cricket_ClayPitch", (22.56, 3.05, 0.14), (cf_x, cf_y, 0.05), material=mat_pitch_clay, collection=c_chinafield)
    
    # Boundary Fence with North entrance gate opening
    fence_h = 4.5
    gate_w = 10.0
    add_cube("ChinaField_Fence_N_West", ((cf_w - gate_w) / 2, 0.15, fence_h), (cf_x - (cf_w + gate_w) / 4, cf_y + cf_d / 2, 0.1), material=mat_fence_green, collection=c_chinafield)
    add_cube("ChinaField_Fence_N_East", ((cf_w - gate_w) / 2, 0.15, fence_h), (cf_x + (cf_w + gate_w) / 4, cf_y + cf_d / 2, 0.1), material=mat_fence_green, collection=c_chinafield)
    add_cube("ChinaField_Fence_S", (cf_w, 0.15, fence_h), (cf_x, cf_y - cf_d / 2, 0.1), material=mat_fence_green, collection=c_chinafield)
    add_cube("ChinaField_Fence_E", (0.15, cf_d, fence_h), (cf_x + cf_w / 2, cf_y, 0.1), material=mat_fence_green, collection=c_chinafield)
    add_cube("ChinaField_Fence_W", (0.15, cf_d, fence_h), (cf_x - cf_w / 2, cf_y, 0.1), material=mat_fence_green, collection=c_chinafield)

    # 4 Corner Stadium Floodlight Towers
    c_corners = [
        ("NW", cf_x - cf_w / 2 - 2.5, cf_y + cf_d / 2 + 2.5),
        ("NE", cf_x + cf_w / 2 + 2.5, cf_y + cf_d / 2 + 2.5),
        ("SW", cf_x - cf_w / 2 - 2.5, cf_y - cf_d / 2 - 2.5),
        ("SE", cf_x + cf_w / 2 + 2.5, cf_y - cf_d / 2 - 2.5),
    ]
    for c_name, tx, ty in c_corners:
        build_stadium_floodlight_tower(f"ChinaField_Tower_{c_name}", (tx, ty, 0.1), height=22.0, collection=c_chinafield, steel_mat=mat_steel_tower, light_mat=mat_floodlight_led)

    # Team Dugouts on North side facing the field
    add_cube("ChinaField_Dugout_West", (12.0, 3.0, 2.4), (cf_x - 22.0, cf_y + cf_d / 2 + 2.2, 0.1), material=mat_fence_green, collection=c_chinafield)
    add_cube("ChinaField_Dugout_East", (12.0, 3.0, 2.4), (cf_x + 22.0, cf_y + cf_d / 2 + 2.2, 0.1), material=mat_fence_green, collection=c_chinafield)

    # North Main Entrance Gate Arch facing Central Avenue
    add_cube("ChinaField_Gate_Pillar_L", (1.0, 1.0, 4.5), (cf_x - 4.5, cf_y + cf_d / 2, 0), material=mat_stone_white, collection=c_chinafield)
    add_cube("ChinaField_Gate_Pillar_R", (1.0, 1.0, 4.5), (cf_x + 4.5, cf_y + cf_d / 2, 0), material=mat_stone_white, collection=c_chinafield)
    add_cube("ChinaField_Gate_Header", (10.2, 1.1, 1.0), (cf_x, cf_y + cf_d / 2, 4.5), material=mat_stone_white, collection=c_chinafield)

    # Authentic Chinese Sports Club Indoor Sports Shed / Hangar on East Side (as seen on Google Satellite)
    mat_shed_white = create_pbr_material("ChinaField_Indoor_Shed", (0.92, 0.92, 0.94, 1.0), roughness=0.45)
    mat_shed_roof = create_pbr_material("ChinaField_Shed_Roof", (0.75, 0.78, 0.82, 1.0), metallic=0.7, roughness=0.35)
    add_cube("ChinaField_Indoor_Sports_Building", (20.0, 42.0, 8.5), (cf_x + cf_w / 2 + 12.0, cf_y, 0.1), material=mat_shed_white, collection=c_chinafield)
    add_cube("ChinaField_Indoor_Sports_Roof", (21.2, 43.0, 1.8), (cf_x + cf_w / 2 + 12.0, cf_y, 8.6), material=mat_shed_roof, collection=c_chinafield)

    # South Connector Road connecting Central Avenue South to China Field North Entrance
    # Straight vertical asphalt corridor along X = +15.0m!
    sc_start_y = road_y - 6.1  # -6.1m
    sc_end_y = cf_y + cf_d / 2  # -117.5m
    sc_len = abs(sc_end_y - sc_start_y)  # 111.4m
    sc_cy = (sc_start_y + sc_end_y) / 2.0  # -61.8m
    
    add_cube("SouthConnector_Asphalt_Road", (8.0, sc_len, 0.16), (cf_x, sc_cy, 0.05), material=mat_asphalt, collection=c_infra)
    add_cube("SouthConnector_Curb_West", (0.35, sc_len, 0.28), (cf_x - 4.0, sc_cy, 0.15), material=mat_curb, collection=c_infra)
    add_cube("SouthConnector_Curb_East", (0.35, sc_len, 0.28), (cf_x + 4.0, sc_cy, 0.15), material=mat_curb, collection=c_infra)
    add_cube("SouthConnector_Sidewalk_West", (2.0, sc_len, 0.22), (cf_x - 5.2, sc_cy, 0.10), material=mat_paving, collection=c_infra)
    add_cube("SouthConnector_Sidewalk_East", (2.0, sc_len, 0.22), (cf_x + 5.2, sc_cy, 0.10), material=mat_paving, collection=c_infra)

    # Avenue Trees along South Connector Walkway
    for sc_i in range(6):
        sc_y = -20.0 - sc_i * 16.0
        build_palm_tree(f"SouthConnector_Tree_{sc_i}", (cf_x - 6.8, sc_y, 0.10), scale=0.88, collection=c_infra, trunk_mat=mat_palm_trunk, frond_mat=mat_palm_frond)

    # =========================================================================
    # PART 5: REUNION FESTIVAL PROMENADE & LAKEFRONT FAIR
    # Sweeping Curved Walkway, Stylized Trees, Booths, Retro Trucks, Crowd & Stage
    # Positioned East of Mosque (X = 65m to 120m) connecting Central Ave to Lake
    # =========================================================================
    print("5. Reunion Festival Promenade & Fair (East of Mosque)...")
    
    # 5.1 Smooth Curved Pedestrian Ribbon Walkway
    mesh_prom = bpy.data.meshes.new("Festival_Promenade_Walkway_Mesh")
    obj_prom = bpy.data.objects.new("Festival_Promenade_Walkway", mesh_prom)
    c_festival.objects.link(obj_prom)
    bm_p = bmesh.new()
    
    path_pts = [
        Vector((60.0, road_y + 8.0, 0.15)),
        Vector((66.0, 16.0, 0.15)),
        Vector((74.0, 24.0, 0.15)),
        Vector((86.0, 26.0, 0.15)),
        Vector((98.0, 20.0, 0.15)),
        Vector((106.0, 10.0, 0.15)),
        Vector((110.0, -4.0, 0.15)),
        Vector((106.0, -18.0, 0.15)),
        Vector((96.0, -26.0, 0.15)),
        Vector((84.0, -28.0, 0.15)),
    ]
    path_w = 5.6
    for i in range(len(path_pts) - 1):
        p1, p2 = path_pts[i], path_pts[i+1]
        dir_vec = (p2 - p1).normalized()
        perp = Vector((-dir_vec.y, dir_vec.x, 0)) * (path_w / 2.0)
        vl1 = bm_p.verts.new(p1 - perp); vr1 = bm_p.verts.new(p1 + perp)
        vl2 = bm_p.verts.new(p2 - perp); vr2 = bm_p.verts.new(p2 + perp)
        bm_p.faces.new([vl1, vr1, vr2, vl2])
    bm_p.to_mesh(mesh_prom); bm_p.free()
    obj_prom.data.materials.append(mat_paving)

    # 5.2 Clustered Stylized Trees Framing the Outer Curve of the Path
    tree_locs = [
        (62.0, 24.0, 1.1),
        (72.0, 32.0, 1.15),
        (88.0, 34.0, 1.2),
        (104.0, 28.0, 1.1),
        (116.0, 14.0, 1.25),
        (118.0, -6.0, 1.05),
        (112.0, -22.0, 1.15),
    ]
    for idx, (tx, ty, ts) in enumerate(tree_locs):
        build_stylized_tree(f"Promenade_Tree_{idx}", (tx, ty, 0.1), scale=ts, collection=c_festival, trunk_mat=mat_tree_bark, foliage_mats=mat_tree_leaves)

    # 5.3 Event Vendor Booths along Promenade
    b1 = build_event_tent_booth("Booth_Registration", (70.0, 12.0, 0.18), (0.08, 0.16, 0.38, 1.0), style='pitched', collection=c_festival)
    b1.rotation_euler = Euler((0, 0, math.radians(-45)), 'XYZ')
    
    b2 = build_event_tent_booth("Booth_Batch04", (78.0, 18.0, 0.18), (0.12, 0.28, 0.65, 1.0), style='slanted', collection=c_festival)
    b2.rotation_euler = Euler((0, 0, math.radians(-30)), 'XYZ')
    
    b3 = build_event_tent_booth("Booth_Souvenirs", (88.0, 18.0, 0.18), (0.92, 0.88, 0.78, 1.0), style='slanted', collection=c_festival)
    b3.rotation_euler = Euler((0, 0, math.radians(0)), 'XYZ')
    
    b4 = build_event_tent_booth("Booth_Yearbook", (98.0, 12.0, 0.18), (0.28, 0.40, 0.55, 1.0), style='pitched', collection=c_festival)
    b4.rotation_euler = Euler((0, 0, math.radians(35)), 'XYZ')

    # Dedicated Restroom (WC) Pavilion
    build_restroom_wc("Restroom_Promenade_WC", (72.0, -10.0, 0.18), collection=c_festival)

    # Vintage Retro Food Trucks along Path
    t1 = build_vintage_food_truck("Truck_KacchiExpress", (102.0, 2.0, 0.18), (0.55, 0.82, 0.72, 1.0), roof_color=(0.96, 0.96, 0.92, 1.0), style='rounded', collection=c_festival)
    t1.rotation_euler = Euler((0, 0, math.radians(110)), 'XYZ')
    
    t2 = build_vintage_food_truck("Truck_TraditionalChai", (102.0, -12.0, 0.18), (0.48, 0.75, 0.92, 1.0), roof_color=(0.98, 0.98, 0.98, 1.0), style='rounded', collection=c_festival)
    t2.rotation_euler = Euler((0, 0, math.radians(98)), 'XYZ')

    # Promenade Lampposts
    build_lamppost("Promenade_Lamp_Foreground", (68.0, 6.0, 0.15), collection=c_festival)
    build_lamppost("Promenade_Lamp_Mid", (88.0, 12.0, 0.15), collection=c_festival)
    build_lamppost("Promenade_Lamp_Far", (96.0, -6.0, 0.15), collection=c_festival)

    # 5.9 Reunion Main Concert Stage
    stage_x, stage_y = 90.0, -42.0
    mat_truss = create_pbr_material("Truss_Steel", (0.25, 0.26, 0.28, 1.0), metallic=0.9, roughness=0.25)
    mat_led_screen = create_pbr_material("Stage_LED_Backdrop", (0.05, 0.05, 0.1, 1.0), emission_color=(0.1, 0.55, 0.95, 1.0), emission_strength=5.5)
    mat_stage_banner = create_pbr_material("Stage_RedBanner", (0.85, 0.15, 0.18, 1.0), roughness=0.4)
    
    add_cube("Stage_MainDeck", (18.0, 10.0, 1.6), (stage_x, stage_y, 0.15), material=mat_granite_dark, collection=c_festival)
    add_cube("Stage_TrussCanopy", (18.8, 10.8, 0.4), (stage_x, stage_y, 9.2), material=mat_truss, collection=c_festival)
    for px, py in [(-9.0, -5.0), (9.0, -5.0), (-9.0, 5.0), (9.0, 5.0)]:
        add_cylinder(f"Stage_TrussPillar_{px}_{py}", radius=0.18, depth=7.6, location=(stage_x + px, stage_y + py, 1.75), material=mat_truss, collection=c_festival)
    add_cube("Stage_LED_Screen", (16.0, 0.25, 6.0), (stage_x, stage_y - 4.8, 2.8), material=mat_led_screen, collection=c_festival)
    add_cube("Stage_SpeakerArray_L", (1.2, 1.0, 4.2), (stage_x - 10.2, stage_y + 4.5, 3.2), material=mat_granite_dark, collection=c_festival)
    add_cube("Stage_SpeakerArray_R", (1.2, 1.0, 4.2), (stage_x + 10.2, stage_y + 4.5, 3.2), material=mat_granite_dark, collection=c_festival)
    
    # 5.10 Dense Festival Crowd in Front of the Stage
    crowd_colors = [
        create_pbr_material("Mat_Att_Red", (0.85, 0.22, 0.22, 1.0), roughness=0.55),
        create_pbr_material("Mat_Att_Cyan", (0.18, 0.65, 0.85, 1.0), roughness=0.55),
        create_pbr_material("Mat_Att_Gold", (0.92, 0.72, 0.18, 1.0), roughness=0.55),
        create_pbr_material("Mat_Att_Green", (0.18, 0.68, 0.35, 1.0), roughness=0.55),
        create_pbr_material("Mat_Att_Purple", (0.58, 0.24, 0.72, 1.0), roughness=0.55),
        create_pbr_material("Mat_Att_White", (0.95, 0.95, 0.95, 1.0), roughness=0.50),
    ]
    random.seed(42)
    for row in range(6):
        for col in range(14):
            cx = stage_x - 12.0 + col * 1.8 + (row % 2) * 0.9 + random.uniform(-0.25, 0.25)
            cy = stage_y + 8.5 + row * 1.6 + random.uniform(-0.2, 0.2)
            c_mat = crowd_colors[(row * 14 + col) % len(crowd_colors)]
            h = random.uniform(1.65, 1.85)
            att = add_cylinder(f"Crowd_Attendee_{row}_{col}", radius=0.22, depth=h, location=(cx, cy, 0.15), vertices=8, material=c_mat, collection=c_festival)

    # Festoon Garlands Strung Over Crowd
    build_festoon_garland("Festoon_Crowd_1", Vector((stage_x - 14.0, stage_y + 8.0, 0.15)), Vector((stage_x + 14.0, stage_y + 8.0, 0.15)), num_bulbs=8, collection=c_festival, bulb_mat=mat_festoon_bulb, wire_mat=mat_festoon_post)
    build_festoon_garland("Festoon_Crowd_2", Vector((stage_x - 14.0, stage_y + 14.0, 0.15)), Vector((stage_x + 14.0, stage_y + 14.0, 0.15)), num_bulbs=8, collection=c_festival, bulb_mat=mat_festoon_bulb, wire_mat=mat_festoon_post)

    # =========================================================================
    # PART 6: KASHFUL & KASHBON (কাশফুল / কাশবন - SACCHARUM SPONTANEUM)
    # Vast Northern & Eastern Open Fields of Sunvalley Block-C
    # =========================================================================
    print("6. Generating Kashful (কাশবন)...")
    random.seed(2026)
    for x_pos in range(40, 145, 8):
        for y_pos in range(45, 80, 8):
            jit_x = x_pos + random.uniform(-2.0, 2.0)
            jit_y = y_pos + random.uniform(-2.0, 2.0)
            s_scale = random.uniform(0.9, 1.25)
            build_kashful_clump(f"Kashful_North_{int(x_pos)}_{int(y_pos)}", (jit_x, jit_y, 0.05), scale=s_scale, collection=c_kashbon, reed_mat=mat_kash_reed, plume_mat=mat_kash_plume)

    # =========================================================================
    # PART 7: NORTH VEHICLE PARKING GROUND (X=-10m, Y=+58m along Road 4)
    # =========================================================================
    print("7. North Parking Ground...")
    park_x, park_y = -10.0, 58.0
    mat_gravel = create_pbr_material("Parking_Gravel", (0.55, 0.54, 0.52, 1.0), roughness=0.85)
    add_cube("Parking_Ground_Surface", (60.0, 30.0, 0.15), (park_x, park_y + 18.0, 0.05), material=mat_gravel, collection=c_parking)
    
    mat_car_colors = [
        create_pbr_material("Car_Silver", (0.85, 0.85, 0.88, 1.0), metallic=0.9, roughness=0.2),
        create_pbr_material("Car_Navy", (0.05, 0.12, 0.35, 1.0), metallic=0.85, roughness=0.25),
        create_pbr_material("Car_White", (0.95, 0.95, 0.95, 1.0), roughness=0.3),
        create_pbr_material("Car_Burgundy", (0.55, 0.08, 0.12, 1.0), metallic=0.75, roughness=0.25)
    ]
    for row in range(2):
        for col in range(6):
            cx = park_x - 20.0 + col * 7.5
            cy = park_y + 10.0 + row * 16.0
            add_cube(f"ParkBay_Line_{row}_{col}", (0.15, 5.0, 0.02), (cx + 3.0, cy, 0.21), material=mat_white_line, collection=c_parking)
            c_mat = mat_car_colors[(row * 6 + col) % len(mat_car_colors)]
            add_cube(f"ParkedVehicle_{row}_{col}", (4.5, 2.1, 1.4), (cx, cy, 0.2), material=c_mat, collection=c_parking)

    # =========================================================================
    # PART 8: GOOGLE MAPS SURROUNDING INFRASTRUCTURE & URBAN CONTEXT
    # =========================================================================
    print("8. Google Maps Surrounding Infrastructure & Urban Context...")

    # 8.1 West Central Avenue Grand Entrance Portal & Security Checkpost
    build_grand_entrance_portal(
        "Sunvalley_BlockC_WestPortal",
        location=Vector((-95.0, road_y, 0)),
        collection=c_surroundings,
        stone_mat=mat_portal_stone,
        arch_mat=mat_stone_white,
        sign_mat=mat_highway_green,
        barrier_mat_r=mat_barrier_red,
        barrier_mat_w=mat_barrier_white,
        cabin_mat=mat_security_cabin,
        roof_mat=mat_cabin_roof,
        glass_mat=mat_arch_glass
    )

    # 8.2 Road 4 (North Boundary Road) & Junction with Road 3/B
    r4_w = 7.5
    r4_y = 58.0
    r4_x_start = -85.0
    r4_x_end = 65.0
    r4_len = r4_x_end - r4_x_start  # 150m
    r4_center_x = (r4_x_start + r4_x_end) / 2.0  # -10.0m
    add_cube("Road4_Asphalt_Road", (r4_len, r4_w, 0.16), (r4_center_x, r4_y, 0.05), material=mat_asphalt, collection=c_surroundings)
    add_cube("Road4_Curb_North", (r4_len, 0.35, 0.28), (r4_center_x, r4_y + r4_w/2.0, 0.15), material=mat_curb, collection=c_surroundings)
    add_cube("Road4_Curb_South", (r4_len, 0.35, 0.28), (r4_center_x, r4_y - r4_w/2.0, 0.15), material=mat_curb, collection=c_surroundings)
    for d4_i in range(14):
        d4_x = r4_x_start + 6.0 + d4_i * 10.0
        add_cube(f"Road4_Dash_{d4_i}", (4.5, 0.22, 0.02), (d4_x, r4_y, 0.22), material=mat_white_line, collection=c_surroundings)

    # 8.3 4-Way Intersection Overhead Wayfinding Gantry
    build_overhead_gantry(
        "Intersection_Wayfinding_Gantry",
        location=Vector((-4.0, road_y, 0)),
        span=16.0,
        clearance=5.8,
        collection=c_surroundings,
        truss_mat=mat_truss,
        sign_mat=mat_highway_green,
        text_mat=mat_sign_white
    )

    # 8.4 Modern LED Streetlight Network
    ca_north_x = [-140.0, -115.0, -90.0, -65.0, -40.0, 0.0, 25.0, 50.0, 75.0, 100.0, 125.0, 150.0]
    for idx, sx in enumerate(ca_north_x):
        build_modern_streetlight(f"Streetlight_CA_North_{idx}", location=Vector((sx, road_y + 7.4, 0.1)), rotation_z=math.pi, collection=c_surroundings, steel_mat=mat_streetlight_steel, light_mat=mat_streetlight_led)

    ca_south_x = [-140.0, -115.0, -90.0, -65.0, -40.0, -15.0, 35.0, 60.0, 85.0, 110.0, 135.0, 150.0]
    for idx, sx in enumerate(ca_south_x):
        build_modern_streetlight(f"Streetlight_CA_South_{idx}", location=Vector((sx, road_y - 7.4, 0.1)), rotation_z=0.0, collection=c_surroundings, steel_mat=mat_streetlight_steel, light_mat=mat_streetlight_led)

    # Road 3/B Streetlights
    for idx, sy in enumerate([18.0, 36.0, 50.0]):
        build_modern_streetlight(f"Streetlight_R3B_East_{idx}", location=Vector((r3b_x + r3b_w/2.0 + 1.2, sy, 0.1)), rotation_z=math.pi/2.0, collection=c_surroundings, steel_mat=mat_streetlight_steel, light_mat=mat_streetlight_led)

    # South Connector Road Streetlights
    for idx, sy in enumerate([-30.0, -55.0, -80.0, -105.0]):
        build_modern_streetlight(f"Streetlight_SC_West_{idx}", location=Vector((cf_x - 5.2, sy, 0.1)), rotation_z=-math.pi/2.0, collection=c_surroundings, steel_mat=mat_streetlight_steel, light_mat=mat_streetlight_led)
        build_modern_streetlight(f"Streetlight_SC_East_{idx}", location=Vector((cf_x + 5.2, sy, 0.1)), rotation_z=math.pi/2.0, collection=c_surroundings, steel_mat=mat_streetlight_steel, light_mat=mat_streetlight_led)

    # Road 4 Streetlights
    for idx, sx in enumerate([-75.0, -50.0, -25.0, 0.0, 25.0, 50.0]):
        build_modern_streetlight(f"Streetlight_R4_{idx}", location=Vector((sx, r4_y + r4_w/2.0 + 0.8, 0.1)), rotation_z=math.pi, collection=c_surroundings, steel_mat=mat_streetlight_steel, light_mat=mat_streetlight_led)

    # 8.5 Sunvalley Lake & Waterfront Promenade
    build_sunvalley_lake(
        "Sunvalley_Eastern_Lake",
        bounds=(150.0, 192.0, -90.0, 48.0),
        collection=c_surroundings,
        water_mat=mat_lake_water,
        riprap_mat=mat_riprap_stone,
        boardwalk_mat=mat_boardwalk_timber,
        railing_mat=mat_boardwalk_railing,
        bollard_mat=mat_bollard_steel,
        light_mat=mat_bollard_glow
    )

    # 8.6 Block C Demarcated Residential Plots
    build_housing_plot_boundary("Plot_01_BlockC", origin=(-65.0, -60.0), size=(45.0, 36.0), collection=c_surroundings, pillar_mat=mat_plot_pillar, hedge_mat=mat_plot_hedge)
    build_housing_plot_boundary("Plot_03_BlockC", origin=(30.0, -60.0), size=(45.0, 36.0), collection=c_surroundings, pillar_mat=mat_plot_pillar, hedge_mat=mat_plot_hedge)
    build_housing_plot_boundary("Plot_07_BlockC", origin=(55.0, 12.0), size=(40.0, 30.0), collection=c_surroundings, pillar_mat=mat_plot_pillar, hedge_mat=mat_plot_hedge)

    # 8.7 Sidewalk Amenities
    for b_idx, bx in enumerate([-60.0, 35.0, 85.0]):
        build_park_bench(f"Avenue_Bench_North_{b_idx}", location=Vector((bx, road_y + 7.4, 0.1)), rotation_z=0.0, collection=c_surroundings, wood_mat=mat_bench_wood, iron_mat=mat_cast_iron)
    for b_idx, bx in enumerate([-58.0, 40.0, 90.0]):
        build_park_bench(f"Avenue_Bench_South_{b_idx}", location=Vector((bx, road_y - 7.4, 0.1)), rotation_z=math.pi, collection=c_surroundings, wood_mat=mat_bench_wood, iron_mat=mat_cast_iron)

    # =========================================================================
    # PART 8.8: AS-SUNNAH SKILL DEVELOPMENT INSTITUTE (BLOCK-D CAMPUS) & SHADHINATA SHARANI
    # Real Google Maps Ground Truth: Block-D, Plot U-4, Road 10, Shadhinata Sharani
    # Exact Coordinates: 23.782586° N, 90.461088° E | ~350m South-West of Mosque
    # =========================================================================
    print("8.8 As-Sunnah Skill Development Institute (Block-D Campus) & Shadhinata Sharani Road 10...")

    ss_start = Vector((-95.0, road_y - 6.1, 0))
    ss_end = Vector((-185.0, -102.0, 0))
    ss_delta = ss_end - ss_start
    ss_len = ss_delta.length
    ss_mid = (ss_start + ss_end) / 2.0
    ss_angle = math.atan2(ss_delta.y, ss_delta.x)

    # Road 10 Asphalt Bed
    ss_road = add_cube("ShadhinataSharani_Asphalt", (ss_len, 8.0, 0.16), (ss_mid.x, ss_mid.y, 0.05), material=mat_asphalt, collection=c_skill_institute)
    ss_road.rotation_euler = Euler((0, 0, ss_angle), 'XYZ')

    # Road 10 Curbs
    ss_curb_l = add_cube("ShadhinataSharani_Curb_L", (ss_len, 0.35, 0.28), (ss_mid.x - math.sin(ss_angle)*4.0, ss_mid.y + math.cos(ss_angle)*4.0, 0.15), material=mat_curb, collection=c_skill_institute)
    ss_curb_l.rotation_euler = Euler((0, 0, ss_angle), 'XYZ')
    ss_curb_r = add_cube("ShadhinataSharani_Curb_R", (ss_len, 0.35, 0.28), (ss_mid.x + math.sin(ss_angle)*4.0, ss_mid.y - math.cos(ss_angle)*4.0, 0.15), material=mat_curb, collection=c_skill_institute)
    ss_curb_r.rotation_euler = Euler((0, 0, ss_angle), 'XYZ')

    # Road 10 Center White Dashes
    num_dashes = int(ss_len // 10.0)
    for di in range(num_dashes):
        t = (di + 0.5) / num_dashes
        d_pos = ss_start + ss_delta * t
        d_obj = add_cube(f"ShadhinataSharani_Dash_{di}", (4.5, 0.22, 0.02), (d_pos.x, d_pos.y, 0.22), material=mat_white_line, collection=c_skill_institute)
        d_obj.rotation_euler = Euler((0, 0, ss_angle), 'XYZ')

    # Streetlights along Shadhinata Sharani
    for sli in range(4):
        t = (sli + 0.5) / 4.0
        sl_pos = ss_start + ss_delta * t
        sl_loc = Vector((sl_pos.x - math.sin(ss_angle)*4.8, sl_pos.y + math.cos(ss_angle)*4.8, 0.1))
        build_modern_streetlight(f"Streetlight_Shadhinata_{sli}", location=sl_loc, rotation_z=ss_angle - math.pi/2.0, collection=c_skill_institute, steel_mat=mat_streetlight_steel, light_mat=mat_streetlight_led)

    # Build As-Sunnah Skill Development Institute Campus Complex
    skill_mats = {
        'navy': mat_skill_navy,
        'teal': mat_skill_teal,
        'white': mat_skill_white,
        'glass': mat_skill_glass,
        'roof': mat_workshop_roof,
        'shutter': mat_shutter_steel,
        'hazard': mat_hazard_stripe,
        'sign': mat_institute_sign,
        'gold': mat_sign_gold,
        'solar': mat_solar_blue,
        'paving': mat_paving,
        'curb': mat_curb,
        'dark': mat_granite_dark
    }
    build_assunnah_skill_institute("AsSunnah_Skill_Institute_BlockD", location=Vector((-185.0, -135.0, 0)), collection=c_skill_institute, mats=skill_mats)

'''

# Let's also check PART 9 camera positions and PART 10 render calls
# We'll update the cameras to reflect the exact new positions:
# Camera 1: Master Overview (frames full campus)
# Camera 2: Mosque Grand North Facade (X=15, Y=25, Z=16, looking South)
# Camera 3: Madrasatus Sunnah & Western Eidgah Field (X=-75, Y=-35, Z=26, looking North-West)
# Camera 4: China Field South Shot (X=15, Y=-225, Z=45, looking North)
# Camera 8: Satellite Top-Down Ground Truth Orthographic Camera (X=-20, Y=-65, Z=280)

new_cameras_code = '''    # =========================================================================
    # PART 9: STUDIO LIGHTING & OPTIMIZED MULTI-ANGLE CAMERAS
    # =========================================================================
    print("9. Lighting & Cameras...")
    sun_data = bpy.data.lights.new("Sun_Main", type='SUN')
    sun_data.energy = 1.85
    sun_data.color = (1.0, 0.98, 0.94)
    sun_data.angle = math.radians(2.5)
    sun_obj = bpy.data.objects.new("Sun_Light", sun_data)
    c_lighting.objects.link(sun_obj)
    sun_obj.rotation_euler = Euler((math.radians(48.0), math.radians(18.0), math.radians(45.0)), 'XYZ')
    
    fill_data = bpy.data.lights.new("Sky_Fill", type='SUN')
    fill_data.energy = 0.60
    fill_data.color = (0.75, 0.85, 1.0)
    fill_obj = bpy.data.objects.new("Sky_Fill_Light", fill_data)
    c_lighting.objects.link(fill_obj)
    fill_obj.rotation_euler = Euler((math.radians(65.0), math.radians(-30.0), math.radians(-115.0)), 'XYZ')

    # Camera 1: Complete 1:1 Metric Venue Master Overview
    cam_data1 = bpy.data.cameras.new("Cam_Venue_Overview_Data")
    cam_data1.lens = 22.0
    cam_data1.clip_start = 0.5
    cam_data1.clip_end = 1500.0
    cam1 = bpy.data.objects.new("Cam_Venue_Overview", cam_data1)
    c_lighting.objects.link(cam1)
    cam1.location = Vector((-10.0, -250.0, 175.0))
    cam1.rotation_euler = Euler((math.radians(52.0), 0.0, 0.0), 'XYZ')
    scene.camera = cam1

    # Camera 2: As-Sunnah Mosque Complex Architectural Shot (Grand North Facade)
    cam_data2 = bpy.data.cameras.new("Cam_Mosque_Arch_Data")
    cam_data2.lens = 32.0
    cam_data2.clip_start = 0.5
    cam_data2.clip_end = 800.0
    cam2 = bpy.data.objects.new("Cam_Mosque_Arch", cam_data2)
    c_lighting.objects.link(cam2)
    cam2.location = Vector((15.0, 25.0, 18.0))
    cam2.rotation_euler = Euler((math.radians(72.0), 0.0, math.radians(180.0)), 'XYZ')

    # Camera 3: Madrasatus Sunnah & Western Eidgah Field Showcase
    cam_data3 = bpy.data.cameras.new("Cam_Road3B_Corridor_Data")
    cam_data3.lens = 28.0
    cam_data3.clip_start = 0.5
    cam_data3.clip_end = 800.0
    cam3 = bpy.data.objects.new("Cam_Road3B_Corridor", cam_data3)
    c_lighting.objects.link(cam3)
    cam3.location = Vector((-65.0, -42.0, 28.0))
    cam3.rotation_euler = Euler((math.radians(68.0), 0.0, math.radians(-25.0)), 'XYZ')

    # Camera 4: China Field Sports Arena Shot (Locked 127m South looking North)
    cam_data4 = bpy.data.cameras.new("Cam_ChinaField_South_Data")
    cam_data4.lens = 28.0
    cam_data4.clip_start = 0.5
    cam_data4.clip_end = 800.0
    cam4 = bpy.data.objects.new("Cam_ChinaField_South", cam_data4)
    c_lighting.objects.link(cam4)
    cam4.location = Vector((15.0, -230.0, 50.0))
    cam4.rotation_euler = Euler((math.radians(65.0), 0.0, 0.0), 'XYZ')

    # Camera 5: West Entrance Portal & Security Checkpost View
    cam_data5 = bpy.data.cameras.new("Cam_West_Portal_Data")
    cam_data5.lens = 28.0
    cam_data5.clip_start = 0.5
    cam_data5.clip_end = 800.0
    cam5 = bpy.data.objects.new("Cam_West_Portal", cam_data5)
    c_lighting.objects.link(cam5)
    cam5.location = Vector((-125.0, -22.0, 18.0))
    cam5.rotation_euler = Euler((math.radians(72.0), 0.0, math.radians(-55.0)), 'XYZ')

    # Camera 6: Sunvalley Lake & Eastern Waterfront Promenade View
    cam_data6 = bpy.data.cameras.new("Cam_Eastern_Lake_Data")
    cam_data6.lens = 26.0
    cam_data6.clip_start = 0.5
    cam_data6.clip_end = 900.0
    cam6 = bpy.data.objects.new("Cam_Eastern_Lake", cam_data6)
    c_lighting.objects.link(cam6)
    cam6.location = Vector((130.0, -115.0, 32.0))
    cam6.rotation_euler = Euler((math.radians(68.0), 0.0, math.radians(25.0)), 'XYZ')

    # Camera 7: As-Sunnah Skill Development Institute (Block-D Campus Showcase)
    cam_data7 = bpy.data.cameras.new("Cam_Skill_Institute_Data")
    cam_data7.lens = 28.0
    cam_data7.clip_start = 0.5
    cam_data7.clip_end = 900.0
    cam7 = bpy.data.objects.new("Cam_Skill_Institute", cam_data7)
    c_lighting.objects.link(cam7)
    cam7.location = Vector((-145.0, -85.0, 34.0))
    cam7.rotation_euler = Euler((math.radians(66.0), 0.0, math.radians(45.0)), 'XYZ')

    # Camera 8: Satellite Top-Down Ground Truth Alignment Verification (Orthographic / Nadir)
    cam_data8 = bpy.data.cameras.new("Cam_Satellite_Nadir_Data")
    cam_data8.lens = 24.0
    cam_data8.clip_start = 0.5
    cam_data8.clip_end = 1200.0
    cam8 = bpy.data.objects.new("Cam_Satellite_Nadir", cam_data8)
    c_lighting.objects.link(cam8)
    cam8.location = Vector((-20.0, -65.0, 260.0))
    cam8.rotation_euler = Euler((0.0, 0.0, 0.0), 'XYZ')
'''

# Check where PART 10 begins in suffix
part10_marker = "# PART 10: RENDER & EXPORT SETTINGS"
idx_part10 = suffix.find(part10_marker)
if idx_part10 == -1:
    raise ValueError("Could not find PART 10 marker in suffix!")

part10_code = suffix[suffix.rfind("# ====", 0, idx_part10):]

# Add Render 8 (Top-Down Satellite Alignment) to part10_code before the final success message
satellite_render_block = '''
    # Render 8: Satellite Top-Down Ground Truth Alignment
    print("\\nRendering 8/8: Satellite Top-Down Ground Truth Alignment...")
    scene.camera = cam8
    scene.render.filepath = os.path.abspath("renders/satellite_ground_truth_topdown_alignment.png")
    bpy.ops.render.render(write_still=True)
    print("Rendered: renders/satellite_ground_truth_topdown_alignment.png")
'''

if "satellite_ground_truth_topdown_alignment.png" not in part10_code:
    part10_code = part10_code.replace('print("\\n>>> MASTER PRODUCTION 3D SCENE & RENDERS GENERATED SUCCESSFULLY! <<<")', satellite_render_block + '\n    print("\\n>>> MASTER PRODUCTION 3D SCENE & RENDERS GENERATED SUCCESSFULLY! <<<")')

# Assemble full file
new_full_content = prefix + new_parts_code + new_cameras_code + part10_code

with open(MASTER_SCRIPT, "w", encoding="utf-8") as f:
    f.write(new_full_content)

print(f"Successfully updated {MASTER_SCRIPT} with Phase 24 Satellite Ground-Truth Coordinates!")
