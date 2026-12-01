"""
Integration script to insert full real-world satellite architectural landmarks into generate_reunion_venue_master_production.py
"""
import re

def integrate():
    with open('scripts/generate_reunion_venue_master_production.py') as f:
        content = f.read()

    # 1. Update add_cube signature
    old_add_cube = "def add_cube(name, size, location, material=None, collection=None):"
    new_add_cube = """def add_cube(name, size, location, material=None, collection=None, rotation_z=0.0):"""
    assert old_add_cube in content, "add_cube signature not found"
    
    # And inside add_cube:
    old_cube_body = """    obj.location = Vector(location)
    if material:
        obj.data.materials.append(material)
    return obj"""
    new_cube_body = """    obj.location = Vector(location)
    if rotation_z != 0.0:
        obj.rotation_euler = Euler((0, 0, rotation_z), 'XYZ')
    if material:
        obj.data.materials.append(material)
    return obj"""
    assert old_cube_body in content, "cube body not found"

    content = content.replace(old_add_cube, new_add_cube, 1)
    content = content.replace(old_cube_body, new_cube_body, 1)

    # 2. Update add_cylinder signature
    old_add_cyl = "def add_cylinder(name, radius, depth, location, vertices=16, material=None, collection=None):"
    new_add_cyl = "def add_cylinder(name, radius, depth, location, vertices=16, material=None, collection=None, rotation_euler=(0,0,0)):"
    assert old_add_cyl in content, "add_cylinder signature not found"

    old_cyl_body = """    obj.location = Vector(location)
    if material:
        obj.data.materials.append(material)
    return obj"""
    new_cyl_body = """    obj.location = Vector(location)
    if any(r != 0 for r in rotation_euler):
        obj.rotation_euler = Euler(rotation_euler, 'XYZ')
    if material:
        obj.data.materials.append(material)
    return obj"""
    assert old_cyl_body in content, "cylinder body not found"

    content = content.replace(old_add_cyl, new_add_cyl, 1)
    content = content.replace(old_cyl_body, new_cyl_body, 1)

    # 3. Add builder functions right before def generate_master_production_scene
    builders_code = '''
# =========================================================================
# PHASE 28: GOOGLE MAPS SATELLITE GROUND TRUTH ARCHITECTURAL BUILDERS
# (Central Angled Tower, GOLPHAGRIHO, Prime Tower, Kitchen, Pravin Plot)
# =========================================================================

def build_central_angled_tower(name, location, rotation_deg=-28.0, collection=None, mats=None):
    """
    Iconic wedge-shaped angled multistory concrete tower from Google Maps satellite.
    Location: X = -10.0m, Y = -58.0m (Middle tier, directly facing Central Avenue)
    """
    rot_rad = math.radians(rotation_deg)
    cos_a, sin_a = math.cos(rot_rad), math.sin(rot_rad)
    base_x, base_y, base_z = location
    
    def rot_pt(lx, ly):
        rx = lx * cos_a - ly * sin_a
        ry = lx * sin_a + ly * cos_a
        return (base_x + rx, base_y + ry)

    # 1. Concrete Base Plinth
    p_w, p_d, p_h = 36.0, 24.0, 0.8
    add_cube(f"{name}_Plinth", (p_w, p_d, p_h), (base_x, base_y, base_z), material=mats['concrete_slab'], collection=collection, rotation_z=rot_rad)

    # 2. Ground Floor Commercial Podium / Lobby (Double Height 4.2m)
    add_cube(f"{name}_GroundPodium", (32.0, 20.0, 4.2), (base_x, base_y, base_z + p_h), material=mats['glass'], collection=collection, rotation_z=rot_rad)
    add_cube(f"{name}_PodiumCanopy", (34.0, 22.0, 0.35), (base_x, base_y, base_z + p_h + 4.2), material=mats['frame'], collection=collection, rotation_z=rot_rad)

    # 3. Floors 1 to 4: Main Angled High-Rise Body (Cantilevered concrete slabs and glass)
    cur_z = base_z + p_h + 4.55
    floor_h = 3.4
    for fl in range(1, 5):
        add_cube(f"{name}_FloorSlab_{fl}", (32.4, 20.4, 0.35), (base_x, base_y, cur_z), material=mats['concrete_slab'], collection=collection, rotation_z=rot_rad)
        add_cube(f"{name}_FloorBody_{fl}", (30.0, 18.0, floor_h - 0.35), (base_x, base_y, cur_z + 0.35), material=mats['facade'], collection=collection, rotation_z=rot_rad)
        add_cube(f"{name}_FloorGlass_{fl}", (30.4, 18.4, 1.8), (base_x, base_y, cur_z + 1.1), material=mats['glass'], collection=collection, rotation_z=rot_rad)
        for l_offset in [-14.5, 14.5]:
            lx, ly = rot_pt(l_offset, 0)
            add_cube(f"{name}_Louver_{fl}_{l_offset}", (0.8, 18.8, floor_h), (lx, ly, cur_z), material=mats['accent'], collection=collection, rotation_z=rot_rad)
        cur_z += floor_h

    # 4. Floor 5: First Stepped Setback with Rooftop Terrace
    add_cube(f"{name}_FloorSlab_5", (26.0, 16.0, 0.35), (base_x, base_y, cur_z), material=mats['concrete_slab'], collection=collection, rotation_z=rot_rad)
    add_cube(f"{name}_FloorBody_5", (24.0, 14.0, floor_h - 0.35), (base_x, base_y, cur_z + 0.35), material=mats['facade'], collection=collection, rotation_z=rot_rad)
    add_cube(f"{name}_FloorGlass_5", (24.4, 14.4, 1.8), (base_x, base_y, cur_z + 1.1), material=mats['glass'], collection=collection, rotation_z=rot_rad)
    add_cube(f"{name}_TerraceRailing_5", (26.2, 16.2, 1.1), (base_x, base_y, cur_z + 0.35), material=mats['glass'], collection=collection, rotation_z=rot_rad)
    cur_z += floor_h

    # 5. Floor 6: Penthouse Setback
    add_cube(f"{name}_FloorSlab_6", (20.0, 12.0, 0.35), (base_x, base_y, cur_z), material=mats['concrete_slab'], collection=collection, rotation_z=rot_rad)
    add_cube(f"{name}_FloorBody_6", (18.0, 10.0, 3.2), (base_x, base_y, cur_z + 0.35), material=mats['facade'], collection=collection, rotation_z=rot_rad)
    add_cube(f"{name}_FloorGlass_6", (18.4, 10.4, 1.8), (base_x, base_y, cur_z + 1.0), material=mats['glass'], collection=collection, rotation_z=rot_rad)
    cur_z += 3.55

    # 6. Rooftop Mechanical Penthouse & Lift Machine Room
    add_cube(f"{name}_RoofMech", (8.0, 6.0, 3.2), (base_x, base_y, cur_z), material=mats['frame'], collection=collection, rotation_z=rot_rad)
    t1_x, t1_y = rot_pt(-2.0, 1.8)
    t2_x, t2_y = rot_pt(2.0, 1.8)
    add_cylinder(f"{name}_WaterTank_1", 1.2, 2.2, (t1_x, t1_y, cur_z + 3.2), material=mats['metal'], collection=collection)
    add_cylinder(f"{name}_WaterTank_2", 1.2, 2.2, (t2_x, t2_y, cur_z + 3.2), material=mats['metal'], collection=collection)
    
    mast_x, mast_y = rot_pt(0, -1.5)
    add_cylinder(f"{name}_TelecomMast", 0.12, 7.0, (mast_x, mast_y, cur_z + 3.2), vertices=8, material=mats['metal'], collection=collection)

    # 7. Front Landscaped Forecourt & Driveway
    fc_x, fc_y = rot_pt(0, 16.0)
    add_cube(f"{name}_ForecourtPaving", (28.0, 12.0, 0.12), (fc_x, fc_y, base_z + 0.05), material=mats['paving'], collection=collection, rotation_z=rot_rad)


def build_golphagriho(name, location, collection=None, mats=None):
    """
    Demarcated Golf Pavilion & Clubhouse compound.
    Location: X = -65.0m, Y = -58.0m (Middle tier, west of Central Tower)
    """
    gx, gy, gz = location
    add_cube(f"{name}_TurfBase", (38.0, 30.0, 0.12), (gx, gy, gz + 0.04), material=mats['putting_turf'], collection=collection)
    
    deck_x, deck_y = gx - 6.0, gy - 2.0
    add_cube(f"{name}_TimberDeck", (18.0, 12.0, 0.4), (deck_x, deck_y, gz + 0.1), material=mats['wood_deck'], collection=collection)
    add_cube(f"{name}_ClubhouseBuilding", (14.0, 9.0, 3.6), (deck_x, deck_y, gz + 0.5), material=mats['clubhouse_wall'], collection=collection)
    add_cube(f"{name}_GlassFront", (14.2, 2.0, 2.8), (deck_x, deck_y + 3.5, gz + 0.5), material=mats['glass'], collection=collection)
    
    add_cube(f"{name}_PergolaRoof", (17.0, 11.0, 0.3), (deck_x, deck_y, gz + 4.1), material=mats['wood_deck'], collection=collection)
    for p_x in [-7.5, 7.5]:
        for p_y in [-4.5, 4.5]:
            add_cylinder(f"{name}_PergolaPost_{p_x}_{p_y}", 0.12, 3.6, (deck_x + p_x, deck_y + p_y, gz + 0.5), vertices=8, material=mats['metal'], collection=collection)

    for idx, (hx, hy) in enumerate([(gx + 7.0, gy + 5.0), (gx + 12.0, gy - 4.0), (gx + 3.0, gy - 8.0)]):
        add_cylinder(f"{name}_HoleCup_{idx}", 0.3, 0.02, (hx, hy, gz + 0.16), vertices=16, material=mats['metal'], collection=collection)
        add_cylinder(f"{name}_FlagStick_{idx}", 0.025, 2.2, (hx, hy, gz + 0.16), vertices=6, material=mats['flag_pole'], collection=collection)
        add_cube(f"{name}_FlagPennant_{idx}", (0.35, 0.02, 0.22), (hx + 0.18, hy, gz + 2.1), material=mats['flag_red'], collection=collection)

    add_cube(f"{name}_BorderHedge_N", (38.0, 0.8, 1.1), (gx, gy + 14.6, gz + 0.1), material=mats['hedge'], collection=collection)
    add_cube(f"{name}_BorderHedge_S", (38.0, 0.8, 1.1), (gx, gy - 14.6, gz + 0.1), material=mats['hedge'], collection=collection)
    add_cube(f"{name}_BorderHedge_W", (0.8, 29.2, 1.1), (gx - 18.6, gy, gz + 0.1), material=mats['hedge'], collection=collection)
    add_cube(f"{name}_BorderHedge_E", (0.8, 29.2, 1.1), (gx + 18.6, gy, gz + 0.1), material=mats['hedge'], collection=collection)

    add_cube(f"{name}_GatePillar_L", (0.8, 0.8, 3.2), (gx - 3.5, gy + 14.6, gz), material=mats['stone'], collection=collection)
    add_cube(f"{name}_GatePillar_R", (0.8, 0.8, 3.2), (gx + 3.5, gy + 14.6, gz), material=mats['stone'], collection=collection)
    add_cube(f"{name}_GateArch", (7.8, 0.9, 0.7), (gx, gy + 14.6, gz + 3.2), material=mats['stone'], collection=collection)
    add_cube(f"{name}_Signboard", (6.5, 0.3, 0.9), (gx, gy + 14.6, gz + 3.9), material=mats['sign_green'], collection=collection)


def build_prime_tower(name, location, collection=None, mats=None):
    """
    Multi-story residential tower under active construction.
    Location: X = -120.0m, Y = -58.0m (Middle tier, west of Golphagriho)
    """
    px, py, pz = location
    add_cube(f"{name}_Plinth", (34.0, 26.0, 0.8), (px, py, pz), material=mats['concrete_slab'], collection=collection)

    cols_x = [-13.5, -4.5, 4.5, 13.5]
    cols_y = [-9.0, 0.0, 9.0]
    total_h = 20.4
    floor_h = 3.4
    
    for cx in cols_x:
        for cy in cols_y:
            add_cube(f"{name}_Col_{cx}_{cy}", (0.6, 0.6, total_h), (px + cx, py + cy, pz + 0.8), material=mats['concrete_frame'], collection=collection)
            add_cylinder(f"{name}_Rebar_{cx}_{cy}", 0.02, 1.8, (px + cx, py + cy, pz + 0.8 + total_h), vertices=4, material=mats['rebar'], collection=collection)

    for fl in range(1, 7):
        fl_z = pz + 0.8 + (fl - 1) * floor_h
        add_cube(f"{name}_Slab_{fl}", (32.0, 24.0, 0.35), (px, py, fl_z), material=mats['concrete_slab'], collection=collection)

    for fl in [1, 2]:
        fl_z = pz + 1.15 + (fl - 1) * floor_h
        for bx in [-9.0, 9.0]:
            add_cube(f"{name}_Brick_N_{fl}_{bx}", (7.5, 0.28, floor_h - 0.35), (px + bx, py + 9.0, fl_z), material=mats['brick'], collection=collection)
            add_cube(f"{name}_Brick_S_{fl}_{bx}", (7.5, 0.28, floor_h - 0.35), (px + bx, py - 9.0, fl_z), material=mats['brick'], collection=collection)
        add_cube(f"{name}_Brick_E_{fl}", (0.28, 17.5, floor_h - 0.35), (px + 13.5, py, fl_z), material=mats['brick'], collection=collection)
        add_cube(f"{name}_Brick_W_{fl}", (0.28, 17.5, floor_h - 0.35), (px - 13.5, py, fl_z), material=mats['brick'], collection=collection)

    fl3_z = pz + 1.15 + 2 * floor_h
    add_cube(f"{name}_Brick_L3_N", (8.0, 0.28, 1.4), (px - 9.0, py + 9.0, fl3_z), material=mats['brick'], collection=collection)
    add_cube(f"{name}_Brick_L3_E", (0.28, 12.0, 1.4), (px + 13.5, py, fl3_z), material=mats['brick'], collection=collection)

    for s_i in range(5):
        sy = py - 8.0 + s_i * 4.0
        add_cylinder(f"{name}_ScaffoldPost_{s_i}", 0.05, 18.0, (px - 14.8, sy, pz + 0.8), vertices=6, material=mats['scaffold_bamboo'], collection=collection)
    for sz in [4.2, 7.6, 11.0, 14.4]:
        add_cube(f"{name}_ScaffoldPlank_{sz}", (0.8, 18.0, 0.08), (px - 14.8, py, pz + sz), material=mats['scaffold_bamboo'], collection=collection)

    add_cube(f"{name}_Hoarding_N", (36.0, 0.15, 2.4), (px, py + 14.0, pz), material=mats['hoarding'], collection=collection)
    add_cube(f"{name}_Hoarding_S", (36.0, 0.15, 2.4), (px, py - 14.0, pz), material=mats['hoarding'], collection=collection)
    add_cube(f"{name}_Signboard", (6.5, 0.2, 2.2), (px, py + 14.2, pz + 2.4), material=mats['sign_navy'], collection=collection)


def build_as_sunnah_kitchen(name, location, collection=None, mats=None):
    """
    As-Sunnah Foundation Central Kitchen & Catering compound.
    Location: X = -55.0m, Y = -155.0m (along South Avenue, directly west of Chinese Sports Club)
    """
    kx, ky, kz = location
    add_cube(f"{name}_Apron", (48.0, 36.0, 0.15), (kx, ky, kz + 0.05), material=mats['paving'], collection=collection)

    bldg_x, bldg_y = kx - 5.0, ky - 3.0
    add_cube(f"{name}_MainBldg", (26.0, 18.0, 4.8), (bldg_x, bldg_y, kz + 0.15), material=mats['kitchen_wall'], collection=collection)
    add_cube(f"{name}_Roof", (28.0, 20.0, 1.4), (bldg_x, bldg_y, kz + 4.95), material=mats['corrugated_roof'], collection=collection)

    for c_i, c_offset in enumerate([-8.0, 0.0, 8.0]):
        add_cylinder(f"{name}_ExhaustChimney_{c_i}", 0.45, 2.8, (bldg_x + c_offset, bldg_y, kz + 5.6), vertices=12, material=mats['metal'], collection=collection)
        add_cylinder(f"{name}_ChimneyCap_{c_i}", 0.7, 0.25, (bldg_x + c_offset, bldg_y, kz + 8.4), vertices=12, material=mats['metal'], collection=collection)

    for bay_i, bay_x in enumerate([-6.0, 0.0, 6.0]):
        add_cube(f"{name}_ShutterBay_{bay_i}", (4.2, 0.25, 3.2), (bldg_x + bay_x, bldg_y + 9.1, kz + 0.2), material=mats['shutter'], collection=collection)

    add_cube(f"{name}_ColdStorage", (8.0, 6.0, 3.4), (bldg_x + 16.0, bldg_y, kz + 0.15), material=mats['metal'], collection=collection)

    wt_x, wt_y = bldg_x + 16.0, bldg_y - 8.0
    for leg_x in [-2.0, 2.0]:
        for leg_y in [-2.0, 2.0]:
            add_cylinder(f"{name}_WaterLeg_{leg_x}_{leg_y}", 0.08, 5.0, (wt_x + leg_x, wt_y + leg_y, kz + 0.15), vertices=6, material=mats['metal'], collection=collection)
    add_cube(f"{name}_WaterPlatform", (5.2, 5.2, 0.25), (wt_x, wt_y, kz + 5.15), material=mats['metal'], collection=collection)
    for tx in [-1.2, 1.2]:
        for ty in [-1.2, 1.2]:
            add_cylinder(f"{name}_PolyTank_{tx}_{ty}", 0.8, 1.8, (wt_x + tx, wt_y + ty, kz + 5.4), vertices=16, material=mats['poly_tank_blue'], collection=collection)

    lpg_x, lpg_y = bldg_x - 14.5, bldg_y - 4.0
    add_cube(f"{name}_LPGCage", (3.2, 5.0, 2.4), (lpg_x, lpg_y, kz + 0.15), material=mats['hazard_yellow'], collection=collection)
    for g_i in range(4):
        add_cylinder(f"{name}_GasCylinder_{g_i}", 0.22, 1.1, (lpg_x, lpg_y - 1.5 + g_i * 1.0, kz + 0.2), vertices=12, material=mats['flag_red'], collection=collection)

    for v_i, vx in enumerate([kx - 8.0, kx + 4.0]):
        add_cube(f"{name}_DeliveryVan_{v_i}_Body", (4.6, 2.1, 1.8), (vx, ky + 11.0, kz + 0.2), material=mats['van_white'], collection=collection)
        add_cube(f"{name}_DeliveryVan_{v_i}_Cab", (1.6, 2.0, 1.3), (vx, ky + 13.5, kz + 0.2), material=mats['van_blue'], collection=collection)

    add_cube(f"{name}_Wall_S", (48.0, 0.4, 2.0), (kx, ky - 18.0, kz), material=mats['kitchen_wall'], collection=collection)
    add_cube(f"{name}_Wall_W", (0.4, 36.0, 2.0), (kx - 24.0, ky, kz), material=mats['kitchen_wall'], collection=collection)
    add_cube(f"{name}_Wall_E", (0.4, 36.0, 2.0), (kx + 24.0, ky, kz), material=mats['kitchen_wall'], collection=collection)
    add_cube(f"{name}_Wall_NW", (16.0, 0.4, 2.0), (kx - 16.0, ky + 18.0, kz), material=mats['kitchen_wall'], collection=collection)
    add_cube(f"{name}_Wall_NE", (16.0, 0.4, 2.0), (kx + 16.0, ky + 18.0, kz), material=mats['kitchen_wall'], collection=collection)
    add_cube(f"{name}_GatePillar_L", (0.9, 0.9, 3.5), (kx - 8.0, ky + 18.0, kz), material=mats['stone'], collection=collection)
    add_cube(f"{name}_GatePillar_R", (0.9, 0.9, 3.5), (kx + 8.0, ky + 18.0, kz), material=mats['stone'], collection=collection)
    add_cube(f"{name}_GateHeader", (17.0, 1.0, 0.8), (kx, ky + 18.0, kz + 3.5), material=mats['stone'], collection=collection)
    add_cube(f"{name}_Signboard", (15.0, 0.3, 1.1), (kx, ky + 18.2, kz + 4.3), material=mats['sign_green'], collection=collection)


def build_rehana_pravin_plot(name, location, collection=None, mats=None):
    """
    Demarcated residential plot at southwest corner.
    Location: X = -115.0m, Y = -155.0m (along South Avenue, west of As Sunnah Kitchen)
    """
    rx, ry, rz = location
    pw, pd = 38.0, 30.0
    add_cube(f"{name}_Lawn", (pw, pd, 0.12), (rx, ry, rz + 0.04), material=mats['grass'], collection=collection)

    hw, hd = pw / 2.0, pd / 2.0
    for c_name, cx, cy in [("NW", -hw, hd), ("NE", hw, hd), ("SW", -hw, -hd), ("SE", hw, -hd)]:
        add_cube(f"{name}_Pillar_{c_name}", (0.6, 0.6, 1.4), (rx + cx, ry + cy, rz), material=mats['pillar_white'], collection=collection)
        add_cylinder(f"{name}_PillarCap_{c_name}", 0.35, 0.3, (rx + cx, ry + cy, rz + 1.4), vertices=4, material=mats['pillar_white'], collection=collection)

    add_cube(f"{name}_Hedge_N", (pw - 1.2, 0.7, 0.9), (rx, ry + hd, rz), material=mats['hedge'], collection=collection)
    add_cube(f"{name}_Hedge_S", (pw - 1.2, 0.7, 0.9), (rx, ry - hd, rz), material=mats['hedge'], collection=collection)
    add_cube(f"{name}_Hedge_W", (0.7, pd - 1.2, 0.9), (rx - hw, ry, rz), material=mats['hedge'], collection=collection)
    add_cube(f"{name}_Hedge_E", (0.7, pd - 1.2, 0.9), (rx + hw, ry, rz), material=mats['hedge'], collection=collection)

    add_cube(f"{name}_SignPost_L", (0.15, 0.15, 2.2), (rx - 2.5, ry + hd - 1.5, rz), material=mats['metal'], collection=collection)
    add_cube(f"{name}_SignPost_R", (0.15, 0.15, 2.2), (rx + 2.5, ry + hd - 1.5, rz), material=mats['metal'], collection=collection)
    add_cube(f"{name}_Signboard", (5.8, 0.2, 1.2), (rx, ry + hd - 1.5, rz + 1.6), material=mats['sign_navy'], collection=collection)


def build_south_avenue_grid(name, collection=None, mats=None):
    """
    South Avenue East-West road corridor running in front of Chinese Sports Club,
    As Sunnah Kitchen, and Rehana Pravin Plot at Y = -120.0m.
    Also builds the West Connector sector road running North-South along X = -95.0m.
    """
    sa_y = -120.0
    sa_w = 8.0
    sa_x_start = -170.0
    sa_x_end = 65.0
    sa_len = sa_x_end - sa_x_start  # 235m
    sa_cx = (sa_x_start + sa_x_end) / 2.0  # -52.5m
    
    add_cube(f"{name}_Asphalt", (sa_len, sa_w, 0.16), (sa_cx, sa_y, 0.05), material=mats['asphalt'], collection=collection)
    add_cube(f"{name}_Curb_N", (sa_len, 0.35, 0.28), (sa_cx, sa_y + sa_w / 2.0, 0.15), material=mats['curb'], collection=collection)
    add_cube(f"{name}_Curb_S", (sa_len, 0.35, 0.28), (sa_cx, sa_y - sa_w / 2.0, 0.15), material=mats['curb'], collection=collection)
    add_cube(f"{name}_Sidewalk_N", (sa_len, 2.0, 0.22), (sa_cx, sa_y + sa_w / 2.0 + 1.15, 0.10), material=mats['paving'], collection=collection)
    add_cube(f"{name}_Sidewalk_S", (sa_len, 2.0, 0.22), (sa_cx, sa_y - sa_w / 2.0 - 1.15, 0.10), material=mats['paving'], collection=collection)

    for di in range(23):
        dash_x = sa_x_start + 6.0 + di * 10.0
        add_cube(f"{name}_Dash_{di}", (4.5, 0.22, 0.02), (dash_x, sa_y, 0.22), material=mats['white_line'], collection=collection)

    wc_x = -95.0
    wc_w = 7.5
    wc_y_start = -120.0 + sa_w / 2.0
    wc_y_end = -6.1
    wc_len = abs(wc_y_end - wc_y_start)
    wc_cy = (wc_y_start + wc_y_end) / 2.0
    
    add_cube("WestConnector_Asphalt", (wc_w, wc_len, 0.16), (wc_x, wc_cy, 0.05), material=mats['asphalt'], collection=collection)
    add_cube("WestConnector_Curb_W", (0.35, wc_len, 0.28), (wc_x - wc_w / 2.0, wc_cy, 0.15), material=mats['curb'], collection=collection)
    add_cube("WestConnector_Curb_E", (0.35, wc_len, 0.28), (wc_x + wc_w / 2.0, wc_cy, 0.15), material=mats['curb'], collection=collection)
    add_cube("WestConnector_Sidewalk_W", (1.8, wc_len, 0.22), (wc_x - wc_w / 2.0 - 1.05, wc_cy, 0.10), material=mats['paving'], collection=collection)
    add_cube("WestConnector_Sidewalk_E", (1.8, wc_len, 0.22), (wc_x + wc_w / 2.0 + 1.05, wc_cy, 0.10), material=mats['paving'], collection=collection)

    for wdi in range(10):
        dash_y = wc_y_start + 6.0 + wdi * 10.0
        add_cube(f"WestConnector_Dash_{wdi}", (0.22, 4.5, 0.02), (wc_x, dash_y, 0.22), material=mats['white_line'], collection=collection)
'''

    content = content.replace("def generate_master_production_scene():", builders_code + "\ndef generate_master_production_scene():", 1)

    # 4. Link collection in generate_master_production_scene
    old_col_setup = """    c_skill_institute = bpy.data.collections.new("11_Skill_Institute_BlockD")
    c_routes = bpy.data.collections.new("09_Nav_Routes")
    c_lighting = bpy.data.collections.new("10_Lighting_Cameras")
    
    for c in [c_infra, c_mosque, c_madrasa, c_chinafield, c_kashbon, c_festival, c_parking, c_surroundings, c_skill_institute, c_routes, c_lighting]:
        scene.collection.children.link(c)"""
    new_col_setup = """    c_skill_institute = bpy.data.collections.new("11_Skill_Institute_BlockD")
    c_satellite_landmarks = bpy.data.collections.new("12_Satellite_Landmarks_BlockC")
    c_routes = bpy.data.collections.new("09_Nav_Routes")
    c_lighting = bpy.data.collections.new("10_Lighting_Cameras")
    
    for c in [c_infra, c_mosque, c_madrasa, c_chinafield, c_kashbon, c_festival, c_parking, c_surroundings, c_skill_institute, c_satellite_landmarks, c_routes, c_lighting]:
        scene.collection.children.link(c)"""
    assert old_col_setup in content, "collection setup not found"
    content = content.replace(old_col_setup, new_col_setup, 1)

    # 5. Add new PBR materials
    old_mat_anchor = """    mat_wood_stump = create_pbr_material("Cricket_Stump_Wood", (0.85, 0.72, 0.50, 1.0), roughness=0.4)"""
    new_mats = """    # Phase 28 Real Satellite Ground-Truth Materials
    mat_putting_turf = create_pbr_material("Putting_Turf_Grass", (0.18, 0.52, 0.15, 1.0), roughness=0.6)
    mat_wood_deck = create_pbr_material("Clubhouse_Wood_Deck", (0.55, 0.38, 0.22, 1.0), roughness=0.6)
    mat_clubhouse_wall = create_pbr_material("Clubhouse_Wall_Stucco", (0.88, 0.86, 0.82, 1.0), roughness=0.5)
    mat_flag_pole = create_pbr_material("Flag_Pole_White", (0.95, 0.95, 0.95, 1.0), roughness=0.2)
    mat_flag_red = create_pbr_material("Flag_Red_Pennant", (0.90, 0.12, 0.12, 1.0), roughness=0.3)
    mat_kitchen_wall = create_pbr_material("Kitchen_Commercial_Wall", (0.92, 0.91, 0.88, 1.0), roughness=0.5)
    mat_poly_tank_blue = create_pbr_material("WaterTank_Poly_Blue", (0.05, 0.35, 0.75, 1.0), roughness=0.35)
    mat_van_white = create_pbr_material("Catering_Van_White", (0.95, 0.95, 0.95, 1.0), roughness=0.3)
    mat_van_blue = create_pbr_material("Catering_Van_Blue", (0.05, 0.22, 0.55, 1.0), roughness=0.3)
    mat_pillar_white = create_pbr_material("Plot_Boundary_Pillar_White", (0.92, 0.92, 0.92, 1.0), roughness=0.5)

    mat_wood_stump = create_pbr_material("Cricket_Stump_Wood", (0.85, 0.72, 0.50, 1.0), roughness=0.4)"""
    assert old_mat_anchor in content, "material anchor not found"
    content = content.replace(old_mat_anchor, new_mats, 1)

    # 6. Insert PART 9 (Calling the new architectural builders) before Lighting
    old_lighting_anchor = """    # =========================================================================
    # PART 9: STUDIO LIGHTING & OPTIMIZED MULTI-ANGLE CAMERAS
    # ========================================================================="""
    new_part9_and_lighting = """    # =========================================================================
    # PART 9: GOOGLE MAPS SATELLITE GROUND TRUTH ARCHITECTURAL LANDMARKS
    # (Central Angled Tower, GOLPHAGRIHO, Prime Tower, Kitchen, Pravin Plot, South Ave)
    # =========================================================================
    print("9. Generating Real Satellite Ground-Truth Architectural Landmarks...")
    
    sat_mats = {
        'concrete_slab': mat_concrete_slab,
        'concrete_frame': mat_concrete_frame,
        'glass': mat_arch_glass,
        'frame': mat_steel_tower,
        'facade': mat_skill_white,
        'accent': mat_skill_navy,
        'metal': mat_scaffold_pipe,
        'putting_turf': mat_putting_turf,
        'wood_deck': mat_wood_deck,
        'clubhouse_wall': mat_clubhouse_wall,
        'flag_pole': mat_flag_pole,
        'flag_red': mat_flag_red,
        'hedge': mat_plot_hedge,
        'stone': mat_portal_stone,
        'sign_green': mat_highway_green,
        'sign_navy': mat_institute_sign,
        'rebar': mat_rebar_steel,
        'brick': mat_red_brick,
        'scaffold_bamboo': mat_scaffold_bamboo,
        'hoarding': mat_fence_green,
        'paving': mat_paving,
        'kitchen_wall': mat_kitchen_wall,
        'corrugated_roof': mat_workshop_roof,
        'shutter': mat_shutter_steel,
        'poly_tank_blue': mat_poly_tank_blue,
        'hazard_yellow': mat_hazard_stripe,
        'van_white': mat_van_white,
        'van_blue': mat_van_blue,
        'grass': mat_grass,
        'pillar_white': mat_pillar_white,
        'asphalt': mat_asphalt,
        'curb': mat_curb,
        'white_line': mat_white_line,
    }

    # 9.1 Central Angled High-Rise Tower (Iconic angled wedge tower in middle tier)
    print("  - Central Angled High-Rise Tower (X=-10m, Y=-58m, Rot=-28 deg)...")
    build_central_angled_tower("Central_Angled_Tower", (-10.0, -58.0, 0), rotation_deg=-28.0, collection=c_satellite_landmarks, mats=sat_mats)

    # 9.2 GOLPHAGRIHO Pavilion & Putting Green (Demarcated plot west of Central Tower)
    print("  - GOLPHAGRIHO Pavilion (X=-65m, Y=-58m)...")
    build_golphagriho("Golphagriho_Pavilion", (-65.0, -58.0, 0), collection=c_satellite_landmarks, mats=sat_mats)

    # 9.3 Prime Tower Residential Construction (Under construction west of Golphagriho)
    print("  - Prime Tower (X=-120m, Y=-58m)...")
    build_prime_tower("Prime_Tower", (-120.0, -58.0, 0), collection=c_satellite_landmarks, mats=sat_mats)

    # 9.4 South Avenue Road Grid & West Connector Sector Road
    print("  - South Avenue Grid (Y=-120m) & West Connector (X=-95m)...")
    build_south_avenue_grid("South_Avenue", collection=c_satellite_landmarks, mats=sat_mats)

    # 9.5 As-Sunnah Central Kitchen & Catering Compound (South tier west of Chinese Sports Club)
    print("  - As-Sunnah Kitchen (X=-55m, Y=-155m)...")
    build_as_sunnah_kitchen("As_Sunnah_Kitchen", (-55.0, -155.0, 0), collection=c_satellite_landmarks, mats=sat_mats)

    # 9.6 Rehana Pravin Plot (South-west demarcated plot)
    print("  - Rehana Pravin Plot (X=-115m, Y=-155m)...")
    build_rehana_pravin_plot("Rehana_Pravin_Plot", (-115.0, -155.0, 0), collection=c_satellite_landmarks, mats=sat_mats)

    # 9.7 Additional Demarcated Housing Plots matching Satellite Grid
    build_housing_plot_boundary("Plot_BlockC_Mid_1", origin=(-40.0, -58.0), size=(22.0, 28.0), collection=c_satellite_landmarks, pillar_mat=mat_pillar_white, hedge_mat=mat_plot_hedge)
    build_housing_plot_boundary("Plot_BlockC_Mid_2", origin=(18.0, -58.0), size=(24.0, 28.0), collection=c_satellite_landmarks, pillar_mat=mat_pillar_white, hedge_mat=mat_plot_hedge)
    build_housing_plot_boundary("Plot_BlockC_East_1", origin=(65.0, -120.0), size=(32.0, 28.0), collection=c_satellite_landmarks, pillar_mat=mat_pillar_white, hedge_mat=mat_plot_hedge)

    # =========================================================================
    # PART 10: STUDIO LIGHTING & OPTIMIZED MULTI-ANGLE CAMERAS
    # ========================================================================="""
    assert old_lighting_anchor in content, "lighting anchor not found"
    content = content.replace(old_lighting_anchor, new_part9_and_lighting, 1)

    # 7. Add Camera 9 and Camera 10 in cameras setup
    old_cam_anchor = """    # Camera 8: Satellite Top-Down Ground Truth Alignment Verification (Orthographic / Nadir)
    cam_data8 = bpy.data.cameras.new("Cam_Satellite_Nadir_Data")
    cam_data8.lens = 24.0
    cam_data8.clip_start = 0.5
    cam_data8.clip_end = 1200.0
    cam8 = bpy.data.objects.new("Cam_Satellite_Nadir", cam_data8)
    c_lighting.objects.link(cam8)
    cam8.location = Vector((-20.0, -65.0, 260.0))
    cam8.rotation_euler = Euler((0.0, 0.0, 0.0), 'XYZ')"""

    new_cam_setup = """    # Camera 8: Satellite Top-Down Ground Truth Alignment Verification (Orthographic / Nadir)
    cam_data8 = bpy.data.cameras.new("Cam_Satellite_Nadir_Data")
    cam_data8.lens = 24.0
    cam_data8.clip_start = 0.5
    cam_data8.clip_end = 1200.0
    cam8 = bpy.data.objects.new("Cam_Satellite_Nadir", cam_data8)
    c_lighting.objects.link(cam8)
    cam8.location = Vector((-20.0, -65.0, 260.0))
    cam8.rotation_euler = Euler((0.0, 0.0, 0.0), 'XYZ')

    # Camera 9: Central Angled Tower & Middle Tier Landmarks (Golphagriho & Prime Tower)
    cam_data9 = bpy.data.cameras.new("Cam_Central_Tower_Data")
    cam_data9.lens = 28.0
    cam_data9.clip_start = 0.5
    cam_data9.clip_end = 900.0
    cam9 = bpy.data.objects.new("Cam_Central_Tower", cam_data9)
    c_lighting.objects.link(cam9)
    cam9.location = Vector((-45.0, -115.0, 48.0))
    cam9.rotation_euler = Euler((math.radians(65.0), 0.0, math.radians(-15.0)), 'XYZ')

    # Camera 10: South Avenue, As-Sunnah Kitchen & Chinese Sports Club Showcase
    cam_data10 = bpy.data.cameras.new("Cam_South_Avenue_Kitchen_Data")
    cam_data10.lens = 28.0
    cam_data10.clip_start = 0.5
    cam_data10.clip_end = 900.0
    cam10 = bpy.data.objects.new("Cam_South_Avenue_Kitchen", cam_data10)
    c_lighting.objects.link(cam10)
    cam10.location = Vector((-75.0, -210.0, 45.0))
    cam10.rotation_euler = Euler((math.radians(65.0), 0.0, math.radians(10.0)), 'XYZ')"""
    assert old_cam_anchor in content, "camera anchor not found"
    content = content.replace(old_cam_anchor, new_cam_setup, 1)

    # 8. Add rendering lines for cam9 and cam10
    old_render_end = """    # Render 8: Satellite Top-Down Ground Truth Alignment
    print("\\nRendering 8/8: Satellite Top-Down Ground Truth Alignment...")
    scene.camera = cam8
    scene.render.filepath = os.path.abspath("renders/satellite_ground_truth_topdown_alignment.png")
    bpy.ops.render.render(write_still=True)
    print("Rendered: renders/satellite_ground_truth_topdown_alignment.png")

    print("\\n>>> MASTER PRODUCTION 3D SCENE & RENDERS GENERATED SUCCESSFULLY! <<<")"""

    new_render_end = """    # Render 8: Satellite Top-Down Ground Truth Alignment
    print("\\nRendering 8/10: Satellite Top-Down Ground Truth Alignment...")
    scene.camera = cam8
    scene.render.filepath = os.path.abspath("renders/satellite_ground_truth_topdown_alignment.png")
    bpy.ops.render.render(write_still=True)
    print("Rendered: renders/satellite_ground_truth_topdown_alignment.png")

    # Render 9: Central Angled Tower, Golphagriho & Prime Tower Middle Tier
    print("\\nRendering 9/10: Central Angled Tower & Middle Tier...")
    scene.camera = cam9
    scene.render.filepath = os.path.abspath("renders/central_tower_and_middle_tier.png")
    bpy.ops.render.render(write_still=True)
    print("Rendered: renders/central_tower_and_middle_tier.png")

    # Render 10: South Avenue, As-Sunnah Kitchen & Chinese Sports Club
    print("\\nRendering 10/10: South Avenue & As-Sunnah Kitchen...")
    scene.camera = cam10
    scene.render.filepath = os.path.abspath("renders/south_avenue_and_kitchen.png")
    bpy.ops.render.render(write_still=True)
    print("Rendered: renders/south_avenue_and_kitchen.png")

    print("\\n>>> MASTER PRODUCTION 3D SCENE & RENDERS GENERATED SUCCESSFULLY! <<<")"""
    assert old_render_end in content, "render end not found"
    content = content.replace(old_render_end, new_render_end, 1)

    with open('scripts/generate_reunion_venue_master_production.py', 'w') as f:
        f.write(content)

    print("Successfully integrated satellite ground truth landmarks into generate_reunion_venue_master_production.py!")

if __name__ == '__main__':
    integrate()
