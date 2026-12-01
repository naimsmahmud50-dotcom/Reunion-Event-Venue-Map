"""
Comprehensive procedural generation of the 5 new satellite landmarks + South Avenue grid:
1. Central Angled Tower (সেন্ট্রাল অ্যাঙ্গেলড টাওয়ার)
2. GOLPHAGRIHO Pavilion (গল্ফগৃহ)
3. Prime Tower (প্রাইম টাওয়ার)
4. As Sunnah Kitchen (আস সুন্নাহ কিচেন)
5. Rehana Pravin Plot (রেহানা পারভীন প্লট)
6. South Avenue Road Grid & Connecting Sector Roads
"""
import bpy
import bmesh
from mathutils import Vector, Euler, Matrix
import math
import os

def clear_scene():
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    for col in list(bpy.data.collections):
        bpy.data.collections.remove(col)
    for block in list(bpy.data.meshes):
        bpy.data.meshes.remove(block)
    for block in list(bpy.data.materials):
        bpy.data.materials.remove(block)

def create_pbr_material(name, base_color, metallic=0.0, roughness=0.4, transmission=0.0, emission_color=(0,0,0,1), emission_strength=0.0):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    bsdf = nodes.get("Principled BSDF")
    if bsdf:
        for n in ["Base Color", "BaseColor"]:
            if n in bsdf.inputs: bsdf.inputs[n].default_value = base_color; break
        for n in ["Metallic"]:
            if n in bsdf.inputs: bsdf.inputs[n].default_value = metallic; break
        for n in ["Roughness"]:
            if n in bsdf.inputs: bsdf.inputs[n].default_value = roughness; break
        for n in ["Transmission Weight", "Transmission"]:
            if n in bsdf.inputs: bsdf.inputs[n].default_value = transmission; break
        for n in ["Emission Color", "Emission"]:
            if n in bsdf.inputs: bsdf.inputs[n].default_value = emission_color; break
        for n in ["Emission Strength"]:
            if n in bsdf.inputs: bsdf.inputs[n].default_value = emission_strength; break
    return mat

def add_cube(name, size, location, rotation_z=0.0, material=None, collection=None):
    mesh = bpy.data.meshes.new(f"{name}_Mesh")
    obj = bpy.data.objects.new(name, mesh)
    if collection:
        collection.objects.link(obj)
    else:
        bpy.context.scene.collection.objects.link(obj)
        
    bm = bmesh.new()
    sx, sy, sz = size[0]/2.0, size[1]/2.0, size[2]/2.0
    v1 = bm.verts.new((-sx, -sy, 0))
    v2 = bm.verts.new((sx, -sy, 0))
    v3 = bm.verts.new((sx, sy, 0))
    v4 = bm.verts.new((-sx, sy, 0))
    v5 = bm.verts.new((-sx, -sy, size[2]))
    v6 = bm.verts.new((sx, -sy, size[2]))
    v7 = bm.verts.new((sx, sy, size[2]))
    v8 = bm.verts.new((-sx, sy, size[2]))
    bm.faces.new([v4, v3, v2, v1])
    bm.faces.new([v5, v6, v7, v8])
    bm.faces.new([v1, v2, v6, v5])
    bm.faces.new([v2, v3, v7, v6])
    bm.faces.new([v3, v4, v8, v7])
    bm.faces.new([v4, v1, v5, v8])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.normal_update()
    bm.to_mesh(mesh)
    bm.free()
    
    obj.location = Vector(location)
    if rotation_z != 0.0:
        obj.rotation_euler = Euler((0, 0, rotation_z), 'XYZ')
    if material:
        obj.data.materials.append(material)
    return obj

def add_cylinder(name, radius, depth, location, rotation_euler=(0,0,0), vertices=16, material=None, collection=None):
    mesh = bpy.data.meshes.new(f"{name}_Mesh")
    obj = bpy.data.objects.new(name, mesh)
    if collection:
        collection.objects.link(obj)
    else:
        bpy.context.scene.collection.objects.link(obj)
        
    bm = bmesh.new()
    bmesh.ops.create_cone(
        bm,
        cap_ends=True,
        segments=vertices,
        radius1=radius,
        radius2=radius,
        depth=depth
    )
    bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, depth/2.0))
    bm.to_mesh(mesh)
    bm.free()
    
    obj.location = Vector(location)
    if any(r != 0 for r in rotation_euler):
        obj.rotation_euler = Euler(rotation_euler, 'XYZ')
    if material:
        obj.data.materials.append(material)
    return obj

