#!/usr/bin/env python3
"""
apply_phase21_surroundings.py
Inserts Phase 21 Google Maps Surrounding Infrastructure & Urban Context into scripts/generate_reunion_venue_master_production.py:
1. Helper functions:
   - build_modern_streetlight
   - build_overhead_gantry
   - build_grand_entrance_portal
   - build_sunvalley_lake
   - build_housing_plot_boundary
   - build_park_bench
   - build_dual_recycling_bin
2. c_surroundings collection
3. Phase 21 PBR materials
4. Road 3/B extension to Y=62m
5. Part 8 Google Maps Surrounding Infrastructure implementation (8.1 - 8.7)
6. Camera 5 (West Portal) & Camera 6 (Sunvalley Lake)
7. Render 5 & Render 6
"""

with open('scripts/generate_reunion_venue_master_production.py', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Helper functions insertion (before def generate_master_production_scene)
helpers_code = '''
def build_modern_streetlight(name, location, rotation_z=0.0, collection=None, steel_mat=None, light_mat=None):
    pole = bpy.data.objects.new(name, None)
    if collection: collection.objects.link(pole)
    pole.location = location
    pole.rotation_euler = Euler((0, 0, rotation_z), 'XYZ')

    # Base mounting flange
    b_flange = add_cube(f"{name}_Flange", (0.45, 0.45, 0.15), (0, 0, 0.08), material=steel_mat, collection=collection)
    b_flange.parent = pole
    
    # Vertical tapered column (7.2m height)
    col = add_cylinder(f"{name}_Column", radius=0.11, depth=6.8, location=(0, 0, 3.4), vertices=10, material=steel_mat, collection=collection)
    col.parent = pole

    # Overhanging curved cantilever arm extending forward toward roadway
    arm = add_cube(f"{name}_Arm", (0.10, 2.2, 0.10), (0, 1.1, 6.75), material=steel_mat, collection=collection)
    arm.parent = pole

    # Modern rectangular LED Luminaire fixture head
    head = add_cube(f"{name}_Head", (0.32, 0.85, 0.14), (0, 2.1, 6.80), material=steel_mat, collection=collection)
    head.parent = pole

    # Downward emitting warm-white LED surface
    led_face = add_cube(f"{name}_LED_Emitter", (0.24, 0.70, 0.02), (0, 2.1, 6.72), material=light_mat, collection=collection)
    led_face.parent = pole

    return pole


def build_overhead_gantry(name, location, span=16.0, clearance=5.8, collection=None, truss_mat=None, sign_mat=None, text_mat=None):
    gantry = bpy.data.objects.new(name, None)
    if collection: collection.objects.link(gantry)
    gantry.location = location

    half_span = span / 2.0
    # Left and Right vertical truss upright pylons
    for side, py in [("North", half_span), ("South", -half_span)]:
        pylon = add_cube(f"{name}_Pylon_{side}", (0.9, 0.9, clearance + 1.6), (0, py, (clearance + 1.6)/2.0), material=truss_mat, collection=collection)
        pylon.parent = gantry
        foot = add_cube(f"{name}_Footing_{side}", (1.3, 1.3, 0.3), (0, py, 0.15), material=truss_mat, collection=collection)
        foot.parent = gantry

    # Horizontal overhead truss spanning across the avenue
    beam = add_cube(f"{name}_TrussBeam", (1.1, span + 0.8, 1.3), (0, 0, clearance + 0.65), material=truss_mat, collection=collection)
    beam.parent = gantry

    # Directional highway overhead signboards (facing West towards incoming traffic)
    # Sign 1: Northbound -> As-Sunnah Mosque & Madrasatus Sunnah
    s1 = add_cube(f"{name}_Sign_Mosque", (0.08, 4.8, 1.2), (-0.6, 3.6, clearance + 0.65), material=sign_mat, collection=collection)
    s1.parent = gantry
    s1_border = add_cube(f"{name}_Sign_Mosque_Bdr", (0.10, 4.9, 1.3), (-0.58, 3.6, clearance + 0.65), material=text_mat, collection=collection)
    s1_border.parent = gantry
    s1_txt = add_cube(f"{name}_Sign_Mosque_Txt", (0.12, 4.3, 0.45), (-0.61, 3.6, clearance + 0.65), material=text_mat, collection=collection)
    s1_txt.parent = gantry

    # Sign 2: Southbound -> China Field Sports Arena
    s2 = add_cube(f"{name}_Sign_ChinaField", (0.08, 4.8, 1.2), (-0.6, -3.6, clearance + 0.65), material=sign_mat, collection=collection)
    s2.parent = gantry
    s2_border = add_cube(f"{name}_Sign_ChinaField_Bdr", (0.10, 4.9, 1.3), (-0.58, -3.6, clearance + 0.65), material=text_mat, collection=collection)
    s2_border.parent = gantry
    s2_txt = add_cube(f"{name}_Sign_ChinaField_Txt", (0.12, 4.3, 0.45), (-0.61, -3.6, clearance + 0.65), material=text_mat, collection=collection)
    s2_txt.parent = gantry

    return gantry


def build_grand_entrance_portal(name, location, collection=None, stone_mat=None, arch_mat=None, sign_mat=None, barrier_mat_r=None, barrier_mat_w=None, cabin_mat=None, roof_mat=None, glass_mat=None):
    portal = bpy.data.objects.new(name, None)
    if collection: collection.objects.link(portal)
    portal.location = location

    # Main Gateway Columns flanking Central Avenue (span = 14.5m)
    span = 14.5
    for s_idx, (s_name, py) in enumerate([("NorthPylon", span/2.0 + 1.0), ("SouthPylon", -span/2.0 - 1.0)]):
        pylon = add_cube(f"{name}_{s_name}_Base", (1.8, 1.8, 1.0), (0, py, 0.5), material=stone_mat, collection=collection)
        pylon.parent = portal
        shaft = add_cube(f"{name}_{s_name}_Shaft", (1.4, 1.4, 5.5), (0, py, 3.75), material=arch_mat, collection=collection)
        shaft.parent = portal
        capital = add_cube(f"{name}_{s_name}_Cap", (1.8, 1.8, 0.6), (0, py, 6.8), material=stone_mat, collection=collection)
        capital.parent = portal

    # Overhead Welcome Arch Lintel
    lintel = add_cube(f"{name}_OverheadLintel", (1.6, span + 3.8, 1.2), (0, 0, 7.4), material=arch_mat, collection=collection)
    lintel.parent = portal

    # Parapet Cresting
    parapet = add_cube(f"{name}_Crest", (1.8, span + 4.2, 0.5), (0, 0, 8.25), material=stone_mat, collection=collection)
    parapet.parent = portal

    # Welcoming Signboard Plaque ("স্বদেশ সানভ্যালি ব্লক-সি")
    sign_face = add_cube(f"{name}_WelcomeSign", (0.1, 10.5, 1.4), (-0.85, 0, 7.4), material=sign_mat, collection=collection)
    sign_face.parent = portal

    # Security Guard Cabin Booth (on North sidewalk)
    cabin_x, cabin_y = 1.5, span/2.0 + 3.5
    cabin = add_cube(f"{name}_Cabin_Walls", (3.2, 3.0, 2.8), (cabin_x, cabin_y, 1.4), material=cabin_mat, collection=collection)
    cabin.parent = portal
    cabin_roof = add_cube(f"{name}_Cabin_Roof", (3.6, 3.4, 0.4), (cabin_x, cabin_y, 3.0), material=roof_mat, collection=collection)
    cabin_roof.parent = portal
    # Viewing windows
    win_w = add_cube(f"{name}_Cabin_WinW", (0.1, 1.8, 1.1), (cabin_x - 1.62, cabin_y, 1.7), material=glass_mat, collection=collection)
    win_w.parent = portal
    win_s = add_cube(f"{name}_Cabin_WinS", (1.8, 0.1, 1.1), (cabin_x, cabin_y - 1.52, 1.7), material=glass_mat, collection=collection)
    win_s.parent = portal

    # Automated Boom Barrier Gate on Inbound Lane
    barrier_base = add_cube(f"{name}_Boom_Base", (0.5, 0.5, 1.1), (-0.5, 5.0, 0.55), material=cabin_mat, collection=collection)
    barrier_base.parent = portal
    # Striped boom arm
    arm_len = 5.2
    for seg in range(6):
        seg_y = 4.8 - seg * (arm_len / 6.0)
        seg_mat = barrier_mat_r if seg % 2 == 0 else barrier_mat_w
        b_seg = add_cube(f"{name}_Boom_Seg_{seg}", (0.12, arm_len/6.0, 0.12), (-0.5, seg_y, 1.0), material=seg_mat, collection=collection)
        b_seg.parent = portal

    # Planter Boxes with Shrubs flanking entrance
    for p_idx, py in enumerate([span/2.0 + 5.8, -span/2.0 - 2.8]):
        p_box = add_cube(f"{name}_Planter_{p_idx}", (2.4, 1.2, 0.6), (0, py, 0.3), material=stone_mat, collection=collection)
        p_box.parent = portal
        shrub = add_cube(f"{name}_Shrub_{p_idx}", (2.2, 1.0, 0.5), (0, py, 0.75), material=sign_mat, collection=collection)
        shrub.parent = portal

    return portal


def build_sunvalley_lake(name, bounds, collection=None, water_mat=None, riprap_mat=None, boardwalk_mat=None, railing_mat=None, bollard_mat=None, light_mat=None):
    lake = bpy.data.objects.new(name, None)
    if collection: collection.objects.link(lake)

    x_min, x_max, y_min, y_max = bounds
    lake_w = x_max - x_min
    lake_h = y_max - y_min
    cx = (x_min + x_max) / 2.0
    cy = (y_min + y_max) / 2.0

    # 1. Main Water Body Plane
    water = add_cube(f"{name}_Water_Surface", (lake_w, lake_h, 0.1), (cx, cy, -0.35), material=water_mat, collection=collection)
    water.parent = lake

    # 2. Sloped Stone Rip-rap Embankment (West Bank revetment)
    rip = add_cube(f"{name}_RipRap_West", (3.2, lake_h, 0.4), (x_min - 0.5, cy, -0.2), material=riprap_mat, collection=collection)
    rip.parent = lake

    # 3. Timber Boardwalk Promenade Deck (3.2m wide along west edge)
    bw_x = x_min - 3.2
    boardwalk = add_cube(f"{name}_Boardwalk_Deck", (3.2, lake_h, 0.18), (bw_x, cy, 0.12), material=boardwalk_mat, collection=collection)
    boardwalk.parent = lake

    # 4. Timber Balustrade / Safety Railing along the water edge
    rail_x = x_min - 1.65
    top_rail = add_cube(f"{name}_TopRail", (0.12, lake_h, 0.10), (rail_x, cy, 1.1), material=railing_mat, collection=collection)
    top_rail.parent = lake
    mid_rail = add_cube(f"{name}_MidRail", (0.08, lake_h, 0.08), (rail_x, cy, 0.6), material=railing_mat, collection=collection)
    mid_rail.parent = lake

    # Railing posts & Decorative Solar LED Bollards every 7.5m
    num_posts = int(lake_h // 7.5)
    for p_i in range(num_posts + 1):
        py = y_min + p_i * 7.5
        post = add_cube(f"{name}_RailPost_{p_i}", (0.14, 0.14, 1.1), (rail_x, py, 0.55), material=railing_mat, collection=collection)
        post.parent = lake

        # Solar bollard lamp on boardwalk
        boll_base = add_cylinder(f"{name}_Bollard_{p_i}", radius=0.10, depth=0.85, location=(bw_x - 0.8, py, 0.54), vertices=8, material=bollard_mat, collection=collection)
        boll_base.parent = lake
        boll_lit = add_cylinder(f"{name}_BollardGlow_{p_i}", radius=0.08, depth=0.15, location=(bw_x - 0.8, py, 0.98), vertices=8, material=light_mat, collection=collection)
        boll_lit.parent = lake

    return lake


def build_housing_plot_boundary(name, origin, size, collection=None, pillar_mat=None, hedge_mat=None):
    ox, oy = origin
    w, d = size
    plot_group = bpy.data.objects.new(name, None)
    if collection: collection.objects.link(plot_group)

    corners = [
        ("SW", ox, oy),
        ("SE", ox + w, oy),
        ("NE", ox + w, oy + d),
        ("NW", ox, oy + d)
    ]
    # Corner boundary demarcation posts
    for c_name, cx, cy in corners:
        post = add_cube(f"{name}_Post_{c_name}", (0.5, 0.5, 1.2), (cx, cy, 0.6), material=pillar_mat, collection=collection)
        post.parent = plot_group
        cap = add_cube(f"{name}_Cap_{c_name}", (0.58, 0.58, 0.15), (cx, cy, 1.25), material=pillar_mat, collection=collection)
        cap.parent = plot_group

    # Perimeter trimmed boxwood hedge along road-facing sides
    h_thick = 0.75
    h_height = 0.95
    h_south = add_cube(f"{name}_Hedge_South", (w - 1.2, h_thick, h_height), (ox + w/2.0, oy + h_thick/2.0, h_height/2.0), material=hedge_mat, collection=collection)
    h_south.parent = plot_group
    h_north = add_cube(f"{name}_Hedge_North", (w - 1.2, h_thick, h_height), (ox + w/2.0, oy + d - h_thick/2.0, h_height/2.0), material=hedge_mat, collection=collection)
    h_north.parent = plot_group
    h_west = add_cube(f"{name}_Hedge_West", (h_thick, d - 1.2, h_height), (ox + h_thick/2.0, oy + d/2.0, h_height/2.0), material=hedge_mat, collection=collection)
    h_west.parent = plot_group

    return plot_group


def build_park_bench(name, location, rotation_z=0.0, collection=None, wood_mat=None, iron_mat=None):
    bench = bpy.data.objects.new(name, None)
    if collection: collection.objects.link(bench)
    bench.location = location
    bench.rotation_euler = Euler((0, 0, rotation_z), 'XYZ')

    # Cast iron side legs
    for lx in [-0.85, 0.85]:
        leg_f = add_cube(f"{name}_LegF_{lx}", (0.06, 0.55, 0.45), (lx, 0, 0.23), material=iron_mat, collection=collection)
        leg_f.parent = bench
        arm_f = add_cube(f"{name}_Arm_{lx}", (0.06, 0.58, 0.25), (lx, -0.05, 0.58), material=iron_mat, collection=collection)
        arm_f.parent = bench

    # Teak wood seat slats
    for s_idx in range(4):
        sy = -0.22 + s_idx * 0.14
        slat = add_cube(f"{name}_SeatSlat_{s_idx}", (1.8, 0.11, 0.04), (0, sy, 0.46), material=wood_mat, collection=collection)
        slat.parent = bench

    # Backrest slats
    for b_idx in range(3):
        bz = 0.56 + b_idx * 0.14
        bslat = add_cube(f"{name}_BackSlat_{b_idx}", (1.8, 0.04, 0.11), (0, -0.25, bz), material=wood_mat, collection=collection)
        bslat.parent = bench

    return bench


def build_dual_recycling_bin(name, location, collection=None, steel_mat=None, green_mat=None, blue_mat=None):
    bins = bpy.data.objects.new(name, None)
    if collection: collection.objects.link(bins)
    bins.location = location

    # Stand frame
    stand = add_cube(f"{name}_Stand", (1.2, 0.45, 0.1), (0, 0, 0.05), material=steel_mat, collection=collection)
    stand.parent = bins

    # Green Bin (Organic)
    b_grn = add_cylinder(f"{name}_Bin_Green", radius=0.22, depth=0.85, location=(-0.3, 0, 0.48), vertices=12, material=green_mat, collection=collection)
    b_grn.parent = bins
    b_grn_lid = add_cylinder(f"{name}_Lid_Green", radius=0.23, depth=0.08, location=(-0.3, 0, 0.92), vertices=12, material=steel_mat, collection=collection)
    b_grn_lid.parent = bins

    # Blue Bin (Recyclable)
    b_blu = add_cylinder(f"{name}_Bin_Blue", radius=0.22, depth=0.85, location=(0.3, 0, 0.48), vertices=12, material=blue_mat, collection=collection)
    b_blu.parent = bins
    b_blu_lid = add_cylinder(f"{name}_Lid_Blue", radius=0.23, depth=0.08, location=(0.3, 0, 0.92), vertices=12, material=steel_mat, collection=collection)
    b_blu_lid.parent = bins

    return bins

'''

content = content.replace('def generate_master_production_scene():', helpers_code + '\ndef generate_master_production_scene():')

# 2. Add c_surroundings collection
old_collections = '''    c_parking = bpy.data.collections.new("07_North_Parking")
    c_routes = bpy.data.collections.new("08_Nav_Routes")
    c_lighting = bpy.data.collections.new("09_Lighting_Cameras")
    
    for c in [c_infra, c_mosque, c_madrasa, c_chinafield, c_kashbon, c_festival, c_parking, c_routes, c_lighting]:
        scene.collection.children.link(c)'''

new_collections = '''    c_parking = bpy.data.collections.new("07_North_Parking")
    c_surroundings = bpy.data.collections.new("08_Surroundings_Gmaps")
    c_routes = bpy.data.collections.new("09_Nav_Routes")
    c_lighting = bpy.data.collections.new("10_Lighting_Cameras")
    
    for c in [c_infra, c_mosque, c_madrasa, c_chinafield, c_kashbon, c_festival, c_parking, c_surroundings, c_routes, c_lighting]:
        scene.collection.children.link(c)'''

content = content.replace(old_collections, new_collections)

# 3. Add Phase 21 PBR Materials
old_mats_anchor = 'mat_festoon_post = create_pbr_material("Festoon_WoodPost", (0.32, 0.22, 0.14, 1.0), roughness=0.7)'
new_mats = '''mat_festoon_post = create_pbr_material("Festoon_WoodPost", (0.32, 0.22, 0.14, 1.0), roughness=0.7)

    # Phase 21 Google Maps Surrounding Infrastructure & Urban Context Materials
    mat_lake_water = create_pbr_material("Sunvalley_Lake_Water", (0.08, 0.32, 0.38, 1.0), metallic=0.15, roughness=0.08, transmission=0.85)
    mat_riprap_stone = create_pbr_material("Embankment_Stone", (0.50, 0.48, 0.45, 1.0), roughness=0.85)
    mat_boardwalk_timber = create_pbr_material("Boardwalk_Timber", (0.48, 0.34, 0.22, 1.0), roughness=0.65)
    mat_boardwalk_railing = create_pbr_material("Boardwalk_Railing", (0.38, 0.26, 0.16, 1.0), roughness=0.6)
    mat_bollard_steel = create_pbr_material("Bollard_Steel", (0.2, 0.2, 0.22, 1.0), metallic=0.8, roughness=0.3)
    mat_bollard_glow = create_pbr_material("Bollard_Glow", (1.0, 0.94, 0.82, 1.0), emission_color=(1.0, 0.94, 0.82, 1.0), emission_strength=4.0)
    mat_streetlight_steel = create_pbr_material("Streetlight_Steel", (0.28, 0.30, 0.32, 1.0), metallic=0.75, roughness=0.35)
    mat_streetlight_led = create_pbr_material("Streetlight_LED_Glow", (1.0, 0.98, 0.92, 1.0), emission_color=(1.0, 0.98, 0.92, 1.0), emission_strength=5.5)
    mat_highway_green = create_pbr_material("Sign_Highway_Green", (0.03, 0.28, 0.12, 1.0), roughness=0.35)
    mat_sign_white = create_pbr_material("Sign_Text_White", (0.96, 0.96, 0.96, 1.0), roughness=0.25)
    mat_portal_stone = create_pbr_material("Portal_Stone_Beige", (0.90, 0.88, 0.84, 1.0), roughness=0.5)
    mat_security_cabin = create_pbr_material("Security_Cabin_Wall", (0.88, 0.86, 0.82, 1.0), roughness=0.5)
    mat_cabin_roof = create_pbr_material("Security_Cabin_Roof", (0.18, 0.24, 0.35, 1.0), roughness=0.4)
    mat_barrier_red = create_pbr_material("Barrier_Striped_Red", (0.85, 0.12, 0.12, 1.0), roughness=0.3)
    mat_barrier_white = create_pbr_material("Barrier_Striped_White", (0.95, 0.95, 0.95, 1.0), roughness=0.3)
    mat_plot_pillar = create_pbr_material("Plot_Boundary_Pillar", (0.85, 0.85, 0.85, 1.0), roughness=0.6)
    mat_plot_hedge = create_pbr_material("Plot_Green_Hedge", (0.15, 0.38, 0.12, 1.0), roughness=0.85)
    mat_bench_wood = create_pbr_material("Park_Bench_Wood", (0.55, 0.38, 0.22, 1.0), roughness=0.6)
    mat_cast_iron = create_pbr_material("Cast_Iron_Black", (0.12, 0.12, 0.14, 1.0), metallic=0.85, roughness=0.4)
    mat_bin_green = create_pbr_material("Bin_Organic_Green", (0.12, 0.55, 0.22, 1.0), roughness=0.4)
    mat_bin_blue = create_pbr_material("Bin_Recycle_Blue", (0.12, 0.38, 0.75, 1.0), roughness=0.4)'''

content = content.replace(old_mats_anchor, new_mats)

# 4. Road 3/B extension in Part 3
old_r3b = '''    r3b_w = 8.0
    r3b_x = -44.5
    r3b_y_start = road_y  # -35.0m
    r3b_y_end = 40.0
    r3b_len = r3b_y_end - r3b_y_start # 75m
    r3b_center_y = (r3b_y_start + r3b_y_end) / 2.0 # 2.5m'''

new_r3b = '''    r3b_w = 8.0
    r3b_x = -44.5
    r3b_y_start = road_y  # -35.0m
    r3b_y_end = 62.0  # Extended to 62.0m to connect seamlessly into Road 4 at Y=58m
    r3b_len = r3b_y_end - r3b_y_start  # 97.0m
    r3b_center_y = (r3b_y_start + r3b_y_end) / 2.0  # 13.5m'''

content = content.replace(old_r3b, new_r3b)

old_r3b_dashes = '''    # Road 3/B Center White Dashed Lines
    for d_idx in range(8):
        dash_y = -26.0 + d_idx * 8.0
        add_cube(f"Road3B_Dash_{d_idx}", (0.22, 4.0, 0.02), (r3b_x, dash_y, 0.22), material=mat_white_line, collection=c_infra)

    # Road 3/B Avenue Trees along West Sidewalk
    for t_idx in range(4):'''

new_r3b_dashes = '''    # Road 3/B Center White Dashed Lines
    for d_idx in range(11):
        dash_y = -26.0 + d_idx * 8.0
        add_cube(f"Road3B_Dash_{d_idx}", (0.22, 4.0, 0.02), (r3b_x, dash_y, 0.22), material=mat_white_line, collection=c_infra)

    # Road 3/B Avenue Trees along West Sidewalk
    for t_idx in range(5):'''

content = content.replace(old_r3b_dashes, new_r3b_dashes)

# 5. Part 8 Implementation
old_part8 = '''    # =========================================================================
    # PART 8: CLEAN ROADWAY & PRISTINE WALKING NETWORK (ZERO PHYSICAL OBSTACLES)
    # =========================================================================
    print("8. Roadway & Walkway Quality Check: Ensuring pristine asphalt with zero physical obstacles...")
    # Dynamic navigation route lines are drawn on-demand in the Web HUD canvas / Three.js overlays,
    # leaving the physical 3D asphalt roads and sidewalks completely clean, uncluttered, and realistic.'''

new_part8 = '''    # =========================================================================
    # PART 8: GOOGLE MAPS SURROUNDING INFRASTRUCTURE & URBAN CONTEXT
    # =========================================================================
    print("8. Real Google Maps Surrounding Infrastructure & Urban Context...")

    # 8.1 West Central Avenue Grand Entrance Portal & Security Checkpost
    # Google Maps Reference: Swadesh Sunvalley Block-C Main Portal towards Satarkul Rd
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

    # 8.2 Road 4 (North Boundary Road) & Junction with Road 3/B & North Parking
    # Google Maps Reference: East-West sector road north of Madrasa/Mosque
    r4_w = 7.5
    r4_y = 58.0
    r4_x_start = -85.0
    r4_x_end = 65.0
    r4_len = r4_x_end - r4_x_start  # 150m
    r4_center_x = (r4_x_start + r4_x_end) / 2.0  # -10.0m
    # Road 4 Asphalt Roadway
    add_cube("Road4_Asphalt_Road", (r4_len, r4_w, 0.16), (r4_center_x, r4_y, 0.05), material=mat_asphalt, collection=c_surroundings)
    # North and South Curbs along Road 4
    add_cube("Road4_Curb_North", (r4_len, 0.35, 0.28), (r4_center_x, r4_y + r4_w/2.0, 0.15), material=mat_curb, collection=c_surroundings)
    add_cube("Road4_Curb_South", (r4_len, 0.35, 0.28), (r4_center_x, r4_y - r4_w/2.0, 0.15), material=mat_curb, collection=c_surroundings)
    # Road 4 White Dashed Center Line
    for d4_i in range(14):
        d4_x = r4_x_start + 6.0 + d4_i * 10.0
        add_cube(f"Road4_Dash_{d4_i}", (4.5, 0.22, 0.02), (d4_x, r4_y, 0.22), material=mat_white_line, collection=c_surroundings)

    # 8.3 4-Way Intersection Overhead Wayfinding Gantry
    # Located at X = -28.0m on Central Avenue
    build_overhead_gantry(
        "Intersection_Wayfinding_Gantry",
        location=Vector((-28.0, road_y, 0)),
        span=16.0,
        clearance=5.8,
        collection=c_surroundings,
        truss_mat=mat_truss,
        sign_mat=mat_highway_green,
        text_mat=mat_sign_white
    )

    # 8.4 Modern LED Streetlight Network along Central Ave, Road 3/B, South Connector, and Road 4
    # Streetlights strictly placed on sidewalks/curbs, keeping asphalt 100% clean and driveable!
    # Central Avenue North Sidewalk (Y = -27.6m, light arm pointing South)
    ca_north_x = [-88.0, -66.0, -52.0, -36.0, -16.0, 6.0, 28.0, 50.0, 72.0, 94.0, 116.0, 138.0, 154.0]
    for idx, sx in enumerate(ca_north_x):
        build_modern_streetlight(f"Streetlight_CA_North_{idx}", location=Vector((sx, road_y + 7.4, 0.1)), rotation_z=math.pi, collection=c_surroundings, steel_mat=mat_streetlight_steel, light_mat=mat_streetlight_led)

    # Central Avenue South Sidewalk (Y = -42.4m, light arm pointing North)
    ca_south_x = [-88.0, -66.0, -44.0, -28.0, -12.0, 10.0, 32.0, 54.0, 76.0, 98.0, 120.0, 142.0, 154.0]
    for idx, sx in enumerate(ca_south_x):
        build_modern_streetlight(f"Streetlight_CA_South_{idx}", location=Vector((sx, road_y - 7.4, 0.1)), rotation_z=0.0, collection=c_surroundings, steel_mat=mat_streetlight_steel, light_mat=mat_streetlight_led)

    # Road 3/B West Sidewalk (X = -49.7m, light arm pointing East)
    for idx, sy in enumerate([-18.0, 0.0, 18.0, 34.0, 50.0]):
        build_modern_streetlight(f"Streetlight_R3B_West_{idx}", location=Vector((r3b_x - r3b_w/2.0 - 1.2, sy, 0.1)), rotation_z=-math.pi/2.0, collection=c_surroundings, steel_mat=mat_streetlight_steel, light_mat=mat_streetlight_led)

    # Road 3/B East Sidewalk (X = -39.3m, light arm pointing West)
    for idx, sy in enumerate([-18.0, 0.0, 18.0, 34.0, 50.0]):
        build_modern_streetlight(f"Streetlight_R3B_East_{idx}", location=Vector((r3b_x + r3b_w/2.0 + 1.2, sy, 0.1)), rotation_z=math.pi/2.0, collection=c_surroundings, steel_mat=mat_streetlight_steel, light_mat=mat_streetlight_led)

    # South Connector Road (X = -25.2m and -14.8m)
    for idx, sy in enumerate([-48.0, -62.0, -74.0]):
        build_modern_streetlight(f"Streetlight_SC_West_{idx}", location=Vector((cf_x - 5.2, sy, 0.1)), rotation_z=-math.pi/2.0, collection=c_surroundings, steel_mat=mat_streetlight_steel, light_mat=mat_streetlight_led)
        build_modern_streetlight(f"Streetlight_SC_East_{idx}", location=Vector((cf_x + 5.2, sy, 0.1)), rotation_z=math.pi/2.0, collection=c_surroundings, steel_mat=mat_streetlight_steel, light_mat=mat_streetlight_led)

    # Road 4 Streetlights (Y = 62.5m, light arm pointing South)
    for idx, sx in enumerate([-75.0, -55.0, -35.0, -15.0, 5.0, 25.0, 45.0, 60.0]):
        build_modern_streetlight(f"Streetlight_R4_{idx}", location=Vector((sx, r4_y + r4_w/2.0 + 0.8, 0.1)), rotation_z=math.pi, collection=c_surroundings, steel_mat=mat_streetlight_steel, light_mat=mat_streetlight_led)

    # 8.5 Sunvalley Lake & Waterfront Promenade
    # Google Maps Reference: Scenic water retention canal on Eastern border of Sunvalley Block C
    build_sunvalley_lake(
        "Sunvalley_Eastern_Lake",
        bounds=(155.0, 192.0, -82.0, 48.0),
        collection=c_surroundings,
        water_mat=mat_lake_water,
        riprap_mat=mat_riprap_stone,
        boardwalk_mat=mat_boardwalk_timber,
        railing_mat=mat_boardwalk_railing,
        bollard_mat=mat_bollard_steel,
        light_mat=mat_bollard_glow
    )

    # 8.6 Block C Demarcated Residential Plots & Landscaped Hedges
    # Plot 1: South of Central Ave, West of South Connector
    build_housing_plot_boundary("Plot_01_BlockC", origin=(-85.0, -74.0), size=(54.0, 28.0), collection=c_surroundings, pillar_mat=mat_plot_pillar, hedge_mat=mat_plot_hedge)
    # Plot 3: South of Central Ave, East of South Connector
    build_housing_plot_boundary("Plot_03_BlockC", origin=(-10.0, -74.0), size=(52.0, 28.0), collection=c_surroundings, pillar_mat=mat_plot_pillar, hedge_mat=mat_plot_hedge)
    # Plot 5: North of Central Ave, West of Road 3/B, South of Madrasa
    build_housing_plot_boundary("Plot_05_BlockC", origin=(-85.0, -24.0), size=(32.0, 24.0), collection=c_surroundings, pillar_mat=mat_plot_pillar, hedge_mat=mat_plot_hedge)
    # Plot 7: North of Central Ave, East of Mosque
    build_housing_plot_boundary("Plot_07_BlockC", origin=(35.0, -24.0), size=(48.0, 30.0), collection=c_surroundings, pillar_mat=mat_plot_pillar, hedge_mat=mat_plot_hedge)

    # 8.7 Sidewalk Pedestrian Amenities (Park Benches, Recycling Bins)
    # Contemporary Benches along Central Avenue under palms
    for b_idx, bx in enumerate([-60.0, 14.0, 78.0, 126.0]):
        build_park_bench(f"Avenue_Bench_North_{b_idx}", location=Vector((bx, road_y + 7.4, 0.1)), rotation_z=0.0, collection=c_surroundings, wood_mat=mat_bench_wood, iron_mat=mat_cast_iron)
    for b_idx, bx in enumerate([-58.0, 22.0, 84.0]):
        build_park_bench(f"Avenue_Bench_South_{b_idx}", location=Vector((bx, road_y - 7.4, 0.1)), rotation_z=math.pi, collection=c_surroundings, wood_mat=mat_bench_wood, iron_mat=mat_cast_iron)

    # Dual Recycling Bins along Central Avenue Sidewalks
    for r_idx, rx in enumerate([-48.0, 38.0, 100.0]):
        build_dual_recycling_bin(f"Avenue_Recycle_North_{r_idx}", location=Vector((rx, road_y + 7.4, 0.1)), collection=c_surroundings, steel_mat=mat_cast_iron, green_mat=mat_bin_green, blue_mat=mat_bin_blue)
    for r_idx, rx in enumerate([-18.0, 60.0]):
        build_dual_recycling_bin(f"Avenue_Recycle_South_{r_idx}", location=Vector((rx, road_y - 7.4, 0.1)), collection=c_surroundings, steel_mat=mat_cast_iron, green_mat=mat_bin_green, blue_mat=mat_bin_blue)'''

content = content.replace(old_part8, new_part8)

# 6. Add Cam 5 & Cam 6 in Part 9
old_cam4_block = '''    cam4 = bpy.data.objects.new("Cam_ChinaField_South", cam_data4)
    c_lighting.objects.link(cam4)
    cam4.location = Vector((-20.0, -185.0, 52.0))
    cam4.rotation_euler = Euler((math.radians(66.0), 0.0, 0.0), 'XYZ')'''

new_cams_block = '''    cam4 = bpy.data.objects.new("Cam_ChinaField_South", cam_data4)
    c_lighting.objects.link(cam4)
    cam4.location = Vector((-20.0, -185.0, 52.0))
    cam4.rotation_euler = Euler((math.radians(66.0), 0.0, 0.0), 'XYZ')

    # Camera 5: West Entrance Portal & Security Checkpost View
    cam_data5 = bpy.data.cameras.new("Cam_West_Portal_Data")
    cam_data5.lens = 28.0
    cam_data5.clip_start = 0.5
    cam_data5.clip_end = 800.0
    cam5 = bpy.data.objects.new("Cam_West_Portal", cam_data5)
    c_lighting.objects.link(cam5)
    cam5.location = Vector((-125.0, -58.0, 18.0))
    cam5.rotation_euler = Euler((math.radians(72.0), 0.0, math.radians(-55.0)), 'XYZ')

    # Camera 6: Sunvalley Lake & Eastern Waterfront Promenade View
    cam_data6 = bpy.data.cameras.new("Cam_Eastern_Lake_Data")
    cam_data6.lens = 26.0
    cam_data6.clip_start = 0.5
    cam_data6.clip_end = 900.0
    cam6 = bpy.data.objects.new("Cam_Eastern_Lake", cam_data6)
    c_lighting.objects.link(cam6)
    cam6.location = Vector((135.0, -115.0, 32.0))
    cam6.rotation_euler = Euler((math.radians(68.0), 0.0, math.radians(25.0)), 'XYZ')'''

content = content.replace(old_cam4_block, new_cams_block)

# 7. Add Render 5 & Render 6 in Part 10
old_render4_block = '''    # Render 4: China Field Sports Arena & Kashful Fields
    print("\\nRendering 4/4: China Field & Kashful Fields...")
    scene.camera = cam4
    scene.render.filepath = os.path.abspath("renders/china_field_and_kashful.png")
    bpy.ops.render.render(write_still=True)
    print("Rendered: renders/china_field_and_kashful.png")'''

new_renders_block = '''    # Render 4: China Field Sports Arena & Kashful Fields
    print("\\nRendering 4/6: China Field & Kashful Fields...")
    scene.camera = cam4
    scene.render.filepath = os.path.abspath("renders/china_field_and_kashful.png")
    bpy.ops.render.render(write_still=True)
    print("Rendered: renders/china_field_and_kashful.png")

    # Render 5: West Entrance Portal & Security Checkpost
    print("\\nRendering 5/6: West Central Avenue Grand Portal...")
    scene.camera = cam5
    scene.render.filepath = os.path.abspath("renders/west_entrance_portal_showcase.png")
    bpy.ops.render.render(write_still=True)
    print("Rendered: renders/west_entrance_portal_showcase.png")

    # Render 6: Sunvalley Eastern Lake Waterfront Promenade
    print("\\nRendering 6/6: Sunvalley Eastern Lake Waterfront Promenade...")
    scene.camera = cam6
    scene.render.filepath = os.path.abspath("renders/sunvalley_lake_waterfront_showcase.png")
    bpy.ops.render.render(write_still=True)
    print("Rendered: renders/sunvalley_lake_waterfront_showcase.png")'''

content = content.replace(old_render4_block, new_renders_block)

with open('scripts/generate_reunion_venue_master_production.py', 'w', encoding='utf-8') as f:
    f.write(content)

print(">>> Successfully applied Phase 21 updates to scripts/generate_reunion_venue_master_production.py! <<<")
