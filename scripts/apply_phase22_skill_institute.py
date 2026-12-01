#!/usr/bin/env python3
"""
apply_phase22_skill_institute.py
Inserts Phase 22 As-Sunnah Skill Development Institute (Block-D Campus & Shadhinata Sharani Road 10)
into scripts/generate_reunion_venue_master_production.py:
1. Helper function build_assunnah_skill_institute
2. Expansion of Site_Base_Terrain to 460m x 340m
3. Addition of c_skill_institute collection and PBR materials
4. Shadhinata Sharani Road 10 asphalt connecting corridor
5. Implementation of Main Academic/IT Building, Workshop Hangar, Hostel, Entrance Gate & Totem
6. Camera 7 (Skill Institute Architectural Showcase) & Render 7
"""

with open('scripts/generate_reunion_venue_master_production.py', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Helper function insertion before def generate_master_production_scene
helper_code = '''
def build_assunnah_skill_institute(name, location, collection=None, mats=None):
    """
    Builds the complete As-Sunnah Skill Development Institute (সানভ্যালি শাখা, ব্লক-ডি):
    - Ground plinth & boundary walls
    - 4-Story Academic, IT & Computer Technology Building
    - Heavy Industrial Vocational Workshop Hangar (Automotive, Motorcycle, Welding, Electronics)
    - 3-Story Student Residential Trainee Hostel & Dining Wing
    - Entrance Gate, Guard Booth, Boom Barrier & Roadside Totem Signboard
    - Paved training testing yard with training vehicles
    """
    inst = bpy.data.objects.new(name, None)
    if collection: collection.objects.link(inst)
    inst.location = location

    cx, cy = 0.0, 0.0
    m_navy = mats['navy']
    m_teal = mats['teal']
    m_white = mats['white']
    m_glass = mats['glass']
    m_roof = mats['roof']
    m_shutter = mats['shutter']
    m_hazard = mats['hazard']
    m_sign = mats['sign']
    m_gold = mats['gold']
    m_solar = mats['solar']
    m_paving = mats['paving']
    m_curb = mats['curb']
    m_dark = mats['dark']

    # 1. Campus Plinth & Ground Base (75m x 70m)
    plinth = add_cube(f"{name}_Plinth", (75.0, 70.0, 0.25), (cx, cy, 0.12), material=m_paving, collection=collection)
    plinth.parent = inst

    # Paved Central Testing & Practice Yard (40m x 28m)
    yard = add_cube(f"{name}_TestYard", (40.0, 28.0, 0.06), (cx - 4.0, cy - 2.0, 0.26), material=m_dark, collection=collection)
    yard.parent = inst

    # Boundary Wall with decorative coping (1.8m height)
    bw_w, bw_d = 74.0, 69.0
    # South wall
    add_cube(f"{name}_Wall_S", (bw_w, 0.35, 1.8), (cx, cy - bw_d/2.0, 0.9), material=m_white, collection=collection).parent = inst
    # West wall
    add_cube(f"{name}_Wall_W", (0.35, bw_d, 1.8), (cx - bw_w/2.0, cy, 0.9), material=m_white, collection=collection).parent = inst
    # East wall
    add_cube(f"{name}_Wall_E", (0.35, bw_d, 1.8), (cx + bw_w/2.0, cy, 0.9), material=m_white, collection=collection).parent = inst
    # North wall (split for entrance gate)
    add_cube(f"{name}_Wall_N_West", (28.0, 0.35, 1.8), (cx - 22.0, cy + bw_d/2.0, 0.9), material=m_white, collection=collection).parent = inst
    add_cube(f"{name}_Wall_N_East", (32.0, 0.35, 1.8), (cx + 20.0, cy + bw_d/2.0, 0.9), material=m_white, collection=collection).parent = inst

    # -------------------------------------------------------------------------
    # 2. Main Academic & IT Building (4-Story, 36m x 18m x 15.5m)
    # North-East position facing Shadhinata Sharani
    # -------------------------------------------------------------------------
    b1_x, b1_y = cx + 14.0, cy + 14.0
    b1_w, b1_d, b1_h = 36.0, 18.0, 15.5

    # Main Building Mass
    b1_mass = add_cube(f"{name}_Acad_Mass", (b1_w, b1_d, b1_h), (b1_x, b1_y, b1_h / 2.0 + 0.25), material=m_white, collection=collection)
    b1_mass.parent = inst

    # Dark Navy Blue Vertical Architectural Corner Pilasters
    for px, py in [(-b1_w/2, -b1_d/2), (b1_w/2, -b1_d/2), (b1_w/2, b1_d/2), (-b1_w/2, b1_d/2)]:
        pil = add_cube(f"{name}_Acad_Pil_{px}_{py}", (1.4, 1.4, b1_h + 0.6), (b1_x + px, b1_y + py, b1_h/2.0 + 0.4), material=m_navy, collection=collection)
        pil.parent = inst

    # 4 Levels of Ribbon Windows & Mint-Teal Architectural Louvers on Front (South) Facade
    for fl in range(4):
        fz = 2.2 + fl * 3.6
        # Ribbon Glass Window
        win = add_cube(f"{name}_Acad_Win_Fl{fl}", (b1_w - 4.0, 0.15, 1.6), (b1_x, b1_y - b1_d/2.0 - 0.05, fz), material=m_glass, collection=collection)
        win.parent = inst
        # Mint-Teal Sunshade Louver Shelf
        louver = add_cube(f"{name}_Acad_Louver_Fl{fl}", (b1_w - 3.2, 0.85, 0.12), (b1_x, b1_y - b1_d/2.0 - 0.45, fz + 0.9), material=m_teal, collection=collection)
        louver.parent = inst

    # Modern Entrance Canopy & Glass Portico (Front Center)
    portico = add_cube(f"{name}_Acad_Portico", (9.0, 4.5, 0.35), (b1_x, b1_y - b1_d/2.0 - 2.2, 4.2), material=m_navy, collection=collection)
    portico.parent = inst
    for c_off in [-3.8, 3.8]:
        p_col = add_cylinder(f"{name}_Portico_Col_{c_off}", radius=0.18, depth=4.0, location=(b1_x + c_off, b1_y - b1_d/2.0 - 2.0, 2.0), vertices=12, material=m_teal, collection=collection)
        p_col.parent = inst

    # Main Bilingual Parapet Signboard ("আস-সুন্নাহ স্কিল ডেভেলপমেন্ট ইনস্টিটিউট")
    sign_board = add_cube(f"{name}_Acad_SignBoard", (28.0, 0.4, 2.4), (b1_x, b1_y - b1_d/2.0 - 0.1, b1_h + 1.2), material=m_sign, collection=collection)
    sign_board.parent = inst
    sign_text_bn = add_cube(f"{name}_Acad_SignTxt_Bn", (25.5, 0.45, 0.9), (b1_x, b1_y - b1_d/2.0 - 0.12, b1_h + 1.6), material=m_gold, collection=collection)
    sign_text_bn.parent = inst
    sign_text_en = add_cube(f"{name}_Acad_SignTxt_En", (24.0, 0.45, 0.5), (b1_x, b1_y - b1_d/2.0 - 0.12, b1_h + 0.8), material=m_white, collection=collection)
    sign_text_en.parent = inst

    # Rooftop Parapet & Solar Panel Array (2 Rows of Solar Panels)
    for sr in range(2):
        for sc in range(5):
            sx = b1_x - 12.0 + sc * 6.0
            sy = b1_y - 4.0 + sr * 7.0
            solar = add_cube(f"{name}_Solar_{sr}_{sc}", (5.0, 2.8, 0.12), (sx, sy, b1_h + 0.45), material=m_solar, collection=collection)
            solar.rotation_euler = Euler((math.radians(15.0), 0, 0), 'XYZ')
            solar.parent = inst

    # -------------------------------------------------------------------------
    # 3. Heavy Industrial Vocational Workshop Hangar (32m x 20m x 8.5m)
    # West side of campus for Automotive, Motorcycle, Welding & Electronics
    # -------------------------------------------------------------------------
    w_x, w_y = cx - 18.0, cy - 8.0
    w_w, w_d, w_h = 32.0, 20.0, 8.5

    # Workshop Main Hangar Mass
    w_mass = add_cube(f"{name}_Shop_Mass", (w_w, w_d, w_h), (w_x, w_y, w_h / 2.0 + 0.25), material=m_navy, collection=collection)
    w_mass.parent = inst

    # Gabled Corrugated Steel Industrial Roof
    w_roof = add_cube(f"{name}_Shop_GabledRoof", (w_w + 1.5, w_d + 1.5, 1.2), (w_x, w_y, w_h + 0.7), material=m_roof, collection=collection)
    w_roof.parent = inst

    # 4 Large Industrial Roll-up Shutter Garage Bays facing East (into the yard)
    bay_names = [
        ("Automotive", "অটোমোটিভ টেকনিশিয়ান ল্যাব"),
        ("Motorcycle", "মোটরসাইকেল মেকানিক্স ল্যাব"),
        ("Welding", "ওয়েল্ডিং ও ফেব্রিকেশন হ্যাঙ্গার"),
        ("Electronics", "ইলেকট্রিক্যাল ও অ্যাপ্লায়েন্স ল্যাব")
    ]
    for b_idx, (b_key, b_label) in enumerate(bay_names):
        by = w_y - 6.75 + b_idx * 4.5
        # Roll-up Shutter Door
        shutter = add_cube(f"{name}_Shutter_{b_key}", (0.15, 3.6, 4.6), (w_x + w_w/2.0 + 0.05, by, 2.5), material=m_shutter, collection=collection)
        shutter.parent = inst
        # Hazard Stripe Surrounding Frame
        h_frame = add_cube(f"{name}_Hazard_{b_key}", (0.22, 3.9, 0.25), (w_x + w_w/2.0 + 0.08, by, 4.95), material=m_hazard, collection=collection)
        h_frame.parent = inst
        # Bay Signboard
        b_sign = add_cube(f"{name}_BaySign_{b_key}", (0.12, 3.4, 0.55), (w_x + w_w/2.0 + 0.12, by, 5.5), material=m_sign, collection=collection)
        b_sign.parent = inst

    # Industrial Roof Ventilation Cowls
    for v_i in range(3):
        vx = w_x - 8.0 + v_i * 8.0
        vent = add_cylinder(f"{name}_RoofVent_{v_i}", radius=0.6, depth=1.4, location=(vx, w_y, w_h + 1.8), vertices=12, material=m_shutter, collection=collection)
        vent.parent = inst

    # -------------------------------------------------------------------------
    # 4. Student Residential Trainee Hostel & Dining Wing (3-Story, 26m x 15m x 11.5m)
    # South-East position for residential trainees
    # -------------------------------------------------------------------------
    h_x, h_y = cx + 18.0, cy - 17.0
    h_w, h_d, h_h = 26.0, 15.0, 11.5

    h_mass = add_cube(f"{name}_Hostel_Mass", (h_w, h_d, h_h), (h_x, h_y, h_h / 2.0 + 0.25), material=m_white, collection=collection)
    h_mass.parent = inst

    # Hostel Windows & Student Balconies
    for hfl in range(3):
        hz = 1.8 + hfl * 3.5
        for col in range(4):
            hx_c = h_x - 8.0 + col * 5.2
            # Residential Window
            hwin = add_cube(f"{name}_Hostel_Win_{hfl}_{col}", (2.2, 0.15, 1.4), (hx_c, h_y - h_d/2.0 - 0.05, hz), material=m_glass, collection=collection)
            hwin.parent = inst
            # Balcony Railing Shelf
            balc = add_cube(f"{name}_Hostel_Balc_{hfl}_{col}", (2.4, 0.8, 0.65), (hx_c, h_y - h_d/2.0 - 0.45, hz - 0.45), material=m_navy, collection=collection)
            balc.parent = inst

    # Ground floor Trainee Dining Hall signage
    d_sign = add_cube(f"{name}_Dining_Sign", (8.0, 0.15, 0.6), (h_x, h_y + h_d/2.0 + 0.05, 2.5), material=m_sign, collection=collection)
    d_sign.parent = inst

    # -------------------------------------------------------------------------
    # 5. Monumental Entrance Gate & Roadside Totem Sign
    # North-East corner opening onto Shadhinata Sharani
    # -------------------------------------------------------------------------
    g_x, g_y = cx - 3.0, cy + bw_d/2.0
    # Gate Pylons (Span 10m)
    for p_side, py_x in [("L", g_x - 5.0), ("R", g_x + 5.0)]:
        gp = add_cube(f"{name}_Gate_Pylon_{p_side}", (1.4, 1.4, 5.2), (py_x, g_y, 2.6), material=m_navy, collection=collection)
        gp.parent = inst
        gp_cap = add_cube(f"{name}_Gate_Cap_{p_side}", (1.6, 1.6, 0.4), (py_x, g_y, 5.3), material=m_teal, collection=collection)
        gp_cap.parent = inst

    # Overhead Gate Arch Beam with Institute Name
    g_arch = add_cube(f"{name}_Gate_Arch", (12.4, 1.2, 1.0), (g_x, g_y, 5.8), material=m_navy, collection=collection)
    g_arch.parent = inst
    g_sign = add_cube(f"{name}_Gate_Sign", (9.8, 0.15, 0.7), (g_x, g_y - 0.62, 5.8), material=m_gold, collection=collection)
    g_sign.parent = inst

    # Security Guard Post & Automated Boom Barrier
    sec_cabin = add_cube(f"{name}_Gate_SecurityCabin", (2.8, 2.8, 2.8), (g_x + 7.5, g_y - 2.0, 1.4), material=m_white, collection=collection)
    sec_cabin.parent = inst
    sec_roof = add_cube(f"{name}_Gate_SecRoof", (3.2, 3.2, 0.35), (g_x + 7.5, g_y - 2.0, 2.95), material=m_navy, collection=collection)
    sec_roof.parent = inst

    boom = add_cube(f"{name}_Gate_BoomArm", (4.8, 0.12, 0.12), (g_x - 2.4, g_y, 1.0), material=m_hazard, collection=collection)
    boom.parent = inst

    # Monumental Roadside Totem Signboard on Shadhinata Sharani
    totem_x, totem_y = g_x - 10.0, g_y + 3.5
    totem_base = add_cube(f"{name}_Totem_Base", (2.0, 0.8, 0.6), (totem_x, totem_y, 0.3), material=m_navy, collection=collection)
    totem_base.parent = inst
    totem_pylon = add_cube(f"{name}_Totem_Pylon", (1.6, 0.5, 5.2), (totem_x, totem_y, 3.0), material=m_navy, collection=collection)
    totem_pylon.parent = inst
    totem_face = add_cube(f"{name}_Totem_Face", (1.45, 0.55, 4.4), (totem_x, totem_y, 3.2), material=m_teal, collection=collection)
    totem_face.parent = inst
    totem_badge = add_cube(f"{name}_Totem_Badge", (1.2, 0.58, 1.2), (totem_x, totem_y, 4.6), material=m_gold, collection=collection)
    totem_badge.parent = inst

    # -------------------------------------------------------------------------
    # 6. Training Vehicles in Courtyard Yard
    # -------------------------------------------------------------------------
    # Training Service Van in front of Bay 1
    van = add_cube(f"{name}_Train_Van", (4.6, 2.0, 1.9), (w_x + w_w/2.0 + 4.0, w_y - 6.5, 1.05), material=m_teal, collection=collection)
    van.parent = inst
    # Training Motorbikes in front of Bay 2
    for mb_i in range(2):
        mb = add_cube(f"{name}_Train_Bike_{mb_i}", (1.8, 0.6, 1.0), (w_x + w_w/2.0 + 3.0, w_y - 2.0 + mb_i * 1.8, 0.6), material=m_navy, collection=collection)
        mb.parent = inst

    return inst

'''

content = content.replace('def generate_master_production_scene():', helper_code + '\ndef generate_master_production_scene():')

# 2. Add c_skill collection
old_collections = '''    c_parking = bpy.data.collections.new("07_North_Parking")
    c_surroundings = bpy.data.collections.new("08_Surroundings_Gmaps")
    c_routes = bpy.data.collections.new("09_Nav_Routes")
    c_lighting = bpy.data.collections.new("10_Lighting_Cameras")
    
    for c in [c_infra, c_mosque, c_madrasa, c_chinafield, c_kashbon, c_festival, c_parking, c_surroundings, c_routes, c_lighting]:
        scene.collection.children.link(c)'''

new_collections = '''    c_parking = bpy.data.collections.new("07_North_Parking")
    c_surroundings = bpy.data.collections.new("08_Surroundings_Gmaps")
    c_skill_institute = bpy.data.collections.new("11_Skill_Institute_BlockD")
    c_routes = bpy.data.collections.new("09_Nav_Routes")
    c_lighting = bpy.data.collections.new("10_Lighting_Cameras")
    
    for c in [c_infra, c_mosque, c_madrasa, c_chinafield, c_kashbon, c_festival, c_parking, c_surroundings, c_skill_institute, c_routes, c_lighting]:
        scene.collection.children.link(c)'''

content = content.replace(old_collections, new_collections)

# 3. Add Skill Institute PBR Materials
old_mats_anchor = 'mat_bin_blue = create_pbr_material("Bin_Recycle_Blue", (0.12, 0.38, 0.75, 1.0), roughness=0.4)'
new_mats = '''mat_bin_blue = create_pbr_material("Bin_Recycle_Blue", (0.12, 0.38, 0.75, 1.0), roughness=0.4)

    # Phase 22 As-Sunnah Skill Development Institute PBR Materials
    mat_skill_navy = create_pbr_material("Skill_Navy_Facade", (0.05, 0.10, 0.22, 1.0), metallic=0.2, roughness=0.35)
    mat_skill_teal = create_pbr_material("Skill_Mint_Accent", (0.06, 0.55, 0.52, 1.0), metallic=0.15, roughness=0.4)
    mat_skill_white = create_pbr_material("Skill_White_Wall", (0.95, 0.95, 0.94, 1.0), roughness=0.35)
    mat_skill_glass = create_pbr_material("Skill_Glass_Tinted", (0.08, 0.18, 0.26, 1.0), roughness=0.08, transmission=0.88)
    mat_workshop_roof = create_pbr_material("Workshop_Steel_Corrugated", (0.28, 0.32, 0.36, 1.0), roughness=0.6)
    mat_shutter_steel = create_pbr_material("Workshop_Shutter_Galv", (0.65, 0.68, 0.70, 1.0), metallic=0.85, roughness=0.3)
    mat_hazard_stripe = create_pbr_material("Hazard_Stripe_Yellow", (0.95, 0.75, 0.05, 1.0), roughness=0.4)
    mat_institute_sign = create_pbr_material("Institute_Sign_Blue", (0.05, 0.22, 0.60, 1.0), roughness=0.3)
    mat_sign_gold = create_pbr_material("Institute_Sign_Gold", (0.95, 0.75, 0.18, 1.0), metallic=0.6, roughness=0.25)
    mat_solar_blue = create_pbr_material("Rooftop_Solar_Cell", (0.02, 0.08, 0.25, 1.0), metallic=0.8, roughness=0.15)'''

content = content.replace(old_mats_anchor, new_mats)

# 4. Expand Base Terrain to 460m x 340m
old_terrain = 'add_cube("Site_Base_Terrain", (340.0, 280.0, 0.4), (30.0, -35.0, -0.4), material=mat_grass, collection=c_infra)'
new_terrain = 'add_cube("Site_Base_Terrain", (460.0, 340.0, 0.4), (-20.0, -65.0, -0.4), material=mat_grass, collection=c_infra)'
content = content.replace(old_terrain, new_terrain)

# 5. Insert Part 8.8 (As-Sunnah Skill Development Institute & Shadhinata Sharani Road 10)
old_part8_end = '''    for r_idx, rx in enumerate([-18.0, 60.0]):
        build_dual_recycling_bin(f"Avenue_Recycle_South_{r_idx}", location=Vector((rx, road_y - 7.4, 0.1)), collection=c_surroundings, steel_mat=mat_cast_iron, green_mat=mat_bin_green, blue_mat=mat_bin_blue)'''

new_part8_end = '''    for r_idx, rx in enumerate([-18.0, 60.0]):
        build_dual_recycling_bin(f"Avenue_Recycle_South_{r_idx}", location=Vector((rx, road_y - 7.4, 0.1)), collection=c_surroundings, steel_mat=mat_cast_iron, green_mat=mat_bin_green, blue_mat=mat_bin_blue)

    # =========================================================================
    # PART 8.8: AS-SUNNAH SKILL DEVELOPMENT INSTITUTE (BLOCK-D CAMPUS) & SHADHINATA SHARANI
    # Real Google Maps Ground Truth: Block-D, Plot U-4, Road 10, Shadhinata Sharani, Satarkul
    # Exact Coordinates: 23.782586° N, 90.461088° E | ~350m South-West of Mosque Complex
    # =========================================================================
    print("8.8 As-Sunnah Skill Development Institute (Block-D Campus) & Shadhinata Sharani Road 10...")

    # 1. Shadhinata Sharani (Road 10) Asphalt Sector Road (8m wide)
    # Connecting Central Avenue West Gate (X = -95, Y = -35) to Skill Institute (X = -185, Y = -105)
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

    # Road 10 Dashed White Center Line
    num_dashes = int(ss_len // 10.0)
    for di in range(num_dashes):
        t = (di + 0.5) / num_dashes
        d_pos = ss_start + ss_delta * t
        d_obj = add_cube(f"ShadhinataSharani_Dash_{di}", (4.5, 0.22, 0.02), (d_pos.x, d_pos.y, 0.22), material=mat_white_line, collection=c_skill_institute)
        d_obj.rotation_euler = Euler((0, 0, ss_angle), 'XYZ')

    # Road 10 LED Streetlights along Shadhinata Sharani
    for sli in range(4):
        t = (sli + 0.5) / 4.0
        sl_pos = ss_start + ss_delta * t
        sl_loc = Vector((sl_pos.x - math.sin(ss_angle)*4.8, sl_pos.y + math.cos(ss_angle)*4.8, 0.1))
        build_modern_streetlight(f"Streetlight_Shadhinata_{sli}", location=sl_loc, rotation_z=ss_angle - math.pi/2.0, collection=c_skill_institute, steel_mat=mat_streetlight_steel, light_mat=mat_streetlight_led)

    # 2. Build As-Sunnah Skill Development Institute Campus Complex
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
    build_assunnah_skill_institute("AsSunnah_Skill_Institute_BlockD", location=Vector((-185.0, -135.0, 0)), collection=c_skill_institute, mats=skill_mats)'''

content = content.replace(old_part8_end, new_part8_end)

# 6. Add Camera 7 in Part 9
old_cam6_block = '''    # Camera 6: Sunvalley Lake & Eastern Waterfront Promenade View
    cam_data6 = bpy.data.cameras.new("Cam_Eastern_Lake_Data")
    cam_data6.lens = 26.0
    cam_data6.clip_start = 0.5
    cam_data6.clip_end = 900.0
    cam6 = bpy.data.objects.new("Cam_Eastern_Lake", cam_data6)
    c_lighting.objects.link(cam6)
    cam6.location = Vector((135.0, -115.0, 32.0))
    cam6.rotation_euler = Euler((math.radians(68.0), 0.0, math.radians(25.0)), 'XYZ')'''

new_cam7_block = '''    # Camera 6: Sunvalley Lake & Eastern Waterfront Promenade View
    cam_data6 = bpy.data.cameras.new("Cam_Eastern_Lake_Data")
    cam_data6.lens = 26.0
    cam_data6.clip_start = 0.5
    cam_data6.clip_end = 900.0
    cam6 = bpy.data.objects.new("Cam_Eastern_Lake", cam_data6)
    c_lighting.objects.link(cam6)
    cam6.location = Vector((135.0, -115.0, 32.0))
    cam6.rotation_euler = Euler((math.radians(68.0), 0.0, math.radians(25.0)), 'XYZ')

    # Camera 7: As-Sunnah Skill Development Institute (Block-D Campus Showcase)
    cam_data7 = bpy.data.cameras.new("Cam_Skill_Institute_Data")
    cam_data7.lens = 28.0
    cam_data7.clip_start = 0.5
    cam_data7.clip_end = 900.0
    cam7 = bpy.data.objects.new("Cam_Skill_Institute", cam_data7)
    c_lighting.objects.link(cam7)
    cam7.location = Vector((-145.0, -85.0, 34.0))
    cam7.rotation_euler = Euler((math.radians(66.0), 0.0, math.radians(45.0)), 'XYZ')'''

content = content.replace(old_cam6_block, new_cam7_block)

# 7. Add Render 7 in Part 10
old_render6_block = '''    # Render 6: Sunvalley Eastern Lake Waterfront Promenade
    print("\\nRendering 6/6: Sunvalley Eastern Lake Waterfront Promenade...")
    scene.camera = cam6
    scene.render.filepath = os.path.abspath("renders/sunvalley_lake_waterfront_showcase.png")
    bpy.ops.render.render(write_still=True)
    print("Rendered: renders/sunvalley_lake_waterfront_showcase.png")'''

new_render7_block = '''    # Render 6: Sunvalley Eastern Lake Waterfront Promenade
    print("\\nRendering 6/7: Sunvalley Eastern Lake Waterfront Promenade...")
    scene.camera = cam6
    scene.render.filepath = os.path.abspath("renders/sunvalley_lake_waterfront_showcase.png")
    bpy.ops.render.render(write_still=True)
    print("Rendered: renders/sunvalley_lake_waterfront_showcase.png")

    # Render 7: As-Sunnah Skill Development Institute (Block-D Campus)
    print("\\nRendering 7/7: As-Sunnah Skill Development Institute...")
    scene.camera = cam7
    scene.render.filepath = os.path.abspath("renders/as_sunnah_skill_institute_showcase.png")
    bpy.ops.render.render(write_still=True)
    print("Rendered: renders/as_sunnah_skill_institute_showcase.png")'''

content = content.replace(old_render6_block, new_render7_block)

with open('scripts/generate_reunion_venue_master_production.py', 'w', encoding='utf-8') as f:
    f.write(content)

print(">>> Successfully applied Phase 22 updates to scripts/generate_reunion_venue_master_production.py! <<<")