# -------------------------------------------------------------
# 1. CENTRAL ANGLED HIGH-RISE TOWER
# -------------------------------------------------------------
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
    add_cube(f"{name}_Plinth", (p_w, p_d, p_h), (base_x, base_y, base_z), rotation_z=rot_rad, material=mats['concrete_slab'], collection=collection)

    # 2. Ground Floor Commercial Podium / Lobby (Double Height 4.2m)
    add_cube(f"{name}_GroundPodium", (32.0, 20.0, 4.2), (base_x, base_y, base_z + p_h), rotation_z=rot_rad, material=mats['glass'], collection=collection)
    add_cube(f"{name}_PodiumCanopy", (34.0, 22.0, 0.35), (base_x, base_y, base_z + p_h + 4.2), rotation_z=rot_rad, material=mats['frame'], collection=collection)

    # 3. Floors 1 to 4: Main Angled High-Rise Body (Cantilevered concrete slabs and glass)
    cur_z = base_z + p_h + 4.55
    floor_h = 3.4
    for fl in range(1, 5):
        # Concrete Slab
        add_cube(f"{name}_FloorSlab_{fl}", (32.4, 20.4, 0.35), (base_x, base_y, cur_z), rotation_z=rot_rad, material=mats['concrete_slab'], collection=collection)
        # Glazed / Concrete Facade
        add_cube(f"{name}_FloorBody_{fl}", (30.0, 18.0, floor_h - 0.35), (base_x, base_y, cur_z + 0.35), rotation_z=rot_rad, material=mats['facade'], collection=collection)
        # Glass window bands
        add_cube(f"{name}_FloorGlass_{fl}", (30.4, 18.4, 1.8), (base_x, base_y, cur_z + 1.1), rotation_z=rot_rad, material=mats['glass'], collection=collection)
        # Vertical architectural louvers on facade ends
        for l_offset in [-14.5, 14.5]:
            lx, ly = rot_pt(l_offset, 0)
            add_cube(f"{name}_Louver_{fl}_{l_offset}", (0.8, 18.8, floor_h), (lx, ly, cur_z), rotation_z=rot_rad, material=mats['accent'], collection=collection)
        cur_z += floor_h

    # 4. Floor 5: First Stepped Setback with Rooftop Terrace
    add_cube(f"{name}_FloorSlab_5", (26.0, 16.0, 0.35), (base_x, base_y, cur_z), rotation_z=rot_rad, material=mats['concrete_slab'], collection=collection)
    add_cube(f"{name}_FloorBody_5", (24.0, 14.0, floor_h - 0.35), (base_x, base_y, cur_z + 0.35), rotation_z=rot_rad, material=mats['facade'], collection=collection)
    add_cube(f"{name}_FloorGlass_5", (24.4, 14.4, 1.8), (base_x, base_y, cur_z + 1.1), rotation_z=rot_rad, material=mats['glass'], collection=collection)
    # Glass railing on terrace
    add_cube(f"{name}_TerraceRailing_5", (26.2, 16.2, 1.1), (base_x, base_y, cur_z + 0.35), rotation_z=rot_rad, material=mats['glass'], collection=collection)
    cur_z += floor_h

    # 5. Floor 6: Penthouse Setback
    add_cube(f"{name}_FloorSlab_6", (20.0, 12.0, 0.35), (base_x, base_y, cur_z), rotation_z=rot_rad, material=mats['concrete_slab'], collection=collection)
    add_cube(f"{name}_FloorBody_6", (18.0, 10.0, 3.2), (base_x, base_y, cur_z + 0.35), rotation_z=rot_rad, material=mats['facade'], collection=collection)
    add_cube(f"{name}_FloorGlass_6", (18.4, 10.4, 1.8), (base_x, base_y, cur_z + 1.0), rotation_z=rot_rad, material=mats['glass'], collection=collection)
    cur_z += 3.55

    # 6. Rooftop Mechanical Penthouse & Lift Machine Room
    add_cube(f"{name}_RoofMech", (8.0, 6.0, 3.2), (base_x, base_y, cur_z), rotation_z=rot_rad, material=mats['frame'], collection=collection)
    # 2 Rooftop Cylindrical Water Tanks
    t1_x, t1_y = rot_pt(-2.0, 1.8)
    t2_x, t2_y = rot_pt(2.0, 1.8)
    add_cylinder(f"{name}_WaterTank_1", 1.2, 2.2, (t1_x, t1_y, cur_z + 3.2), material=mats['metal'], collection=collection)
    add_cylinder(f"{name}_WaterTank_2", 1.2, 2.2, (t2_x, t2_y, cur_z + 3.2), material=mats['metal'], collection=collection)
    
    # Rooftop Telecom Mast / Antenna Spire (7m tall)
    mast_x, mast_y = rot_pt(0, -1.5)
    add_cylinder(f"{name}_TelecomMast", 0.12, 7.0, (mast_x, mast_y, cur_z + 3.2), vertices=8, material=mats['metal'], collection=collection)

    # 7. Front Landscaped Forecourt & Driveway connecting north to Central Avenue
    fc_x, fc_y = rot_pt(0, 16.0)
    add_cube(f"{name}_ForecourtPaving", (28.0, 12.0, 0.12), (fc_x, fc_y, base_z + 0.05), rotation_z=rot_rad, material=mats['paving'], collection=collection)


