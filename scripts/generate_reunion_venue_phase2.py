"""
Phase 2 Master 3D Generator: Full Real-World Site Geography, Fields, Jhaw Bon (ঝাউ বন) & Landscape
Blender 4.2+ LTS Script

100% Metric Scale (1 Unit = 1.0 Real-World Meter)
Exact GIS Coordinates & Landmarks:
1. 🕌 As-Sunnah Foundation Mosque Complex (Origin 0,0,0, 32-katha blueprint)
2. 🌲 Jhaw Bon (ঝাউ বন - Casuarina equisetifolia Forest Grove) along north/east perimeters & scenic trail
3. ⚽ China Field (Chinese Sports Club) Authentic Arena (115m x 80m, high chain-link fence, 4 stadium floodlights, cricket pitch & turf)
4. 🏫 Madrasatus Sunnah Campus (-65m, +15m, 5-story academic campus & assembly ground)
5. 🅿️ North Vehicle Parking Ground (+15m, +62m, 80m x 45m gravel surface with parking bays & vehicles)
6. 🛣️ 40-ft Central Avenue (Y = -39m, Length: 260m) & internal link roads
7. 🎪 Reunion Festival Zone (Event booths, vintage food trucks, main stage & crowd)
8. 🏷️ 3D Floating billboard zone badges matching user reference UI
"""

import bpy
import bmesh
import math
import os
import random
from mathutils import Vector, Euler

def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)

def set_bsdf(bsdf, input_names, val):
    for name in input_names:
        if name in bsdf.inputs:
            bsdf.inputs[name].default_value = val
            return True
    return False

def create_pbr_material(name, base_color, metallic=0.0, roughness=0.4, transmission=0.0, emission_color=(0,0,0,1), emission_strength=0.0):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    bsdf = nodes.get("Principled BSDF")
    if bsdf:
        set_bsdf(bsdf, ["Base Color"], base_color)
        set_bsdf(bsdf, ["Metallic"], metallic)
        set_bsdf(bsdf, ["Roughness"], roughness)
        if transmission > 0:
            set_bsdf(bsdf, ["Transmission Weight", "Transmission"], transmission)
            set_bsdf(bsdf, ["IOR"], 1.52)
        if emission_strength > 0:
            set_bsdf(bsdf, ["Emission Color"], emission_color)
            set_bsdf(bsdf, ["Emission Strength"], emission_strength)
    return mat

def add_cube(name, size, location, material=None, collection=None):
    mesh = bpy.data.meshes.new(name + "_Mesh")
    obj = bpy.data.objects.new(name, mesh)
    if collection:
        collection.objects.link(obj)
    else:
        bpy.context.scene.collection.objects.link(obj)
        
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co.x *= size[0]
        v.co.y *= size[1]
        v.co.z *= size[2]
        v.co.z += size[2] / 2.0
    bm.to_mesh(mesh)
    bm.free()
    
    obj.location = location
    if material:
        obj.data.materials.append(material)
    return obj

def add_cylinder(name, radius, depth, location, vertices=16, material=None, collection=None):
    mesh = bpy.data.meshes.new(name + "_Mesh")
    obj = bpy.data.objects.new(name, mesh)
    if collection:
        collection.objects.link(obj)
    else:
        bpy.context.scene.collection.objects.link(obj)
        
    bm = bmesh.new()
    bmesh.ops.create_cone(
        bm,
        cap_ends=True,
        cap_tris=False,
        segments=vertices,
        radius1=radius,
        radius2=radius,
        depth=depth
    )
    for v in bm.verts:
        v.co.z += depth / 2.0
    bm.to_mesh(mesh)
    bm.free()
    
    obj.location = location
    if material:
        obj.data.materials.append(material)
    return obj

def build_pointed_arch(name, width, height, depth, location, material=None, collection=None):
    mesh = bpy.data.meshes.new(name + "_Mesh")
    obj = bpy.data.objects.new(name, mesh)
    if collection:
        collection.objects.link(obj)
        
    bm = bmesh.new()
    segments = 14
    w_half = width / 2.0
    arch_spring = height * 0.55
    arch_apex = height
    
    pts_left = [Vector((-w_half, 0, 0)), Vector((-w_half, 0, arch_spring))]
    pts_right = [Vector((w_half, 0, 0)), Vector((w_half, 0, arch_spring))]
    
    r_arch = w_half * 1.25
    center_r = Vector((w_half * 0.25, 0, arch_spring))
    center_l = Vector((-w_half * 0.25, 0, arch_spring))
    
    for i in range(1, segments + 1):
        t = i / segments
        angle = math.pi - t * (math.pi / 2.0 * 0.85)
        x = center_r.x + r_arch * math.cos(angle)
        z = center_r.z + r_arch * math.sin(angle)
        if x > 0: x = 0
        if z > arch_apex: z = arch_apex
        pts_left.append(Vector((x, 0, z)))
        
        x_r = -center_l.x - r_arch * math.cos(angle)
        pts_right.append(Vector((x_r, 0, z)))
        
    front_verts = [bm.verts.new(p) for p in pts_left]
    for p in reversed(pts_right):
        if abs(p.x) > 0.05:
            front_verts.append(bm.verts.new(p))
            
    bm.verts.ensure_lookup_table()
    res = bmesh.ops.extrude_edge_only(bm, edges=[bm.edges.new((front_verts[i], front_verts[(i+1)%len(front_verts)])) for i in range(len(front_verts)-1)])
    ext_verts = [e for e in res['geom'] if isinstance(e, bmesh.types.BMVert)]
    for v in ext_verts:
        v.co.y += depth
        
    bm.to_mesh(mesh)
    bm.free()
    
    obj.location = location
    if material:
        obj.data.materials.append(material)
    return obj

def build_jhaw_tree(name, location, scale=1.0, collection=None, trunk_mat=None, foliage_mat=None):
    """Realistic tall slender Jhaw tree (ঝাউ গাছ / Casuarina equisetifolia) with tiered drooping needle foliage"""
    tree_group = bpy.data.objects.new(name, None)
    if collection:
        collection.objects.link(tree_group)
    tree_group.location = location
    
    total_h = 14.0 * scale
    trunk_r_base = 0.28 * scale
    
    # 1. Slender Columnar Trunk
    mesh_trunk = bpy.data.meshes.new(f"{name}_Trunk_Mesh")
    obj_trunk = bpy.data.objects.new(f"{name}_Trunk", mesh_trunk)
    if collection:
        collection.objects.link(obj_trunk)
    obj_trunk.parent = tree_group
    
    bm_t = bmesh.new()
    segments = 8
    prev_ring = []
    for s in range(segments + 1):
        t = s / segments
        z = t * (total_h * 0.95)
        r = trunk_r_base * (1.0 - t * 0.72)
        tilt_x = math.sin(t * 1.8) * 0.22 * scale
        tilt_y = math.cos(t * 1.5) * 0.14 * scale
        ring = []
        for i in range(10):
            ang = i * (2.0 * math.pi / 10)
            vx = tilt_x + r * math.cos(ang)
            vy = tilt_y + r * math.sin(ang)
            ring.append(bm_t.verts.new(Vector((vx, vy, z))))
        if prev_ring:
            for i in range(10):
                bm_t.faces.new([prev_ring[i], prev_ring[(i+1)%10], ring[(i+1)%10], ring[i]])
        prev_ring = ring
    bm_t.to_mesh(mesh_trunk)
    bm_t.free()
    if trunk_mat:
        obj_trunk.data.materials.append(trunk_mat)
        
    # 2. Tiered Conical Drooping Needle Foliage (Casuarina signature silhouette)
    mesh_foliage = bpy.data.meshes.new(f"{name}_Foliage_Mesh")
    obj_foliage = bpy.data.objects.new(f"{name}_Foliage", mesh_foliage)
    if collection:
        collection.objects.link(obj_foliage)
    obj_foliage.parent = tree_group
    
    bm_f = bmesh.new()
    tiers = [
        (4.2 * scale, 7.8 * scale, 2.4 * scale),
        (6.8 * scale, 10.2 * scale, 2.1 * scale),
        (9.2 * scale, 12.4 * scale, 1.7 * scale),
        (11.2 * scale, 14.0 * scale, 1.25 * scale),
        (12.8 * scale, 15.2 * scale, 0.75 * scale)
    ]
    for z_base, z_tip, r_tier in tiers:
        base_verts = []
        for i in range(12):
            ang = i * (2.0 * math.pi / 12)
            r_jit = r_tier * (0.92 + (i % 3) * 0.08)
            droop = math.sin(i * 1.5) * 0.22 * scale
            vx = r_jit * math.cos(ang)
            vy = r_jit * math.sin(ang)
            base_verts.append(bm_f.verts.new(Vector((vx, vy, z_base - droop))))
            
        tip_vert = bm_f.verts.new(Vector((0, 0, z_tip)))
        for i in range(12):
            bm_f.faces.new([base_verts[i], base_verts[(i+1)%12], tip_vert])
            
    bm_f.to_mesh(mesh_foliage)
    bm_f.free()
    if foliage_mat:
        obj_foliage.data.materials.append(foliage_mat)
        
    return tree_group