# -------------------------------------------------------------
# 2. GOLPHAGRIHO PAVILION (গল্ফগৃহ)
# -------------------------------------------------------------
def build_golphagriho(name, location, collection=None, mats=None):
    """
    Demarcated Golf Pavilion & Clubhouse compound.
    Location: X = -65.0m, Y = -58.0m (Middle tier, west of Central Tower)
    """
    gx, gy, gz = location
    
    # 1. Putting Green Turf Base (38m x 30m)
    add_cube(f"{name}_TurfBase", (38.0, 30.0, 0.12), (gx, gy, gz + 0.04), material=mats['putting_turf'], collection=collection)
    
    # 2. Modern Clubhouse Pavilion (Raised timber deck + sleek building)
    deck_x, deck_y = gx - 6.0, gy - 2.0
    add_cube(f"{name}_TimberDeck", (18.0, 12.0, 0.4), (deck_x, deck_y, gz + 0.1), material=mats['wood_deck'], collection=collection)
    add_cube(f"{name}_ClubhouseBuilding", (14.0, 9.0, 3.6), (deck_x, deck_y, gz + 0.5), material=mats['clubhouse_wall'], collection=collection)
    add_cube(f"{name}_GlassFront", (14.2, 2.0, 2.8), (deck_x, deck_y + 3.5, gz + 0.5), material=mats['glass'], collection=collection)
    
    # Cantilevered timber pergola roof
    add_cube(f"{name}_PergolaRoof", (17.0, 11.0, 0.3), (deck_x, deck_y, gz + 4.1), material=mats['wood_deck'], collection=collection)
    for p_x in [-7.5, 7.5]:
        for p_y in [-4.5, 4.5]:
            add_cylinder(f"{name}_PergolaPost_{p_x}_{p_y}", 0.12, 3.6, (deck_x + p_x, deck_y + p_y, gz + 0.5), vertices=8, material=mats['metal'], collection=collection)

    # 3. Putting Greens: 3 practice target flagsticks
    for idx, (hx, hy) in enumerate([(gx + 7.0, gy + 5.0), (gx + 12.0, gy - 4.0), (gx + 3.0, gy - 8.0)]):
        add_cylinder(f"{name}_HoleCup_{idx}", 0.3, 0.02, (hx, hy, gz + 0.16), vertices=16, material=mats['metal'], collection=collection)
        add_cylinder(f"{name}_FlagStick_{idx}", 0.025, 2.2, (hx, hy, gz + 0.16), vertices=6, material=mats['flag_pole'], collection=collection)
        add_cube(f"{name}_FlagPennant_{idx}", (0.35, 0.02, 0.22), (hx + 0.18, hy, gz + 2.1), material=mats['flag_red'], collection=collection)

    # 4. Perimeter Boundary Hedge & Gate Entrance
    add_cube(f"{name}_BorderHedge_N", (38.0, 0.8, 1.1), (gx, gy + 14.6, gz + 0.1), material=mats['hedge'], collection=collection)
    add_cube(f"{name}_BorderHedge_S", (38.0, 0.8, 1.1), (gx, gy - 14.6, gz + 0.1), material=mats['hedge'], collection=collection)
    add_cube(f"{name}_BorderHedge_W", (0.8, 29.2, 1.1), (gx - 18.6, gy, gz + 0.1), material=mats['hedge'], collection=collection)
    add_cube(f"{name}_BorderHedge_E", (0.8, 29.2, 1.1), (gx + 18.6, gy, gz + 0.1), material=mats['hedge'], collection=collection)

    # Entrance Gateway with Signboard
    add_cube(f"{name}_GatePillar_L", (0.8, 0.8, 3.2), (gx - 3.5, gy + 14.6, gz), material=mats['stone'], collection=collection)
    add_cube(f"{name}_GatePillar_R", (0.8, 0.8, 3.2), (gx + 3.5, gy + 14.6, gz), material=mats['stone'], collection=collection)
    add_cube(f"{name}_GateArch", (7.8, 0.9, 0.7), (gx, gy + 14.6, gz + 3.2), material=mats['stone'], collection=collection)
    add_cube(f"{name}_Signboard", (6.5, 0.3, 0.9), (gx, gy + 14.6, gz + 3.9), material=mats['sign_green'], collection=collection)


# -------------------------------------------------------------
# 3. PRIME TOWER (প্রাইম টাওয়ার)
# -------------------------------------------------------------
def build_prime_tower(name, location, collection=None, mats=None):
    """
    Multi-story residential tower under active construction.
    Location: X = -120.0m, Y = -58.0m (Middle tier, west of Golphagriho)
    """
    px, py, pz = location
    
    # 1. Base Concrete Foundation Plinth
    add_cube(f"{name}_Plinth", (34.0, 26.0, 0.8), (px, py, pz), material=mats['concrete_slab'], collection=collection)

    # 2. 6-Story RCC Column Frame Grid (4 bays X, 3 bays Y)
    cols_x = [-13.5, -4.5, 4.5, 13.5]
    cols_y = [-9.0, 0.0, 9.0]
    total_h = 20.4
    floor_h = 3.4
    
    for cx in cols_x:
        for cy in cols_y:
            # Concrete Column
            add_cube(f"{name}_Col_{cx}_{cy}", (0.6, 0.6, total_h), (px + cx, py + cy, pz + 0.8), material=mats['concrete_frame'], collection=collection)
            # Rebar starter rods extending out of roof
            add_cylinder(f"{name}_Rebar_{cx}_{cy}", 0.02, 1.8, (px + cx, py + cy, pz + 0.8 + total_h), vertices=4, material=mats['rebar'], collection=collection)

    # 3. Concrete Floor Slabs on each level
    for fl in range(1, 7):
        fl_z = pz + 0.8 + (fl - 1) * floor_h
        add_cube(f"{name}_Slab_{fl}", (32.0, 24.0, 0.35), (px, py, fl_z), material=mats['concrete_slab'], collection=collection)

    # 4. Red Brick Infill Walls (Floors 1-3 partially completed, Floors 4-5 progressing)
    for fl in [1, 2]:
        fl_z = pz + 1.15 + (fl - 1) * floor_h
        # North and South Facade Walls with window voids
        for bx in [-9.0, 9.0]:
            add_cube(f"{name}_Brick_N_{fl}_{bx}", (7.5, 0.28, floor_h - 0.35), (px + bx, py + 9.0, fl_z), material=mats['brick'], collection=collection)
            add_cube(f"{name}_Brick_S_{fl}_{bx}", (7.5, 0.28, floor_h - 0.35), (px + bx, py - 9.0, fl_z), material=mats['brick'], collection=collection)
        # East and West Side Walls
        add_cube(f"{name}_Brick_E_{fl}", (0.28, 17.5, floor_h - 0.35), (px + 13.5, py, fl_z), material=mats['brick'], collection=collection)
        add_cube(f"{name}_Brick_W_{fl}", (0.28, 17.5, floor_h - 0.35), (px - 13.5, py, fl_z), material=mats['brick'], collection=collection)

    # Partial brickwork on floor 3
    fl3_z = pz + 1.15 + 2 * floor_h
    add_cube(f"{name}_Brick_L3_N", (8.0, 0.28, 1.4), (px - 9.0, py + 9.0, fl3_z), material=mats['brick'], collection=collection)
    add_cube(f"{name}_Brick_L3_E", (0.28, 12.0, 1.4), (px + 13.5, py, fl3_z), material=mats['brick'], collection=collection)

    # 5. Bamboo & Steel Scaffolding along West Facade
    for s_i in range(5):
        sy = py - 8.0 + s_i * 4.0
        add_cylinder(f"{name}_ScaffoldPost_{s_i}", 0.05, 18.0, (px - 14.8, sy, pz + 0.8), vertices=6, material=mats['scaffold_bamboo'], collection=collection)
    for sz in [4.2, 7.6, 11.0, 14.4]:
        add_cube(f"{name}_ScaffoldPlank_{sz}", (0.8, 18.0, 0.08), (px - 14.8, py, pz + sz), material=mats['scaffold_bamboo'], collection=collection)

    # 6. Green Construction Hoarding & Project Signboard
    add_cube(f"{name}_Hoarding_N", (36.0, 0.15, 2.4), (px, py + 14.0, pz), material=mats['hoarding'], collection=collection)
    add_cube(f"{name}_Hoarding_S", (36.0, 0.15, 2.4), (px, py - 14.0, pz), material=mats['hoarding'], collection=collection)
    add_cube(f"{name}_Signboard", (6.5, 0.2, 2.2), (px, py + 14.2, pz + 2.4), material=mats['sign_navy'], collection=collection)