def build_palm_tree(name, location, scale=1.0, collection=None, trunk_mat=None, frond_mat=None):
    tree_group = bpy.data.objects.new(name, None)
    if collection:
        collection.objects.link(tree_group)
    tree_group.location = location
    
    trunk_height = 8.0 * scale
    radius_base = 0.35 * scale
    
    mesh_trunk = bpy.data.meshes.new(f"{name}_Trunk_Mesh")
    obj_trunk = bpy.data.objects.new(f"{name}_Trunk", mesh_trunk)
    if collection:
        collection.objects.link(obj_trunk)
    obj_trunk.parent = tree_group
    
    bm = bmesh.new()
    segments = 10
    prev_verts = []
    for s in range(segments + 1):
        t = s / segments
        z = t * trunk_height
        x_tilt = math.sin(t * 1.5) * 0.4 * scale
        y_tilt = math.cos(t * 1.2) * 0.2 * scale
        r = radius_base * (1.0 - t * 0.35)
        
        ring = []
        for i in range(12):
            ang = i * (2.0 * math.pi / 12)
            ring.append(bm.verts.new(Vector((x_tilt + r * math.cos(ang), y_tilt + r * math.sin(ang), z))))
            
        if prev_verts:
            for i in range(12):
                bm.faces.new([prev_verts[i], prev_verts[(i+1)%12], ring[(i+1)%12], ring[i]])
        prev_verts = ring
    bm.to_mesh(mesh_trunk)
    bm.free()
    if trunk_mat:
        obj_trunk.data.materials.append(trunk_mat)
        
    mesh_fronds = bpy.data.meshes.new(f"{name}_Fronds_Mesh")
    obj_fronds = bpy.data.objects.new(f"{name}_Fronds", mesh_fronds)
    if collection:
        collection.objects.link(obj_fronds)
    obj_fronds.parent = tree_group
    
    bm_f = bmesh.new()
    crown_top = Vector((math.sin(1.5)*0.4*scale, math.cos(1.2)*0.2*scale, trunk_height))
    num_fronds = 16
    for f in range(num_fronds):
        ang = f * (2.0 * math.pi / num_fronds)
        droop_tilt = 0.45 + (f % 3) * 0.15
        frond_len = (4.2 + (f % 4) * 0.4) * scale
        f_prev = None
        for step in range(7):
            st = step / 6.0
            dist = st * frond_len
            drop = math.pow(st, 1.8) * droop_tilt * frond_len
            fx = crown_top.x + dist * math.cos(ang)
            fy = crown_top.y + dist * math.sin(ang)
            fz = crown_top.z + math.sin(st * math.pi * 0.6) * (1.2 * scale) - drop
            w = math.sin(st * math.pi) * 0.45 * scale
            perp_x = -math.sin(ang) * w
            perp_y = math.cos(ang) * w
            v_l = bm_f.verts.new(Vector((fx - perp_x, fy - perp_y, fz)))
            v_r = bm_f.verts.new(Vector((fx + perp_x, fy + perp_y, fz)))
            if f_prev:
                bm_f.faces.new([f_prev[0], f_prev[1], v_r, v_l])
            f_prev = (v_l, v_r)
    bm_f.to_mesh(mesh_fronds)
    bm_f.free()
    if frond_mat:
        obj_fronds.data.materials.append(frond_mat)
        
    return tree_group