# -------------------------------------------------------------
# 4. AS SUNNAH KITCHEN (আস সুন্নাহ কিচেন)
# -------------------------------------------------------------
def build_as_sunnah_kitchen(name, location, collection=None, mats=None):
    """
    As-Sunnah Foundation Central Kitchen & Catering compound.
    Location: X = -55.0m, Y = -155.0m (along South Avenue, directly west of Chinese Sports Club)
    """
    kx, ky, kz = location
    
    # 1. Paved Delivery Apron & Service Ground (48m x 36m)
    add_cube(f"{name}_Apron", (48.0, 36.0, 0.15), (kx, ky, kz + 0.05), material=mats['paving'], collection=collection)

    # 2. Main Production Kitchen Building (26m x 18m x 4.8m)
    bldg_x, bldg_y = kx - 5.0, ky - 3.0
    add_cube(f"{name}_MainBldg", (26.0, 18.0, 4.8), (bldg_x, bldg_y, kz + 0.15), material=mats['kitchen_wall'], collection=collection)
    
    # Gabled Corrugated Steel Roof (Cyan/Grey)
    add_cube(f"{name}_Roof", (28.0, 20.0, 1.4), (bldg_x, bldg_y, kz + 4.95), material=mats['corrugated_roof'], collection=collection)

    # 3 Exhaust Hood Chimneys / Duct Flues on roof
    for c_i, c_offset in enumerate([-8.0, 0.0, 8.0]):
        add_cylinder(f"{name}_ExhaustChimney_{c_i}", 0.45, 2.8, (bldg_x + c_offset, bldg_y, kz + 5.6), vertices=12, material=mats['metal'], collection=collection)
        add_cylinder(f"{name}_ChimneyCap_{c_i}", 0.7, 0.25, (bldg_x + c_offset, bldg_y, kz + 8.4), vertices=12, material=mats['metal'], collection=collection)

    # 3 Commercial Roll-Up Shutter Delivery Bays on North Facade
    for bay_i, bay_x in enumerate([-6.0, 0.0, 6.0]):
        add_cube(f"{name}_ShutterBay_{bay_i}", (4.2, 0.25, 3.2), (bldg_x + bay_x, bldg_y + 9.1, kz + 0.2), material=mats['shutter'], collection=collection)

    # 3. Walk-In Cold Storage Module on East Side
    add_cube(f"{name}_ColdStorage", (8.0, 6.0, 3.4), (bldg_x + 16.0, bldg_y, kz + 0.15), material=mats['metal'], collection=collection)

    # 4. Elevated Water Storage Tank Tower
    wt_x, wt_y = bldg_x + 16.0, bldg_y - 8.0
    for leg_x in [-2.0, 2.0]:
        for leg_y in [-2.0, 2.0]:
            add_cylinder(f"{name}_WaterLeg_{leg_x}_{leg_y}", 0.08, 5.0, (wt_x + leg_x, wt_y + leg_y, kz + 0.15), vertices=6, material=mats['metal'], collection=collection)
    add_cube(f"{name}_WaterPlatform", (5.2, 5.2, 0.25), (wt_x, wt_y, kz + 5.15), material=mats['metal'], collection=collection)
    # 4 Blue Poly Tanks
    for tx in [-1.2, 1.2]:
        for ty in [-1.2, 1.2]:
            add_cylinder(f"{name}_PolyTank_{tx}_{ty}", 0.8, 1.8, (wt_x + tx, wt_y + ty, kz + 5.4), vertices=16, material=mats['poly_tank_blue'], collection=collection)

    # 5. Secured LPG Gas Manifold Station with Yellow Safety Cage
    lpg_x, lpg_y = bldg_x - 14.5, bldg_y - 4.0
    add_cube(f"{name}_LPGCage", (3.2, 5.0, 2.4), (lpg_x, lpg_y, kz + 0.15), material=mats['hazard_yellow'], collection=collection)
    for g_i in range(4):
        add_cylinder(f"{name}_GasCylinder_{g_i}", 0.22, 1.1, (lpg_x, lpg_y - 1.5 + g_i * 1.0, kz + 0.2), vertices=12, material=mats['flag_red'], collection=collection)

    # 6. Dedicated Catering Delivery Vans in Service Courtyard
    for v_i, vx in enumerate([kx - 8.0, kx + 4.0]):
        add_cube(f"{name}_DeliveryVan_{v_i}_Body", (4.6, 2.1, 1.8), (vx, ky + 11.0, kz + 0.2), material=mats['van_white'], collection=collection)
        add_cube(f"{name}_DeliveryVan_{v_i}_Cab", (1.6, 2.0, 1.3), (vx, ky + 13.5, kz + 0.2), material=mats['van_blue'], collection=collection)

    # 7. Perimeter Security Wall & Front Service Gate
    add_cube(f"{name}_Wall_S", (48.0, 0.4, 2.0), (kx, ky - 18.0, kz), material=mats['kitchen_wall'], collection=collection)
    add_cube(f"{name}_Wall_W", (0.4, 36.0, 2.0), (kx - 24.0, ky, kz), material=mats['kitchen_wall'], collection=collection)
    add_cube(f"{name}_Wall_E", (0.4, 36.0, 2.0), (kx + 24.0, ky, kz), material=mats['kitchen_wall'], collection=collection)
    # North Wall with Gate Opening
    add_cube(f"{name}_Wall_NW", (16.0, 0.4, 2.0), (kx - 16.0, ky + 18.0, kz), material=mats['kitchen_wall'], collection=collection)
    add_cube(f"{name}_Wall_NE", (16.0, 0.4, 2.0), (kx + 16.0, ky + 18.0, kz), material=mats['kitchen_wall'], collection=collection)
    # Gate Pillars and Signboard
    add_cube(f"{name}_GatePillar_L", (0.9, 0.9, 3.5), (kx - 8.0, ky + 18.0, kz), material=mats['stone'], collection=collection)
    add_cube(f"{name}_GatePillar_R", (0.9, 0.9, 3.5), (kx + 8.0, ky + 18.0, kz), material=mats['stone'], collection=collection)
    add_cube(f"{name}_GateHeader", (17.0, 1.0, 0.8), (kx, ky + 18.0, kz + 3.5), material=mats['stone'], collection=collection)
    add_cube(f"{name}_Signboard", (15.0, 0.3, 1.1), (kx, ky + 18.2, kz + 4.3), material=mats['sign_green'], collection=collection)


# -------------------------------------------------------------
# 5. REHANA PRAVIN PLOT (রেহানা পারভীন প্লট)
# -------------------------------------------------------------
def build_rehana_pravin_plot(name, location, collection=None, mats=None):
    """
    Demarcated residential plot at southwest corner.
    Location: X = -115.0m, Y = -155.0m (along South Avenue, west of As Sunnah Kitchen)
    """
    rx, ry, rz = location
    pw, pd = 38.0, 30.0
    
    # 1. Base Lawn
    add_cube(f"{name}_Lawn", (pw, pd, 0.12), (rx, ry, rz + 0.04), material=mats['grass'], collection=collection)

    # 2. 4 White Concrete Corner Boundary Pillars (with beveled tops)
    hw, hd = pw / 2.0, pd / 2.0
    for c_name, cx, cy in [("NW", -hw, hd), ("NE", hw, hd), ("SW", -hw, -hd), ("SE", hw, -hd)]:
        add_cube(f"{name}_Pillar_{c_name}", (0.6, 0.6, 1.4), (rx + cx, ry + cy, rz), material=mats['pillar_white'], collection=collection)
        add_cylinder(f"{name}_PillarCap_{c_name}", 0.35, 0.3, (rx + cx, ry + cy, rz + 1.4), vertices=4, material=mats['pillar_white'], collection=collection)

    # 3. Perimeter Trimmed Boxwood Hedge
    add_cube(f"{name}_Hedge_N", (pw - 1.2, 0.7, 0.9), (rx, ry + hd, rz), material=mats['hedge'], collection=collection)
    add_cube(f"{name}_Hedge_S", (pw - 1.2, 0.7, 0.9), (rx, ry - hd, rz), material=mats['hedge'], collection=collection)
    add_cube(f"{name}_Hedge_W", (0.7, pd - 1.2, 0.9), (rx - hw, ry, rz), material=mats['hedge'], collection=collection)
    add_cube(f"{name}_Hedge_E", (0.7, pd - 1.2, 0.9), (rx + hw, ry, rz), material=mats['hedge'], collection=collection)

    # 4. Plot Signboard facing North toward South Avenue
    add_cube(f"{name}_SignPost_L", (0.15, 0.15, 2.2), (rx - 2.5, ry + hd - 1.5, rz), material=mats['metal'], collection=collection)
    add_cube(f"{name}_SignPost_R", (0.15, 0.15, 2.2), (rx + 2.5, ry + hd - 1.5, rz), material=mats['metal'], collection=collection)
    add_cube(f"{name}_Signboard", (5.8, 0.2, 1.2), (rx, ry + hd - 1.5, rz + 1.6), material=mats['sign_navy'], collection=collection)