def build_stadium_floodlight_tower(name, location, height=22.0, collection=None, steel_mat=None, light_mat=None):
    """Authentic stadium floodlight lattice tower with 8-panel high-output LED rack"""
    tower = bpy.data.objects.new(name, None)
    if collection:
        collection.objects.link(tower)
    tower.location = location
    
    # 4 Steel lattice legs
    w = 1.4
    legs = [(-w, -w), (w, -w), (w, w), (-w, w)]
    for idx, (lx, ly) in enumerate(legs):
        leg = add_cylinder(f"{name}_Leg_{idx}", radius=0.10, depth=height, location=(lx, ly, 0), vertices=8, material=steel_mat, collection=collection)
        leg.parent = tower
        
    # Horizontal & cross bracing frames every 4m
    for lvl in range(1, int(height // 4) + 1):
        lz = lvl * 4.0
        brace = add_cube(f"{name}_Brace_{lvl}", (w*2 + 0.2, w*2 + 0.2, 0.15), (0, 0, lz), material=steel_mat, collection=collection)
        brace.parent = tower
        
    # Top Head Rack (Rectangular floodlight bank)
    head_frame = add_cube(f"{name}_HeadRack", (4.8, 1.2, 2.2), (0, 0, height), material=steel_mat, collection=collection)
    head_frame.parent = tower
    
    # 8 Rectangular LED Light Panels
    for col in range(4):
        for row in range(2):
            px = -1.8 + col * 1.2
            pz = height - 0.5 + row * 1.0
            led = add_cube(f"{name}_LED_{col}_{row}", (0.9, 0.15, 0.7), (px, -0.6, pz), material=light_mat, collection=collection)
            led.parent = tower
            
    # Blender Spotlight shining on pitch
    spot_data = bpy.data.lights.new(f"{name}_Spot", type='SPOT')
    spot_data.energy = 2500.0
    spot_data.spot_size = math.radians(65.0)
    spot_data.spot_blend = 0.4
    spot_data.color = (0.95, 0.98, 1.0)
    spot_obj = bpy.data.objects.new(f"{name}_SpotLight", spot_data)
    if collection:
        collection.objects.link(spot_obj)
    spot_obj.parent = tower
    spot_obj.location = Vector((0, 0, height + 0.5))
    spot_obj.rotation_euler = Euler((math.radians(50.0), 0.0, math.radians(0.0)), 'XYZ')
    
    return tower

def build_vintage_food_truck(name, location, body_color, text_sign, collection=None):
    truck = bpy.data.objects.new(name, None)
    if collection:
        collection.objects.link(truck)
    truck.location = location
    
    mat_body = create_pbr_material(f"Mat_{name}_Body", body_color, metallic=0.2, roughness=0.25)
    mat_white = create_pbr_material(f"Mat_{name}_White", (0.95, 0.95, 0.95, 1.0), roughness=0.3)
    mat_chrome = create_pbr_material(f"Mat_{name}_Chrome", (0.9, 0.9, 0.9, 1.0), metallic=0.95, roughness=0.1)
    mat_rubber = create_pbr_material(f"Mat_{name}_Tire", (0.05, 0.05, 0.05, 1.0), roughness=0.8)
    mat_glass = create_pbr_material(f"Mat_{name}_Glass", (0.08, 0.18, 0.24, 1.0), roughness=0.1, transmission=0.85)
    mat_wood = create_pbr_material(f"Mat_{name}_Wood", (0.6, 0.4, 0.25, 1.0), roughness=0.6)
    
    body_low = add_cube(f"{name}_Lower", (5.5, 2.3, 1.4), (0, 0, 0.4), material=mat_body, collection=collection)
    body_low.parent = truck
    body_top = add_cube(f"{name}_Roof", (5.3, 2.2, 1.1), (0, 0, 1.8), material=mat_white, collection=collection)
    body_top.parent = truck
    windshield = add_cube(f"{name}_Windshield", (0.1, 1.9, 0.8), (2.6, 0, 1.8), material=mat_glass, collection=collection)
    windshield.parent = truck
    hatch_shelf = add_cube(f"{name}_ServingCounter", (2.8, 0.6, 0.1), (-0.2, 1.35, 1.4), material=mat_wood, collection=collection)
    hatch_shelf.parent = truck
    awning = add_cube(f"{name}_Awning", (3.0, 0.9, 0.08), (-0.2, 1.5, 2.4), material=mat_body, collection=collection)
    awning.rotation_euler = Euler((math.radians(20), 0, 0), 'XYZ')
    awning.parent = truck
    
    wheel_offsets = [(1.7, 1.15), (1.7, -1.15), (-1.7, 1.15), (-1.7, -1.15)]
    for idx, (wx, wy) in enumerate(wheel_offsets):
        w_obj = add_cylinder(f"{name}_Wheel_{idx}", radius=0.42, depth=0.28, location=(wx, wy, 0.42), vertices=16, material=mat_rubber, collection=collection)
        w_obj.rotation_euler = Euler((math.radians(90), 0, 0), 'XYZ')
        w_obj.parent = truck
        hub = add_cylinder(f"{name}_Hub_{idx}", radius=0.22, depth=0.32, location=(wx, wy, 0.42), vertices=16, material=mat_chrome, collection=collection)
        hub.rotation_euler = Euler((math.radians(90), 0, 0), 'XYZ')
        hub.parent = truck
        
    sign_board = add_cube(f"{name}_SignBoard", (3.2, 0.2, 0.8), (0, 0, 2.9), material=mat_body, collection=collection)
    sign_board.parent = truck
    
    t_data = bpy.data.curves.new(name=f"TextData_{name}_Van", type='FONT')
    t_data.body = text_sign
    t_data.size = 0.45
    t_data.extrude = 0.04
    t_data.align_x = 'CENTER'
    t_data.align_y = 'CENTER'
    t_obj = bpy.data.objects.new(f"{name}_SignText", t_data)
    if collection:
        collection.objects.link(t_obj)
    t_obj.parent = sign_board
    t_obj.location = Vector((0, -0.15, 0.4))
    t_obj.rotation_euler = Euler((math.radians(90), 0, 0), 'XYZ')
    mat_stext = create_pbr_material(f"Mat_{name}_SText", (1.0, 0.9, 0.3, 1.0), emission_color=(1.0, 0.9, 0.3, 1.0), emission_strength=2.0)
    t_obj.data.materials.append(mat_stext)
    
    return truck

def build_event_tent_booth(name, location, canopy_color, text_label, collection=None):
    booth = bpy.data.objects.new(name, None)
    if collection:
        collection.objects.link(booth)
    booth.location = location
    
    mat_canopy = create_pbr_material(f"Mat_{name}_Canopy", canopy_color, roughness=0.5)
    mat_fabric_inner = create_pbr_material(f"Mat_{name}_Inner", (0.9, 0.88, 0.82, 1.0), roughness=0.6)
    mat_wood = create_pbr_material(f"Mat_{name}_Counter", (0.7, 0.5, 0.35, 1.0), roughness=0.5)
    mat_steel = create_pbr_material(f"Mat_{name}_Frame", (0.2, 0.2, 0.2, 1.0), metallic=0.8, roughness=0.3)
    mat_light = create_pbr_material(f"Mat_{name}_Bulb", (1.0, 0.95, 0.8, 1.0), emission_color=(1.0, 0.92, 0.75, 1.0), emission_strength=4.0)
    
    post_coords = [(-2.1, -1.9), (-2.1, 1.9), (2.1, -1.9), (2.1, 1.9)]
    for idx, (px, py) in enumerate(post_coords):
        p = add_cylinder(f"{name}_Post_{idx}", radius=0.06, depth=2.5, location=(px, py, 0), vertices=12, material=mat_steel, collection=collection)
        p.parent = booth
        
    counter = add_cube(f"{name}_Counter", (4.2, 0.7, 1.05), (0, -1.7, 0), material=mat_wood, collection=collection)
    counter.parent = booth
    back_wall = add_cube(f"{name}_BackWall", (4.2, 0.1, 2.4), (0, 1.9, 0), material=mat_fabric_inner, collection=collection)
    back_wall.parent = booth
    left_wall = add_cube(f"{name}_LeftWall", (0.1, 3.8, 2.4), (-2.1, 0, 0), material=mat_fabric_inner, collection=collection)
    left_wall.parent = booth
    right_wall = add_cube(f"{name}_RightWall", (0.1, 3.8, 2.4), (2.1, 0, 0), material=mat_fabric_inner, collection=collection)
    right_wall.parent = booth
    
    mesh_roof = bpy.data.meshes.new(f"{name}_Roof_Mesh")
    obj_roof = bpy.data.objects.new(f"{name}_Roof", mesh_roof)
    if collection:
        collection.objects.link(obj_roof)
    obj_roof.parent = booth
    
    bm_r = bmesh.new()
    v1 = bm_r.verts.new(Vector((-2.3, -2.1, 2.5)))
    v2 = bm_r.verts.new(Vector((2.3, -2.1, 2.5)))
    v3 = bm_r.verts.new(Vector((2.3, 2.1, 2.5)))
    v4 = bm_r.verts.new(Vector((-2.3, 2.1, 2.5)))
    apex = bm_r.verts.new(Vector((0, 0, 3.6)))
    
    bm_r.faces.new([v1, v2, apex])
    bm_r.faces.new([v2, v3, apex])
    bm_r.faces.new([v3, v4, apex])
    bm_r.faces.new([v4, v1, apex])
    bm_r.to_mesh(mesh_roof)
    bm_r.free()
    obj_roof.data.materials.append(mat_canopy)
    
    for i in range(7):
        bx = -1.8 + i * (3.6 / 6.0)
        by = -2.0
        bz = 2.4 - math.sin(i / 6.0 * math.pi) * 0.22
        bulb = add_cylinder(f"{name}_Bulb_{i}", radius=0.06, depth=0.1, location=(bx, by, bz), vertices=8, material=mat_light, collection=collection)
        bulb.parent = booth
        
    header = add_cube(f"{name}_Header", (3.6, 0.15, 0.55), (0, -2.05, 2.5), material=mat_wood, collection=collection)
    header.parent = booth
    
    t_data = bpy.data.curves.new(name=f"TextData_{name}_Booth", type='FONT')
    t_data.body = text_label
    t_data.size = 0.32
    t_data.extrude = 0.03
    t_data.align_x = 'CENTER'
    t_data.align_y = 'CENTER'
    t_obj = bpy.data.objects.new(f"{name}_LabelText", t_data)
    if collection:
        collection.objects.link(t_obj)
    t_obj.parent = header
    t_obj.location = Vector((0, -0.1, 0.27))
    t_obj.rotation_euler = Euler((math.radians(90), 0, 0), 'XYZ')
    mat_lbl = create_pbr_material(f"Mat_{name}_Lbl", (1.0, 1.0, 1.0, 1.0), emission_color=(1.0, 1.0, 1.0, 1.0), emission_strength=1.5)
    t_obj.data.materials.append(mat_lbl)
    
    return booth

def create_floating_badge(name, text, location, col_bg, col_text, collection=None):
    badge_group = bpy.data.objects.new(f"Badge_{name}", None)
    if collection:
        collection.objects.link(badge_group)
    badge_group.location = location
    
    mat_badge = create_pbr_material(f"Mat_Badge_{name}", col_bg, metallic=0.1, roughness=0.2, emission_color=col_bg, emission_strength=0.35)
    plaque = add_cube(f"Plaque_{name}", (14.0, 0.4, 2.4), (0, 0, 0), material=mat_badge, collection=collection)
    plaque.parent = badge_group
    
    mat_pole = create_pbr_material(f"Mat_Pole_{name}", (0.8, 0.8, 0.8, 1.0), metallic=0.8, roughness=0.2)
    pole = add_cylinder(f"Pole_{name}", radius=0.08, depth=location[2], location=(0, 0, -location[2]/2.0), material=mat_pole, collection=collection)
    pole.parent = badge_group
    
    text_data = bpy.data.curves.new(name=f"TextData_{name}", type='FONT')
    text_data.body = text
    text_data.size = 1.25
    text_data.extrude = 0.08
    text_data.align_x = 'CENTER'
    text_data.align_y = 'CENTER'
    
    text_obj = bpy.data.objects.new(f"Text_{name}", text_data)
    if collection:
        collection.objects.link(text_obj)
    text_obj.parent = badge_group
    text_obj.location = Vector((0, -0.25, 1.2))
    text_obj.rotation_euler = Euler((math.radians(90), 0, 0), 'XYZ')
    
    mat_text = create_pbr_material(f"Mat_Text_{name}", col_text, metallic=0.0, roughness=0.1, emission_color=col_text, emission_strength=1.5)
    text_obj.data.materials.append(mat_text)
    
    return badge_group

def generate_master_phase2_scene():
    clear_scene()
    scene = bpy.context.scene
    
    # 1. Environment & Lighting
    if not scene.world:
        scene.world = bpy.data.worlds.new("World")
    scene.world.use_nodes = True
    wnodes = scene.world.node_tree.nodes
    wlinks = scene.world.node_tree.links
    wnodes.clear()
    
    sky = wnodes.new(type='ShaderNodeTexSky') if 'ShaderNodeTexSky' in dir(bpy.types) else None
    bg = wnodes.new(type='ShaderNodeBackground')
    wout = wnodes.new(type='ShaderNodeOutputWorld')
    
    if sky:
        sky.sky_type = 'NISHITA'
        sky.sun_elevation = math.radians(35.0)
        sky.sun_rotation = math.radians(52.0)
        sky.dust_density = 0.4
        sky.air_density = 1.0
        wlinks.new(sky.outputs["Color"], bg.inputs["Color"])
        bg.inputs["Strength"].default_value = 0.45
    else:
        bg.inputs["Color"].default_value = (0.75, 0.85, 0.98, 1.0)
        bg.inputs["Strength"].default_value = 0.5
    wlinks.new(bg.outputs["Background"], wout.inputs["Surface"])
    
    scene.unit_settings.system = 'METRIC'
    scene.unit_settings.scale_length = 1.0
    
    # Collections
    c_mosque = bpy.data.collections.new("01_AsSunnah_Mosque_Complex")
    c_madrasa = bpy.data.collections.new("02_Madrasatus_Sunnah_Campus")
    c_chinafield = bpy.data.collections.new("03_ChinaField_Sports_Arena")
    c_jhaw = bpy.data.collections.new("04_Jhaw_Bon_Forest_Groves")
    c_parking = bpy.data.collections.new("05_North_Vehicle_Parking")
    c_infrastructure = bpy.data.collections.new("06_Roads_And_Sidewalks")
    c_festival = bpy.data.collections.new("07_Reunion_Festival_Zone")
    c_badges = bpy.data.collections.new("08_Floating_3D_Labels")
    c_light = bpy.data.collections.new("09_Lighting_And_Cameras")
    
    for c in [c_mosque, c_madrasa, c_chinafield, c_jhaw, c_parking, c_infrastructure, c_festival, c_badges, c_light]:
        scene.collection.children.link(c)
        
    # PBR Materials
    mat_stone_white = create_pbr_material("Stone_OffWhite", (0.86, 0.84, 0.81, 1.0), roughness=0.35)
    mat_stone_grey = create_pbr_material("Stone_WarmGrey", (0.65, 0.64, 0.62, 1.0), roughness=0.45)
    mat_granite_dark = create_pbr_material("Plinth_DarkGranite", (0.08, 0.08, 0.09, 1.0), roughness=0.25)
    mat_gold_trim = create_pbr_material("Gold_Trim", (0.85, 0.68, 0.22, 1.0), metallic=0.85, roughness=0.2)
    mat_bronze_jali = create_pbr_material("Bronze_Mashrabiya", (0.55, 0.38, 0.22, 1.0), metallic=0.7, roughness=0.3)
    mat_arch_glass = create_pbr_material("Arch_Tinted_Glass", (0.08, 0.18, 0.24, 1.0), roughness=0.08, transmission=0.92)
    mat_asphalt = create_pbr_material("Road_Asphalt", (0.09, 0.09, 0.10, 1.0), roughness=0.7)
    mat_curb = create_pbr_material("Road_Curb_Concrete", (0.75, 0.74, 0.72, 1.0), roughness=0.55)
    mat_paving = create_pbr_material("Plaza_Paving_Stone", (0.82, 0.80, 0.76, 1.0), roughness=0.4)
    mat_sports_turf = create_pbr_material("ChinaField_Turf", (0.08, 0.26, 0.06, 1.0), roughness=0.75)
    mat_pitch_clay = create_pbr_material("Cricket_Pitch_Clay", (0.72, 0.62, 0.48, 1.0), roughness=0.85)
    mat_general_grass = create_pbr_material("Ground_Grass", (0.12, 0.32, 0.09, 1.0), roughness=0.8)
    mat_gravel = create_pbr_material("Parking_Gravel", (0.35, 0.34, 0.32, 1.0), roughness=0.85)
    mat_white_paint = create_pbr_material("Road_Paint_White", (0.95, 0.95, 0.95, 1.0), roughness=0.3)
    
    # Vegetation Materials
    mat_palm_trunk = create_pbr_material("Palm_Trunk_Bark", (0.30, 0.22, 0.16, 1.0), roughness=0.75)
    mat_palm_frond = create_pbr_material("Palm_Frond_Green", (0.08, 0.38, 0.06, 1.0), roughness=0.35)
    mat_jhaw_trunk = create_pbr_material("Jhaw_Trunk_Bark", (0.24, 0.19, 0.16, 1.0), roughness=0.8)
    mat_jhaw_needle = create_pbr_material("Jhaw_Needle_Foliage", (0.06, 0.22, 0.08, 1.0), roughness=0.4)
    
    # Lighting & Hardware Materials
    mat_minaret_glow = create_pbr_material("Minaret_Internal_Glow", (1.0, 0.75, 0.25, 1.0), emission_color=(1.0, 0.75, 0.25, 1.0), emission_strength=8.0)
    mat_floodlight_led = create_pbr_material("Stadium_LED_Light", (0.95, 0.98, 1.0, 1.0), emission_color=(0.95, 0.98, 1.0, 1.0), emission_strength=12.0)
    mat_fence_green = create_pbr_material("Fence_GreenSteel", (0.15, 0.35, 0.2, 1.0), metallic=0.6, roughness=0.4)
    mat_steel_tower = create_pbr_material("Steel_Truss_Tower", (0.3, 0.32, 0.35, 1.0), metallic=0.85, roughness=0.3)

    # Base Ground Terrain (Extending across all real landmarks: 320m x 200m)
    ground_base = add_cube("Site_Ground_Terrain", (340.0, 220.0, 0.4), (45.0, 20.0, -0.4), material=mat_general_grass, collection=c_infrastructure)

    # =========================================================================
    # PART 1: AS-SUNNAH FOUNDATION MOSQUE COMPLEX (OFFICIAL 32-KATHA DESIGN)
    # =========================================================================
    print("1. As-Sunnah Mosque Complex (Official 32-katha blueprint)...")
    plinth = add_cube("Mosque_Complex_Plinth", (68.0, 42.0, 1.2), (-8.0, 2.0, 0), material=mat_granite_dark, collection=c_mosque)
    steps = add_cube("Mosque_Complex_Steps", (40.0, 4.0, 0.6), (-15.0, -19.5, 0), material=mat_granite_dark, collection=c_mosque)
    
    # Main Prayer Hall
    prayer_hall_x = -26.0
    prayer_hall_y = 3.5
    hall_main = add_cube("Mosque_PrayerHall_Main", (34.0, 27.0, 16.0), (prayer_hall_x, prayer_hall_y, 1.2), material=mat_stone_white, collection=c_mosque)
    hall_west_wing = add_cube("Mosque_WestWing_Wall", (2.0, 29.0, 16.5), (prayer_hall_x - 17.0, prayer_hall_y - 1.0, 1.2), material=mat_stone_grey, collection=c_mosque)
    
    # 4 Monumental Pointed Arches with Jali
    arch_spacing = 7.4
    arch_w = 5.4
    arch_h = 12.0
    for i in range(4):
        ax = prayer_hall_x - 11.1 + i * arch_spacing
        ay = -11.5
        build_pointed_arch(f"Mosque_ArchPortal_{i+1}", arch_w, arch_h, 2.2, (ax, ay, 1.2), material=mat_stone_white, collection=c_mosque)
        add_cube(f"Mosque_JaliScreen_{i+1}", (arch_w - 0.8, 0.15, arch_h - 1.0), (ax, ay + 1.2, 1.2), material=mat_bronze_jali, collection=c_mosque)
        add_cube(f"Mosque_ArchGlass_{i+1}", (arch_w - 0.9, 0.1, arch_h - 1.2), (ax, ay + 1.4, 1.2), material=mat_arch_glass, collection=c_mosque)
        add_cube(f"Mosque_DoorPortal_{i+1}", (2.6, 0.3, 3.2), (ax, ay + 0.8, 1.2), material=mat_granite_dark, collection=c_mosque)
        
    # Roof Terrace & Penthouse
    terrace_slab = add_cube("Mosque_Terrace_Slab", (32.0, 25.0, 0.4), (prayer_hall_x, prayer_hall_y, 17.2), material=mat_granite_dark, collection=c_mosque)
    add_cube("Mosque_TerraceRailing_Front", (31.6, 0.1, 1.1), (prayer_hall_x, -9.8, 17.6), material=mat_arch_glass, collection=c_mosque)
    add_cube("Mosque_TerraceRailing_Left", (0.1, 24.6, 1.1), (prayer_hall_x - 15.8, prayer_hall_y, 17.6), material=mat_arch_glass, collection=c_mosque)
    add_cube("Mosque_TerraceRailing_Right", (0.1, 24.6, 1.1), (prayer_hall_x + 15.8, prayer_hall_y, 17.6), material=mat_arch_glass, collection=c_mosque)
    add_cube("Mosque_Penthouse_Pavilion", (24.0, 18.0, 3.8), (prayer_hall_x, prayer_hall_y + 1.5, 17.6), material=mat_arch_glass, collection=c_mosque)
    add_cube("Mosque_Penthouse_Roof", (25.0, 19.0, 0.4), (prayer_hall_x, prayer_hall_y + 1.5, 21.4), material=mat_stone_white, collection=c_mosque)
    add_cube("Mosque_Crown_Fascia", (34.2, 0.8, 1.4), (prayer_hall_x, -11.5, 16.0), material=mat_stone_grey, collection=c_mosque)

    # 42m Monumental Glowing Minaret Tower
    minaret_x = -5.0
    minaret_y = 6.0
    add_cube("Mosque_Minaret_LowerShaft", (5.2, 5.2, 28.0), (minaret_x, minaret_y, 1.2), material=mat_stone_white, collection=c_mosque)
    add_cube("Mosque_Minaret_LatticeCrown", (4.8, 4.8, 12.0), (minaret_x, minaret_y, 29.2), material=mat_bronze_jali, collection=c_mosque)
    add_cube("Mosque_Minaret_GlowCore", (4.4, 4.4, 11.6), (minaret_x, minaret_y, 29.4), material=mat_minaret_glow, collection=c_mosque)
    add_cube("Mosque_Minaret_RoofCap", (5.4, 5.4, 0.8), (minaret_x, minaret_y, 41.2), material=mat_stone_grey, collection=c_mosque)
    add_cylinder("Mosque_Minaret_Spire", radius=0.15, depth=3.5, location=(minaret_x, minaret_y, 42.0), material=mat_gold_trim, collection=c_mosque)

    # Link Bridge
    add_cube("Mosque_LinkBridge", (14.0, 6.0, 4.2), (1.0, 4.0, 1.2), material=mat_arch_glass, collection=c_mosque)
    add_cube("Mosque_LinkBridge_Roof", (14.2, 6.4, 0.3), (1.0, 4.0, 5.4), material=mat_stone_white, collection=c_mosque)

    # 8-Story Islamic Center & Academy Tower
    academy_x = 16.0
    academy_y = 2.0
    add_cube("IslamicCenter_MainTower", (20.0, 30.0, 30.0), (academy_x, academy_y, 1.2), material=mat_stone_white, collection=c_mosque)
    for fl in range(1, 8):
        fz = 1.2 + fl * 3.6
        add_cube(f"IslamicCenter_Window_F{fl}", (19.6, 0.2, 1.8), (academy_x, academy_y - 15.0, fz), material=mat_arch_glass, collection=c_mosque)
        add_cube(f"IslamicCenter_Fin_F{fl}", (20.4, 0.8, 0.2), (academy_x, academy_y - 15.3, fz + 1.8), material=mat_stone_grey, collection=c_mosque)
    add_cube("IslamicCenter_JaliSpine", (4.2, 0.35, 26.0), (academy_x - 6.5, academy_y - 15.1, 4.8), material=mat_bronze_jali, collection=c_mosque)
    
    # Angled Crown
    mesh_crown = bpy.data.meshes.new("IslamicCenter_AngledCrown_Mesh")
    obj_crown = bpy.data.objects.new("IslamicCenter_AngledCrown", mesh_crown)
    c_mosque.objects.link(obj_crown)
    bm_c = bmesh.new()
    cw, cd, cz = 10.0, 15.0, 31.2
    v1 = bm_c.verts.new(Vector((academy_x - cw, academy_y - cd, cz)))
    v2 = bm_c.verts.new(Vector((academy_x + cw, academy_y - cd, cz)))
    v3 = bm_c.verts.new(Vector((academy_x + cw, academy_y + cd, cz)))
    v4 = bm_c.verts.new(Vector((academy_x - cw, academy_y + cd, cz)))
    v5 = bm_c.verts.new(Vector((academy_x - cw, academy_y - cd, cz + 4.5)))
    v6 = bm_c.verts.new(Vector((academy_x + cw, academy_y - cd, cz + 1.2)))
    v7 = bm_c.verts.new(Vector((academy_x + cw, academy_y + cd, cz + 1.2)))
    v8 = bm_c.verts.new(Vector((academy_x - cw, academy_y + cd, cz + 4.5)))
    bm_c.faces.new([v1, v2, v6, v5]); bm_c.faces.new([v2, v3, v7, v6])
    bm_c.faces.new([v3, v4, v8, v7]); bm_c.faces.new([v4, v1, v5, v8]); bm_c.faces.new([v5, v6, v7, v8])
    bm_c.to_mesh(mesh_crown); bm_c.free()
    obj_crown.data.materials.append(mat_stone_white)
    add_cube("IslamicCenter_UndercroftLobby", (18.0, 8.0, 3.8), (academy_x, academy_y - 11.0, 1.2), material=mat_arch_glass, collection=c_mosque)

    # Front Perimeter & Royal Palm Trees
    add_cube("Mosque_Front_Plaza", (74.0, 14.0, 0.2), (-8.0, -26.0, 0), material=mat_paving, collection=c_infrastructure)
    add_cube("Site_BoundaryWall_West", (24.0, 0.4, 1.8), (-32.0, -32.8, 0.2), material=mat_stone_grey, collection=c_infrastructure)
    add_cube("Site_BoundaryWall_East", (22.0, 0.4, 1.8), (17.0, -32.8, 0.2), material=mat_stone_grey, collection=c_infrastructure)
    
    palm_positions = [(-42.0, -30.0, 1.1), (-34.0, -30.0, 0.95), (-26.0, -30.0, 1.05), (-14.0, -30.0, 1.0),
                      (-2.0, -30.0, 1.1), (10.0, -30.0, 0.98), (22.0, -30.0, 1.08), (32.0, -30.0, 1.02)]
    for idx, (px, py, pscale) in enumerate(palm_positions):
        build_palm_tree(f"FrontPalm_{idx+1}", (px, py, 0.25), scale=pscale, collection=c_infrastructure, trunk_mat=mat_palm_trunk, frond_mat=mat_palm_frond)

    # =========================================================================
    # PART 2: MADRASATUS SUNNAH CAMPUS (WEST ANCHOR: -65m, +15m)
    # =========================================================================
    print("2. Madrasatus Sunnah Campus (West Anchor)...")
    m_x, m_y = -68.0, 14.0
    
    # 5-Story Academic Block (35m x 28m x 18m)
    add_cube("Madrasa_MainBuilding", (35.0, 26.0, 18.0), (m_x, m_y, 0.2), material=mat_stone_white, collection=c_madrasa)
    # Courtyard Recess & Roof Parapet
    add_cube("Madrasa_Parapet", (35.4, 26.4, 0.8), (m_x, m_y, 18.2), material=mat_stone_grey, collection=c_madrasa)
    
    # Horizontal Ribbon Windows across all 5 stories
    for lvl in range(1, 5):
        wz = 0.2 + lvl * 3.6
        add_cube(f"Madrasa_Window_L{lvl}", (32.0, 0.2, 1.6), (m_x, m_y - 13.0, wz), material=mat_arch_glass, collection=c_madrasa)
        
    # Campus Assembly & Badminton Ground
    add_cube("Madrasa_AssemblyGround", (34.0, 22.0, 0.15), (m_x, m_y - 26.0, 0.1), material=mat_sports_turf, collection=c_madrasa)
    add_cube("Madrasa_CourtyardWall", (36.0, 0.35, 1.8), (m_x, m_y - 37.0, 0.2), material=mat_curb, collection=c_madrasa)

    # =========================================================================
    # PART 3: CHINA FIELD (CHINESE SPORTS CLUB) AUTHENTIC SPORTS ARENA
    # (Exact Tournament Dimensions: 115m x 80m, High Fence, 4 Floodlights & Pitch)
    # =========================================================================
    print("3. China Field Authentic Arena (115m x 80m, Fence & Floodlights)...")
    field_x = 92.0
    field_y = 12.0
    f_w = 115.0
    f_d = 80.0
    
    # Tournament Grass Pitch Base
    add_cube("ChinaField_MainTurf", (f_w, f_d, 0.2), (field_x, field_y, 0.05), material=mat_sports_turf, collection=c_chinafield)
    
    # Center Tournament Cricket Pitch Strip (20.12m x 3.05m regulation clay/soil strip)
    add_cube("ChinaField_CricketPitch", (3.2, 20.12, 0.02), (field_x, field_y, 0.26), material=mat_pitch_clay, collection=c_chinafield)
    
    # Regulation White Pitch Markings (Thin 0.22m lines)
    w_line = 0.22
    add_cube("ChinaField_Line_N", (f_w - 4.0, w_line, 0.02), (field_x, field_y + (f_d/2 - 2.0), 0.27), material=mat_white_paint, collection=c_chinafield)
    add_cube("ChinaField_Line_S", (f_w - 4.0, w_line, 0.02), (field_x, field_y - (f_d/2 - 2.0), 0.27), material=mat_white_paint, collection=c_chinafield)
    add_cube("ChinaField_Line_E", (w_line, f_d - 4.0, 0.02), (field_x + (f_w/2 - 2.0), field_y, 0.27), material=mat_white_paint, collection=c_chinafield)
    add_cube("ChinaField_Line_W", (w_line, f_d - 4.0, 0.02), (field_x - (f_w/2 - 2.0), field_y, 0.27), material=mat_white_paint, collection=c_chinafield)
    add_cube("ChinaField_CenterLine", (w_line, f_d - 4.0, 0.02), (field_x, field_y, 0.27), material=mat_white_paint, collection=c_chinafield)
    
    # High Green Chain-Link Perimeter Fence (4.5m tall with steel posts every 8m)
    fence_h = 4.5
    # North & South fence lines
    add_cube("ChinaField_Fence_North", (f_w + 2.0, 0.15, fence_h), (field_x, field_y + f_d/2, 0.1), material=mat_fence_green, collection=c_chinafield)
    add_cube("ChinaField_Fence_South", (f_w + 2.0, 0.15, fence_h), (field_x, field_y - f_d/2, 0.1), material=mat_fence_green, collection=c_chinafield)
    # East & West fence lines
    add_cube("ChinaField_Fence_East", (0.15, f_d + 2.0, fence_h), (field_x + f_w/2, field_y, 0.1), material=mat_fence_green, collection=c_chinafield)
    add_cube("ChinaField_Fence_West", (0.15, f_d + 2.0, fence_h), (field_x - f_w/2, field_y, 0.1), material=mat_fence_green, collection=c_chinafield)
    
    # 4 Corner Stadium Floodlight Towers (22m tall)
    fl_corners = [
        (field_x - (f_w/2 - 2.0), field_y - (f_d/2 - 2.0)),
        (field_x + (f_w/2 - 2.0), field_y - (f_d/2 - 2.0)),
        (field_x - (f_w/2 - 2.0), field_y + (f_d/2 - 2.0)),
        (field_x + (f_w/2 - 2.0), field_y + (f_d/2 - 2.0))
    ]
    for idx, (fx, fy) in enumerate(fl_corners):
        build_stadium_floodlight_tower(f"ChinaField_Floodlight_{idx+1}", (fx, fy, 0.1), height=22.0, collection=c_chinafield, steel_mat=mat_steel_tower, light_mat=mat_floodlight_led)
        
    # Spectator Bleachers & Dugouts
    add_cube("ChinaField_Bleachers_North", (75.0, 8.0, 4.2), (field_x, field_y + f_d/2 + 5.0, 0.1), material=mat_curb, collection=c_chinafield)
    add_cube("ChinaField_Dugout_Home", (12.0, 3.2, 2.4), (field_x - 22.0, field_y - f_d/2 - 2.5, 0.1), material=mat_fence_green, collection=c_chinafield)
    add_cube("ChinaField_Dugout_Away", (12.0, 3.2, 2.4), (field_x + 22.0, field_y - f_d/2 - 2.5, 0.1), material=mat_fence_green, collection=c_chinafield)

    # =========================================================================
    # PART 4: JHAW BON (ঝাউ বন - CASUARINA FOREST GROVE)
    # (Dense Evergreen Forest along North/East perimeter & Scenic Photo Trail)
    # =========================================================================
    print("4. Jhaw Bon (ঝাউ বন - Casuarina Forest Grove)...")
    
    # Zone A: Northern Jhaw Bon Forest Belt (Backdrop behind China Field & Parking)
    random.seed(42) # Reproducible organic natural forest layout
    jhaw_count = 0
    for x_pos in range(35, 155, 6):
        for y_row in [52, 60, 68, 76]:
            jit_x = x_pos + random.uniform(-2.5, 2.5)
            jit_y = y_row + random.uniform(-2.0, 2.0)
            sc = random.uniform(0.9, 1.25)
            jhaw_count += 1
            build_jhaw_tree(f"JhawTree_North_{jhaw_count}", (jit_x, jit_y, 0.1), scale=sc, collection=c_jhaw, trunk_mat=mat_jhaw_trunk, foliage_mat=mat_jhaw_needle)
            
    # Zone B: Eastern Boundary Jhaw Bon Green Buffer
    for y_pos in range(-35, 45, 7):
        for x_col in [154, 162]:
            jit_x = x_col + random.uniform(-1.8, 1.8)
            jit_y = y_pos + random.uniform(-2.2, 2.2)
            sc = random.uniform(0.95, 1.2)
            jhaw_count += 1
            build_jhaw_tree(f"JhawTree_East_{jhaw_count}", (jit_x, jit_y, 0.1), scale=sc, collection=c_jhaw, trunk_mat=mat_jhaw_trunk, foliage_mat=mat_jhaw_needle)

    # Zone C: Scenic Jhaw Photo Trail (Between Madrasatus Sunnah & Mosque Courtyard)
    scenic_coords = [(-46.0, 18.0), (-45.0, 26.0), (-44.0, 34.0), (-38.0, 22.0), (-36.0, 30.0), (-40.0, 38.0)]
    for idx, (sx, sy) in enumerate(scenic_coords):
        jhaw_count += 1
        build_jhaw_tree(f"JhawTree_Scenic_{idx+1}", (sx, sy, 0.1), scale=1.1, collection=c_jhaw, trunk_mat=mat_jhaw_trunk, foliage_mat=mat_jhaw_needle)

    print(f"Planted total {jhaw_count} authentic Casuarina / Jhaw trees in Jhaw Bon groves.")

    # =========================================================================
    # PART 5: NORTH VEHICLE PARKING GROUND (+15m, +62m, 80m x 45m)
    # =========================================================================
    print("5. North Vehicle Parking Ground...")
    park_x = 10.0
    park_y = 62.0
    add_cube("NorthParking_Surface", (76.0, 42.0, 0.15), (park_x, park_y, 0.05), material=mat_gravel, collection=c_parking)
    add_cube("NorthParking_Curb", (76.8, 42.8, 0.3), (park_x, park_y, 0.1), material=mat_curb, collection=c_parking)
    
    # Demarcated Parking Bays & Model Vehicles
    mat_car_colors = [
        create_pbr_material("Car_Silver", (0.8, 0.8, 0.85, 1.0), metallic=0.85, roughness=0.2),
        create_pbr_material("Car_Navy", (0.1, 0.15, 0.3, 1.0), metallic=0.8, roughness=0.25),
        create_pbr_material("Car_White", (0.95, 0.95, 0.95, 1.0), roughness=0.3),
        create_pbr_material("Car_Red", (0.75, 0.1, 0.1, 1.0), metallic=0.75, roughness=0.25)
    ]
    for row in range(2):
        for col in range(9):
            cx = park_x - 30.0 + col * 7.5
            cy = park_y - 12.0 + row * 24.0
            # Bay Line
            add_cube(f"ParkBay_Line_{row}_{col}", (0.15, 5.0, 0.02), (cx + 3.0, cy, 0.21), material=mat_white_paint, collection=c_parking)
            # Vehicle Box (Sedan / SUV)
            c_mat = mat_car_colors[(row * 9 + col) % len(mat_car_colors)]
            car = add_cube(f"ParkedVehicle_{row}_{col}", (4.5, 2.1, 1.4), (cx, cy, 0.2), material=c_mat, collection=c_parking)

    # =========================================================================
    # PART 6: 40-FT CENTRAL AVENUE & PROMENADE
    # =========================================================================
    print("6. 40-ft Central Avenue & Roads...")
    # 40-ft Road (260m length x 12.2m width, East-West)
    add_cube("Access_Road_40ft", (280.0, 12.2, 0.15), (45.0, -39.0, 0.05), material=mat_asphalt, collection=c_infrastructure)
    add_cube("Road_Curb_North", (280.0, 0.35, 0.3), (45.0, -32.8, 0.15), material=mat_curb, collection=c_infrastructure)
    add_cube("Road_Curb_South", (280.0, 0.35, 0.3), (45.0, -45.2, 0.15), material=mat_curb, collection=c_infrastructure)
    add_cube("Sidewalk_North", (280.0, 2.5, 0.25), (45.0, -31.4, 0.1), material=mat_paving, collection=c_infrastructure)
    
    # White dashed center lines
    for i in range(27):
        cx = -85.0 + i * 10.0
        add_cube(f"Road_Dash_{i}", (4.5, 0.2, 0.02), (cx, -39.0, 0.21), material=mat_white_paint, collection=c_infrastructure)
        
    # Internal North-South Link Road connecting to Parking & Madrasa
    add_cube("Internal_LinkRoad_West", (8.0, 75.0, 0.15), (-46.0, 6.0, 0.05), material=mat_asphalt, collection=c_infrastructure)
    add_cube("Internal_LinkRoad_East", (8.0, 50.0, 0.15), (32.0, 25.0, 0.05), material=mat_asphalt, collection=c_infrastructure)

    # =========================================================================
    # PART 7: REUNION FESTIVAL PROMENADE, BOOTHS, FOOD TRUCKS & MAIN STAGE
    # (MATCHING USER REFERENCE IMAGE!)
    # =========================================================================
    print("7. Reunion Festival Promenade, Booths & Food Trucks...")
    # Curved Promenade Path
    mesh_prom = bpy.data.meshes.new("Promenade_Path_Mesh")
    obj_prom = bpy.data.objects.new("Reunion_Promenade_Path", mesh_prom)
    c_festival.objects.link(obj_prom)
    bm_p = bmesh.new()
    path_pts = [
        Vector((30.0, -32.0, 0.15)), Vector((42.0, -20.0, 0.15)), Vector((52.0, -10.0, 0.15)),
        Vector((65.0, -6.0, 0.15)), Vector((85.0, -6.0, 0.15)), Vector((110.0, -8.0, 0.15)),
        Vector((135.0, -12.0, 0.15))
    ]
    path_w = 4.5
    for i in range(len(path_pts) - 1):
        p1, p2 = path_pts[i], path_pts[i+1]
        dir_vec = (p2 - p1).normalized()
        perp = Vector((-dir_vec.y, dir_vec.x, 0)) * (path_w / 2.0)
        vl1 = bm_p.verts.new(p1 - perp); vr1 = bm_p.verts.new(p1 + perp)
        vl2 = bm_p.verts.new(p2 - perp); vr2 = bm_p.verts.new(p2 + perp)
        bm_p.faces.new([vl1, vr1, vr2, vl2])
    bm_p.to_mesh(mesh_prom); bm_p.free()
    obj_prom.data.materials.append(mat_paving)

    # Event Booths
    build_event_tent_booth("Booth_Registration", (40.0, -2.0, 0.2), (0.1, 0.18, 0.35, 1.0), "Registration & Welcome", collection=c_festival)
    build_event_tent_booth("Booth_Batch04", (48.0, 2.0, 0.2), (0.15, 0.35, 0.7, 1.0), "Batch '04 Pavilion", collection=c_festival)
    build_event_tent_booth("Booth_Souvenirs", (56.0, 6.0, 0.2), (0.85, 0.8, 0.7, 1.0), "Alumni Souvenirs & Books", collection=c_festival)
    build_event_tent_booth("Booth_FirstAid", (64.0, 9.0, 0.2), (0.95, 0.95, 0.95, 1.0), "First Aid & Emergency", collection=c_festival)

    # Vintage Food Trucks
    truck_1 = build_vintage_food_truck("Truck_Kacchi", (72.0, -18.0, 0.2), (0.55, 0.82, 0.72, 1.0), "Kacchi Express", collection=c_festival)
    truck_1.rotation_euler = Euler((0, 0, math.radians(25)), 'XYZ')
    truck_2 = build_vintage_food_truck("Truck_Chai", (88.0, -20.0, 0.2), (0.45, 0.75, 0.9, 1.0), "Traditional Chai", collection=c_festival)
    truck_2.rotation_euler = Euler((0, 0, math.radians(-15)), 'XYZ')
    add_cube("Kiosk_Bakery", (4.8, 3.2, 2.6), (80.0, -8.0, 0.2), material=mat_stone_white, collection=c_festival)
    add_cube("Kiosk_Bakery_Roof", (5.2, 3.6, 0.2), (80.0, -8.0, 2.8), material=mat_gold_trim, collection=c_festival)

    # Main Stage & Crowd
    stage_x, stage_y = 138.0, 12.0
    mat_truss = create_pbr_material("Stage_Truss_Metal", (0.25, 0.25, 0.28, 1.0), metallic=0.9, roughness=0.25)
    mat_led_screen = create_pbr_material("Stage_LED_Screen", (0.05, 0.05, 0.1, 1.0), emission_color=(0.1, 0.4, 0.8, 1.0), emission_strength=4.0)
    add_cube("Stage_MainDeck", (16.0, 10.0, 1.5), (stage_x, stage_y, 0.2), material=mat_granite_dark, collection=c_festival)
    add_cube("Stage_RoofCanopy", (16.8, 10.8, 0.4), (stage_x, stage_y, 8.5), material=mat_truss, collection=c_festival)
    for px, py in [(-8.0, -5.0), (8.0, -5.0), (-8.0, 5.0), (8.0, 5.0)]:
        add_cylinder(f"Stage_Pillar_{px}_{py}", radius=0.18, depth=7.0, location=(stage_x + px, stage_y + py, 1.7), material=mat_truss, collection=c_festival)
    add_cube("Stage_LED_Backdrop", (14.0, 0.2, 5.5), (stage_x, stage_y + 4.8, 2.5), material=mat_led_screen, collection=c_festival)
    add_cube("Stage_Speaker_L", (1.2, 1.0, 4.0), (stage_x - 9.5, stage_y - 4.5, 3.0), material=mat_granite_dark, collection=c_festival)
    add_cube("Stage_Speaker_R", (1.2, 1.0, 4.0), (stage_x + 9.5, stage_y - 4.5, 3.0), material=mat_granite_dark, collection=c_festival)
    
    # Audience Crowd
    mat_crowd = [create_pbr_material(f"Mat_Crowd_{i}", c, roughness=0.5) for i, c in enumerate([
        (0.8, 0.2, 0.2, 1.0), (0.2, 0.5, 0.8, 1.0), (0.9, 0.7, 0.2, 1.0), (0.15, 0.65, 0.35, 1.0)])]
    for row in range(5):
        for col in range(12):
            cx = stage_x - 14.0 + col * 2.4 + (row % 2) * 1.0
            cy = stage_y - 8.0 - row * 2.2
            add_cylinder(f"Crowd_{row}_{col}", radius=0.25, depth=1.75, location=(cx, cy, 0.2), vertices=8, material=mat_crowd[(row+col)%4], collection=c_festival)

    # =========================================================================
    # PART 8: 3D FLOATING BILLBOARD BADGES (MATCHING USER REFERENCE UI)
    # =========================================================================
    print("8. 3D Floating Zone Badges...")
    badges = [
        ("Mosque", "🕌 As-Sunnah Mosque", (-26.0, 3.5, 24.0), (0.05, 0.2, 0.15, 0.95), (1.0, 0.95, 0.6, 1.0)),
        ("Madrasa", "🏫 Madrasatus Sunnah", (-68.0, 14.0, 22.0), (0.15, 0.1, 0.25, 0.95), (0.8, 0.9, 1.0, 1.0)),
        ("Minaret", "✨ Glowing Minaret", (-5.0, 6.0, 44.0), (0.25, 0.2, 0.05, 0.95), (1.0, 0.85, 0.3, 1.0)),
        ("Academy", "🏢 Islamic Center", (16.0, 2.0, 36.0), (0.08, 0.15, 0.25, 0.95), (0.5, 0.9, 1.0, 1.0)),
        ("JhawBon", "🌲 Jhaw Bon Forest Grove", (85.0, 65.0, 20.0), (0.05, 0.25, 0.1, 0.95), (0.7, 1.0, 0.6, 1.0)),
        ("Parking", "🅿️ North Vehicle Parking", (10.0, 62.0, 10.0), (0.15, 0.18, 0.22, 0.95), (1.0, 1.0, 1.0, 1.0)),
        ("Registration", "🎫 Registration & Kit", (40.0, -2.0, 7.5), (0.05, 0.12, 0.3, 0.95), (1.0, 1.0, 1.0, 1.0)),
        ("FoodTrucks", "🚚 Kacchi & Chai Trucks", (80.0, -19.0, 7.5), (0.3, 0.1, 0.05, 0.95), (1.0, 0.8, 0.3, 1.0)),
        ("ChinaField", "⚽ China Field Arena", (92.0, 12.0, 14.0), (0.05, 0.25, 0.1, 0.95), (0.6, 1.0, 0.5, 1.0)),
        ("MainStage", "🎤 Reunion Main Stage", (138.0, 12.0, 14.0), (0.25, 0.05, 0.25, 0.95), (1.0, 0.6, 1.0, 1.0))
    ]
    for b_id, b_text, b_loc, b_bg, b_fg in badges:
        create_floating_badge(b_id, b_text, b_loc, b_bg, b_fg, collection=c_badges)

    # =========================================================================
    # PART 9: LIGHTING & EXPANDED GEOGRAPHIC HERO CAMERA
    # =========================================================================
    print("9. Lighting & Geographic Overview Camera...")
    sun_data = bpy.data.lights.new("Sun_Main", type='SUN')
    sun_data.energy = 1.6
    sun_data.color = (1.0, 0.98, 0.95)
    sun_data.angle = math.radians(2.5)
    sun_obj = bpy.data.objects.new("Sun_Light", sun_data)
    c_light.objects.link(sun_obj)
    sun_obj.rotation_euler = Euler((math.radians(45.0), math.radians(20.0), math.radians(55.0)), 'XYZ')
    
    fill_data = bpy.data.lights.new("Sky_Fill", type='SUN')
    fill_data.energy = 0.5
    fill_data.color = (0.75, 0.85, 1.0)
    fill_obj = bpy.data.objects.new("Sky_Fill_Light", fill_data)
    c_light.objects.link(fill_obj)
    fill_obj.rotation_euler = Euler((math.radians(70.0), math.radians(-30.0), math.radians(-110.0)), 'XYZ')

    # Hero Camera: High Elevated Perspective framing the ENTIRE geographical layout
    # (Madrasatus Sunnah on West -> Mosque Complex -> 40ft Road -> Promenade -> China Field -> Jhaw Bon Forest on North/East)
    cam_data = bpy.data.cameras.new("Hero_Venue_Camera")
    cam_data.lens = 24.0 # Wide angle to frame full 280m geographic footprint
    cam_data.clip_start = 0.5
    cam_data.clip_end = 1500.0
    cam_overview = bpy.data.objects.new("Camera_Overview", cam_data)
    c_light.objects.link(cam_overview)
    scene.camera = cam_overview
    cam_overview.location = Vector((42.0, -170.0, 115.0))
    cam_overview.rotation_euler = Euler((math.radians(58.0), 0.0, math.radians(-4.0)), 'XYZ')

    # Dedicated Jhaw Bon & China Field Close-up Camera
    cam_jhaw_data = bpy.data.cameras.new("Jhaw_ChinaField_Camera")
    cam_jhaw_data.lens = 32.0
    cam_jhaw = bpy.data.objects.new("Camera_Jhaw_Field", cam_jhaw_data)
    c_light.objects.link(cam_jhaw)
    cam_jhaw.location = Vector((95.0, -75.0, 48.0))
    cam_jhaw.rotation_euler = Euler((math.radians(62.0), 0.0, math.radians(2.0)), 'XYZ')

    # =========================================================================
    # PART 10: RENDER & EXPORTS
    # =========================================================================
    print("10. Configuring Render Settings & Exports...")
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.render.engine = 'CYCLES'
    try:
        scene.cycles.device = 'GPU'
        prefs = bpy.context.preferences.addons['cycles'].preferences
        prefs.get_devices()
        for d in prefs.devices:
            if 'RTX' in d.name or 'NVIDIA' in d.name:
                d.use = True
    except Exception as e:
        print(f"GPU note: {e}")
        
    scene.cycles.samples = 96
    scene.cycles.use_denoising = True
    
    os.makedirs("models", exist_ok=True)
    os.makedirs("renders", exist_ok=True)
    
    blend_path = os.path.abspath("models/reunion_event_venue_master.blend")
    bpy.ops.wm.save_as_mainfile(filepath=blend_path)
    print(f"Saved Master Blend to: {blend_path}")
    
    glb_path = os.path.abspath("models/reunion_event_venue_master.glb")
    bpy.ops.export_scene.gltf(
        filepath=glb_path,
        export_format='GLB',
        use_selection=False,
        export_apply=True,
        export_materials='EXPORT',
        export_lights=True
    )
    print(f"Exported Master GLB to: {glb_path}")
    
    # Render 1: Complete Geographical Overview (Mosque + Madrasa + China Field + Jhaw Bon)
    print("\nRendering Complete Geographical Overview Shot...")
    scene.camera = cam_overview
    scene.render.filepath = os.path.abspath("renders/reunion_venue_phase2_geographical_overview.png")
    bpy.ops.render.render(write_still=True)
    print("Rendered: renders/reunion_venue_phase2_geographical_overview.png")

    # Render 2: China Field & Jhaw Bon Close-up
    print("\nRendering China Field & Jhaw Bon Close-up Shot...")
    scene.camera = cam_jhaw
    scene.render.filepath = os.path.abspath("renders/china_field_and_jhaw_bon_shot.png")
    bpy.ops.render.render(write_still=True)
    print("Rendered: renders/china_field_and_jhaw_bon_shot.png")

    print("\n>>> PHASE 2 MASTER VENUE GENERATION & RENDERING COMPLETE! <<<")

if __name__ == "__main__":
    generate_master_phase2_scene()