# -------------------------------------------------------------
# 6. SOUTH AVENUE ROAD GRID & CONNECTING SECTOR ROADS
# -------------------------------------------------------------
def build_south_avenue_grid(name, collection=None, mats=None):
    """
    South Avenue East-West road corridor running in front of Chinese Sports Club,
    As Sunnah Kitchen, and Rehana Pravin Plot at Y = -120.0m.
    Also builds the West Connector sector road running North-South along X = -95.0m.
    """
    # 1. South Avenue (East-West Road at Y = -120.0m)
    sa_y = -120.0
    sa_w = 8.0
    sa_x_start = -170.0
    sa_x_end = 65.0
    sa_len = sa_x_end - sa_x_start  # 235m
    sa_cx = (sa_x_start + sa_x_end) / 2.0  # -52.5m
    
    # Road Asphalt Surface
    add_cube(f"{name}_Asphalt", (sa_len, sa_w, 0.16), (sa_cx, sa_y, 0.05), material=mats['asphalt'], collection=collection)
    
    # Curbs (North & South)
    add_cube(f"{name}_Curb_N", (sa_len, 0.35, 0.28), (sa_cx, sa_y + sa_w / 2.0, 0.15), material=mats['curb'], collection=collection)
    add_cube(f"{name}_Curb_S", (sa_len, 0.35, 0.28), (sa_cx, sa_y - sa_w / 2.0, 0.15), material=mats['curb'], collection=collection)
    
    # Sidewalks (North & South)
    add_cube(f"{name}_Sidewalk_N", (sa_len, 2.0, 0.22), (sa_cx, sa_y + sa_w / 2.0 + 1.15, 0.10), material=mats['paving'], collection=collection)
    add_cube(f"{name}_Sidewalk_S", (sa_len, 2.0, 0.22), (sa_cx, sa_y - sa_w / 2.0 - 1.15, 0.10), material=mats['paving'], collection=collection)

    # Dashed White Center Line
    for di in range(23):
        dash_x = sa_x_start + 6.0 + di * 10.0
        add_cube(f"{name}_Dash_{di}", (4.5, 0.22, 0.02), (dash_x, sa_y, 0.22), material=mats['white_line'], collection=collection)

    # 2. West Connector Sector Road (North-South connecting Central Ave Y=0 to South Ave Y=-120 along X=-95.0m)
    wc_x = -95.0
    wc_w = 7.5
    wc_y_start = -120.0 + sa_w / 2.0  # -116.0m
    wc_y_end = -6.1  # Central Ave curb
    wc_len = abs(wc_y_end - wc_y_start)  # 109.9m
    wc_cy = (wc_y_start + wc_y_end) / 2.0  # -61.05m
    
    add_cube("WestConnector_Asphalt", (wc_w, wc_len, 0.16), (wc_x, wc_cy, 0.05), material=mats['asphalt'], collection=collection)
    add_cube("WestConnector_Curb_W", (0.35, wc_len, 0.28), (wc_x - wc_w / 2.0, wc_cy, 0.15), material=mats['curb'], collection=collection)
    add_cube("WestConnector_Curb_E", (0.35, wc_len, 0.28), (wc_x + wc_w / 2.0, wc_cy, 0.15), material=mats['curb'], collection=collection)
    add_cube("WestConnector_Sidewalk_W", (1.8, wc_len, 0.22), (wc_x - wc_w / 2.0 - 1.05, wc_cy, 0.10), material=mats['paving'], collection=collection)
    add_cube("WestConnector_Sidewalk_E", (1.8, wc_len, 0.22), (wc_x + wc_w / 2.0 + 1.05, wc_cy, 0.10), material=mats['paving'], collection=collection)

    for wdi in range(10):
        dash_y = wc_y_start + 6.0 + wdi * 10.0
        add_cube(f"WestConnector_Dash_{wdi}", (0.22, 4.5, 0.02), (wc_x, dash_y, 0.22), material=mats['white_line'], collection=collection)

def main():
    clear_scene()
    col = bpy.data.collections.new("Test_Architecture")
    bpy.context.scene.collection.children.link(col)
    
    mats = {
        'concrete_slab': create_pbr_material("Concrete_Slab", (0.68, 0.70, 0.72, 1.0), roughness=0.65),
        'concrete_frame': create_pbr_material("Concrete_Frame", (0.58, 0.60, 0.62, 1.0), roughness=0.72),
        'glass': create_pbr_material("Tinted_Glass", (0.1, 0.2, 0.28, 1.0), roughness=0.1, transmission=0.88),
        'frame': create_pbr_material("Steel_Frame", (0.3, 0.32, 0.35, 1.0), metallic=0.8, roughness=0.3),
        'facade': create_pbr_material("White_Facade", (0.92, 0.92, 0.90, 1.0), roughness=0.4),
        'accent': create_pbr_material("Navy_Accent", (0.05, 0.12, 0.28, 1.0), roughness=0.3),
        'metal': create_pbr_material("Galv_Metal", (0.65, 0.68, 0.70, 1.0), metallic=0.85, roughness=0.3),
        'putting_turf': create_pbr_material("Putting_Turf", (0.18, 0.52, 0.15, 1.0), roughness=0.6),
        'wood_deck': create_pbr_material("Wood_Deck", (0.55, 0.38, 0.22, 1.0), roughness=0.6),
        'clubhouse_wall': create_pbr_material("Clubhouse_Wall", (0.88, 0.86, 0.82, 1.0), roughness=0.5),
        'flag_pole': create_pbr_material("Flag_Pole", (0.95, 0.95, 0.95, 1.0), roughness=0.2),
        'flag_red': create_pbr_material("Flag_Red", (0.9, 0.1, 0.1, 1.0), roughness=0.3),
        'hedge': create_pbr_material("Hedge_Green", (0.12, 0.38, 0.12, 1.0), roughness=0.85),
        'stone': create_pbr_material("Stone_White", (0.92, 0.92, 0.90, 1.0), roughness=0.4),
        'sign_green': create_pbr_material("Sign_Green", (0.04, 0.35, 0.15, 1.0), roughness=0.35),
        'sign_navy': create_pbr_material("Sign_Navy", (0.05, 0.18, 0.45, 1.0), roughness=0.3),
        'rebar': create_pbr_material("Rebar_Steel", (0.24, 0.22, 0.20, 1.0), metallic=0.88, roughness=0.45),
        'brick': create_pbr_material("Clay_Brick", (0.70, 0.26, 0.18, 1.0), roughness=0.85),
        'scaffold_bamboo': create_pbr_material("Bamboo", (0.70, 0.54, 0.32, 1.0), roughness=0.75),
        'hoarding': create_pbr_material("Hoarding_Green", (0.08, 0.42, 0.22, 1.0), roughness=0.4),
        'paving': create_pbr_material("Paving", (0.84, 0.82, 0.78, 1.0), roughness=0.55),
        'kitchen_wall': create_pbr_material("Kitchen_Wall", (0.92, 0.91, 0.88, 1.0), roughness=0.5),
        'corrugated_roof': create_pbr_material("Corrugated_Roof", (0.28, 0.32, 0.36, 1.0), roughness=0.6),
        'shutter': create_pbr_material("Shutter", (0.65, 0.68, 0.70, 1.0), metallic=0.85, roughness=0.3),
        'poly_tank_blue': create_pbr_material("Tank_Blue", (0.05, 0.35, 0.75, 1.0), roughness=0.35),
        'hazard_yellow': create_pbr_material("Hazard_Yellow", (0.95, 0.75, 0.05, 1.0), roughness=0.4),
        'van_white': create_pbr_material("Van_White", (0.95, 0.95, 0.95, 1.0), roughness=0.3),
        'van_blue': create_pbr_material("Van_Blue", (0.05, 0.22, 0.55, 1.0), roughness=0.3),
        'grass': create_pbr_material("Grass", (0.34, 0.52, 0.22, 1.0), roughness=0.75),
        'pillar_white': create_pbr_material("Pillar_White", (0.92, 0.92, 0.92, 1.0), roughness=0.5),
        'asphalt': create_pbr_material("Asphalt", (0.16, 0.17, 0.19, 1.0), roughness=0.65),
        'curb': create_pbr_material("Curb", (0.72, 0.72, 0.74, 1.0), roughness=0.6),
        'white_line': create_pbr_material("White_Line", (0.95, 0.95, 0.95, 1.0), roughness=0.3),
    }

    print("Building Central Angled Tower...")
    build_central_angled_tower("Central_Angled_Tower", (-10.0, -58.0, 0), rotation_deg=-28.0, collection=col, mats=mats)

    print("Building GOLPHAGRIHO Pavilion...")
    build_golphagriho("Golphagriho_Pavilion", (-65.0, -58.0, 0), collection=col, mats=mats)

    print("Building Prime Tower...")
    build_prime_tower("Prime_Tower", (-120.0, -58.0, 0), collection=col, mats=mats)

    print("Building As Sunnah Kitchen...")
    build_as_sunnah_kitchen("As_Sunnah_Kitchen", (-55.0, -155.0, 0), collection=col, mats=mats)

    print("Building Rehana Pravin Plot...")
    build_rehana_pravin_plot("Rehana_Pravin_Plot", (-115.0, -155.0, 0), collection=col, mats=mats)

    print("Building South Avenue Grid...")
    build_south_avenue_grid("South_Avenue", collection=col, mats=mats)

    print("Exporting test glb...")
    os.makedirs("scratch", exist_ok=True)
    bpy.ops.export_scene.gltf(
        filepath=os.path.abspath("scratch/test_new_architecture.glb"),
        export_format='GLB',
        use_selection=False,
        export_apply=True
    )
    print("Test glb exported successfully!")

if __name__ == "__main__":
    main()

def render_preview():
    scene = bpy.context.scene
    scene.render.engine = 'CYCLES'
    scene.cycles.samples = 16
    scene.render.resolution_x = 960
    scene.render.resolution_y = 640

    cam_data = bpy.data.cameras.new('TestCam')
    cam_obj = bpy.data.objects.new('TestCam', cam_data)
    scene.collection.objects.link(cam_obj)
    cam_obj.location = Vector((-85.0, -235.0, 65.0))
    cam_obj.rotation_euler = Euler((math.radians(65), 0, math.radians(0)), 'XYZ')
    scene.camera = cam_obj

    light_data = bpy.data.lights.new(name='SunLight', type='SUN')
    light_data.energy = 4.0
    light_obj = bpy.data.objects.new(name='SunLight', object_data=light_data)
    scene.collection.objects.link(light_obj)
    light_obj.rotation_euler = Euler((math.radians(45), math.radians(20), math.radians(30)), 'XYZ')

    scene.render.filepath = os.path.abspath('scratch/test_south_architecture_render.png')
    bpy.ops.render.render(write_still=True)
    print('Test render complete: scratch/test_south_architecture_render.png')

render_preview()
