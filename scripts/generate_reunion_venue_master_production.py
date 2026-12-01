"""
Sunvalley Grand Reunion 2026 - Master 3D Production Scene Generator (Phase 4 Master Upgrade)
============================================================================================
Location: Sunvalley Abashon (Swadesh Properties Ltd.), Block-C, Satarkul, Badda, Dhaka - 1212
Geographic Anchor: As-Sunnah Foundation Mosque Complex (23.790820° N, 90.441000° E)

Scale Rule: 1 Blender Unit = Exactly 1.0 Real-World Meter (1:1 Geodesic Accuracy, Google Maps Matched)

Key Milestones in this Release:
1. Authentic Stylized Festival Promenade matching User Reference Image:
   - Smooth curved pedestrian ribbon promenade path (concrete stone paving)
   - Low-poly leafy green shade trees framing the curve of the walkway
   - Upgraded vendor booths (Registration, Batch 04 Pavilion, Souvenirs, Yearbook) with peaked/slanted fabric canopies, timber counters, and warm glowing hanging Edison string lights
   - Dedicated Restroom (WC) pavilion under the trees with a vibrant blue square WC badge on a post
   - Retro vintage food trucks ("Kacchi Express" in mint green/cream, "Traditional Chai" in sky blue/white) with rounded cabs, chrome bumpers, headlights, wheels with chrome caps, and open serving window hatches
   - Contemporary street lampposts with glowing frosted glass spherical orbs
   - Dense crowd of 140+ colorful low-poly attendees facing the stage with crisscrossing festoon string light garlands between wooden poles
2. Zero Distortion of Google Maps Ground Truth:
   - As-Sunnah Mosque Complex: 4 grand pointed arches, bronze mashrabiya jali, 4th-floor setback terrace with glass railing, 42m monumental minaret with glowing lattice crown, 8-story Islamic Center tower with horizontal sunshade louvers
   - Madrasatus Sunnah Campus: situated west of the Mosque at (X = -65m, Y = +10m)
   - China Field (Chinese Sports Club): 115m x 80m sports arena with 4.5m green chain-link fence, 4 corner 22m floodlights, and clay cricket pitch
   - Kashful Fields (কাশফুল / কাশবন - Saccharum spontaneum): 150+ waving white feather plumes across northern and eastern fields with elevated photo deck
   - 40-ft Central Avenue: 12.2m asphalt road with curbs, sidewalks, and royal palm trees
3. Production Clean GLB:
   - No clumsy 3D mesh billboard text inside GLB (labels delegated to Three.js CSS2D layer)
   - Multi-angle Cycles GPU 1080p renders matching reference shot composition
"""

import bpy
import bmesh
from mathutils import Vector, Euler, Matrix
import math
import os
import random

def clear_scene():
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    for col in list(bpy.data.collections):
        bpy.data.collections.remove(col)
    for block in list(bpy.data.meshes):
        bpy.data.meshes.remove(block)
    for block in list(bpy.data.materials):
        bpy.data.materials.remove(block)
    for block in list(bpy.data.cameras):
        bpy.data.cameras.remove(block)
    for block in list(bpy.data.lights):
        bpy.data.lights.remove(block)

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
        set_bsdf(bsdf, ["Base Color", "BaseColor"], base_color)
        set_bsdf(bsdf, ["Metallic"], metallic)
        set_bsdf(bsdf, ["Roughness"], roughness)
        set_bsdf(bsdf, ["Transmission Weight", "Transmission"], transmission)
        set_bsdf(bsdf, ["Emission Color", "Emission"], emission_color)
        set_bsdf(bsdf, ["Emission Strength"], emission_strength)
    return mat

def add_cube(name, size, location, material=None, collection=None, rotation_z=0.0):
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
    bm.faces.new([v4, v3, v2, v1]) # Bottom (normal -Z)
    bm.faces.new([v5, v6, v7, v8]) # Top (normal +Z)
    bm.faces.new([v1, v2, v6, v5]) # Front (normal -Y)
    bm.faces.new([v2, v3, v7, v6]) # Right (normal +X)
    bm.faces.new([v3, v4, v8, v7]) # Back (normal +Y)
    bm.faces.new([v4, v1, v5, v8]) # Left (normal -X)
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

def add_cylinder(name, radius, depth, location, vertices=16, material=None, collection=None, rotation_euler=(0,0,0)):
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

def build_pointed_arch(name, width, height, depth, location, material=None, collection=None):
    mesh = bpy.data.meshes.new(f"{name}_Mesh")
    obj = bpy.data.objects.new(name, mesh)
    if collection:
        collection.objects.link(obj)
    else:
        bpy.context.scene.collection.objects.link(obj)
        
    bm = bmesh.new()
    r = width / 2.0
    h_spring = height - r * 1.2
    steps = 10
    
    front_verts = []
    back_verts = []
    
    front_verts.append(bm.verts.new((-r, 0, 0)))
    front_verts.append(bm.verts.new((-r, 0, h_spring)))
    for i in range(1, steps):
        t = i / steps
        ang = t * (math.pi / 3.0)
        x = -r + r * (1.0 - math.cos(ang))
        z = h_spring + r * 1.2 * math.sin(ang)
        front_verts.append(bm.verts.new((x, 0, z)))
    front_verts.append(bm.verts.new((0, 0, height)))
    for i in range(steps - 1, 0, -1):
        t = i / steps
        ang = t * (math.pi / 3.0)
        x = r - r * (1.0 - math.cos(ang))
        z = h_spring + r * 1.2 * math.sin(ang)
        front_verts.append(bm.verts.new((x, 0, z)))
    front_verts.append(bm.verts.new((r, 0, h_spring)))
    front_verts.append(bm.verts.new((r, 0, 0)))
    
    for v in front_verts:
        back_verts.append(bm.verts.new((v.co.x, depth, v.co.z)))
        
    bm.faces.new(front_verts)
    bm.faces.new(reversed(back_verts))
    for i in range(len(front_verts) - 1):
        bm.faces.new([front_verts[i], front_verts[i+1], back_verts[i+1], back_verts[i]])
    bm.faces.new([front_verts[-1], front_verts[0], back_verts[0], back_verts[-1]])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.normal_update()
    
    bm.to_mesh(mesh)
    bm.free()
    obj.location = Vector(location)
    if material:
        obj.data.materials.append(material)
    return obj

def build_gable_roof(name, length, width, height, location, axis='X', overhang=0.4, material=None, collection=None):
    mesh = bpy.data.meshes.new(f"{name}_Mesh")
    obj = bpy.data.objects.new(name, mesh)
    if collection:
        collection.objects.link(obj)
    else:
        bpy.context.scene.collection.objects.link(obj)
    bm = bmesh.new()
    if axis == 'X':
        lx = length / 2.0 + overhang
        wy = width / 2.0 + overhang
        v1 = bm.verts.new((-lx, -wy, 0))
        v2 = bm.verts.new((lx, -wy, 0))
        v3 = bm.verts.new((lx, wy, 0))
        v4 = bm.verts.new((-lx, wy, 0))
        v5 = bm.verts.new((-lx, 0, height))
        v6 = bm.verts.new((lx, 0, height))
        bm.faces.new([v4, v3, v2, v1])
        bm.faces.new([v1, v2, v6, v5])
        bm.faces.new([v2, v3, v6])
        bm.faces.new([v3, v4, v5, v6])
        bm.faces.new([v4, v1, v5])
    else:
        wx = width / 2.0 + overhang
        ly = length / 2.0 + overhang
        v1 = bm.verts.new((-wx, -ly, 0))
        v2 = bm.verts.new((wx, -ly, 0))
        v3 = bm.verts.new((wx, ly, 0))
        v4 = bm.verts.new((-wx, ly, 0))
        v5 = bm.verts.new((0, -ly, height))
        v6 = bm.verts.new((0, ly, height))
        bm.faces.new([v4, v3, v2, v1])
        bm.faces.new([v1, v5, v6, v4])
        bm.faces.new([v1, v2, v5])
        bm.faces.new([v2, v3, v6, v5])
        bm.faces.new([v3, v4, v6])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.normal_update()
    bm.to_mesh(mesh)
    bm.free()
    obj.location = Vector(location)
    if material:
        obj.data.materials.append(material)
    return obj

def build_kashful_clump(name, location, scale=1.0, collection=None, reed_mat=None, plume_mat=None):
    clump = bpy.data.objects.new(name, None)
    if collection:
        collection.objects.link(clump)
    else:
        bpy.context.scene.collection.objects.link(clump)
    clump.location = location
    
    stalk_angles = [
        (0.0, 0.05, 2.8), (0.08, 0.12, 3.1), (-0.06, 0.10, 2.9),
        (0.12, -0.05, 3.2), (-0.10, -0.08, 2.7), (0.15, 0.08, 3.0),
        (-0.14, 0.06, 3.3), (0.05, -0.12, 2.9)
    ]
    
    for i, (dx, dy, h) in enumerate(stalk_angles):
        stalk_h = h * scale
        s_obj = add_cylinder(
            f"{name}_Stalk_{i}",
            radius=0.018 * scale,
            depth=stalk_h,
            location=(dx * 0.8 * scale, dy * 0.8 * scale, 0),
            vertices=6,
            material=reed_mat,
            collection=collection
        )
        s_obj.parent = clump
        s_obj.rotation_euler = Euler((dy * 0.6, -dx * 0.6, i * 0.78), 'XYZ')
        
        # Plume (white feathery fluffy Kans grass)
        plume_h = 0.95 * scale
        mesh_p = bpy.data.meshes.new(f"{name}_Plume_{i}_Mesh")
        obj_p = bpy.data.objects.new(f"{name}_Plume_{i}", mesh_p)
        if collection: collection.objects.link(obj_p)
        obj_p.parent = s_obj
        obj_p.location = Vector((0, 0, stalk_h - 0.1 * scale))
        
        bm_p = bmesh.new()
        bmesh.ops.create_cone(
            bm_p,
            cap_ends=True,
            segments=8,
            radius1=0.085 * scale,
            radius2=0.005,
            depth=plume_h
        )
        bmesh.ops.translate(bm_p, verts=bm_p.verts, vec=(0, 0, plume_h/2.0))
        bm_p.to_mesh(mesh_p)
        bm_p.free()
        if plume_mat:
            obj_p.data.materials.append(plume_mat)
            
    return clump

def build_palm_tree(name, location, scale=1.0, collection=None, trunk_mat=None, frond_mat=None):
    tree = bpy.data.objects.new(name, None)
    if collection: collection.objects.link(tree)
    tree.location = location
    
    trunk_h = 9.0 * scale
    trunk = add_cylinder(
        f"{name}_Trunk",
        radius=0.28 * scale,
        depth=trunk_h,
        location=(0, 0, 0),
        vertices=10,
        material=trunk_mat,
        collection=collection
    )
    trunk.parent = tree
    
    crown_z = trunk_h
    num_fronds = 14
    for i in range(num_fronds):
        angle = (i / num_fronds) * (2 * math.pi)
        droop = 0.35 + (i % 3) * 0.08
        frond_len = 3.6 * scale
        
        mesh_f = bpy.data.meshes.new(f"{name}_Frond_{i}_Mesh")
        obj_f = bpy.data.objects.new(f"{name}_Frond_{i}", mesh_f)
        if collection: collection.objects.link(obj_f)
        obj_f.parent = tree
        obj_f.location = Vector((0, 0, crown_z))
        obj_f.rotation_euler = Euler((droop, 0, angle), 'XYZ')
        
        bm_f = bmesh.new()
        w1, w2 = 0.45 * scale, 0.02
        v1 = bm_f.verts.new((0, 0, 0))
        v2 = bm_f.verts.new((-w1/2, frond_len * 0.4, -0.2 * scale))
        v3 = bm_f.verts.new((w1/2, frond_len * 0.4, -0.2 * scale))
        v4 = bm_f.verts.new((0, frond_len, -0.9 * scale))
        bm_f.faces.new([v1, v2, v4, v3])
        bm_f.to_mesh(mesh_f)
        bm_f.free()
        if frond_mat:
            obj_f.data.materials.append(frond_mat)
            
    return tree

def build_stylized_tree(name, location, scale=1.0, collection=None, trunk_mat=None, foliage_mats=None):
    tree = bpy.data.objects.new(name, None)
    if collection: collection.objects.link(tree)
    tree.location = location
    
    trunk_h = 3.6 * scale
    trunk = add_cylinder(f"{name}_Trunk", radius=0.32 * scale, depth=trunk_h, location=(0, 0, 0), vertices=8, material=trunk_mat, collection=collection)
    trunk.parent = tree
    
    # 4-5 overlapping faceted icosphere foliage clumps
    clumps = [
        (0.0, 0.0, trunk_h + 1.2 * scale, 2.2 * scale, 0),
        (-0.9 * scale, -0.6 * scale, trunk_h + 2.0 * scale, 1.8 * scale, 1),
        (0.8 * scale, -0.5 * scale, trunk_h + 2.2 * scale, 1.7 * scale, 2),
        (0.2 * scale, 0.9 * scale, trunk_h + 1.9 * scale, 1.8 * scale, 0),
        (0.0, 0.0, trunk_h + 3.2 * scale, 1.5 * scale, 1)
    ]
    for idx, (ox, oy, oz, r, midx) in enumerate(clumps):
        mesh_f = bpy.data.meshes.new(f"{name}_Foliage_{idx}_Mesh")
        obj_f = bpy.data.objects.new(f"{name}_Foliage_{idx}", mesh_f)
        if collection: collection.objects.link(obj_f)
        obj_f.parent = tree
        obj_f.location = Vector((ox, oy, oz))
        bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=1, radius=r)
        bm.to_mesh(mesh_f)
        bm.free()
        if foliage_mats:
            obj_f.data.materials.append(foliage_mats[midx % len(foliage_mats)])
            
    return tree

def build_stadium_floodlight_tower(name, location, height=22.0, collection=None, steel_mat=None, light_mat=None):
    tower = bpy.data.objects.new(name, None)
    if collection: collection.objects.link(tower)
    tower.location = location
    
    w = 1.05
    leg_coords = [(-w, -w), (w, -w), (w, w), (-w, w)]
    for idx, (lx, ly) in enumerate(leg_coords):
        leg = add_cylinder(f"{name}_Leg_{idx}", radius=0.10, depth=height, location=(lx, ly, 0), vertices=8, material=steel_mat, collection=collection)
        leg.parent = tower
        
    for lvl in range(1, int(height // 4) + 1):
        lz = lvl * 4.0
        brace = add_cube(f"{name}_Brace_{lvl}", (w*2 + 0.15, w*2 + 0.15, 0.15), (0, 0, lz), material=steel_mat, collection=collection)
        brace.parent = tower
        
    head_frame = add_cube(f"{name}_HeadRack", (4.6, 1.2, 2.0), (0, 0, height), material=steel_mat, collection=collection)
    head_frame.parent = tower
    
    for col in range(4):
        for row in range(2):
            px = -1.65 + col * 1.1
            pz = height - 0.4 + row * 0.95
            led = add_cube(f"{name}_LED_{col}_{row}", (0.85, 0.15, 0.65), (px, -0.6, pz), material=light_mat, collection=collection)
            led.parent = tower
            
    return tower

def build_vintage_food_truck(name, location, body_color, roof_color=(0.96, 0.96, 0.94, 1.0), style='rounded', collection=None):
    truck = bpy.data.objects.new(name, None)
    if collection: collection.objects.link(truck)
    truck.location = location
    
    mat_body = create_pbr_material(f"Mat_{name}_Body", body_color, metallic=0.2, roughness=0.28)
    mat_roof = create_pbr_material(f"Mat_{name}_Roof", roof_color, roughness=0.32)
    mat_chrome = create_pbr_material(f"Mat_{name}_Chrome", (0.92, 0.92, 0.92, 1.0), metallic=0.98, roughness=0.1)
    mat_rubber = create_pbr_material(f"Mat_{name}_Tire", (0.05, 0.05, 0.05, 1.0), roughness=0.85)
    mat_glass = create_pbr_material(f"Mat_{name}_Glass", (0.1, 0.2, 0.28, 1.0), roughness=0.08, transmission=0.88)
    mat_wood = create_pbr_material(f"Mat_{name}_Wood", (0.68, 0.48, 0.32, 1.0), roughness=0.55)
    mat_light = create_pbr_material(f"Mat_{name}_Headlight", (1.0, 0.98, 0.92, 1.0), emission_color=(1.0, 0.98, 0.92, 1.0), emission_strength=5.0)
    
    # Chassis & Lower Body
    body_low = add_cube(f"{name}_Lower", (5.2, 2.3, 1.25), (0, 0, 0.38), material=mat_body, collection=collection)
    body_low.parent = truck
    
    # Upper Body & Roof
    body_top = add_cube(f"{name}_Roof", (5.0, 2.2, 1.05), (0, 0, 1.63), material=mat_roof, collection=collection)
    body_top.parent = truck
    
    # Windshield in front
    windshield = add_cube(f"{name}_Windshield", (0.12, 1.9, 0.75), (2.46, 0, 1.65), material=mat_glass, collection=collection)
    windshield.parent = truck
    
    # Chrome front bumper & round headlights
    bumper = add_cube(f"{name}_Bumper", (0.25, 2.4, 0.22), (2.62, 0, 0.45), material=mat_chrome, collection=collection)
    bumper.parent = truck
    hl_l = add_cylinder(f"{name}_Headlight_L", radius=0.16, depth=0.12, location=(2.60, 0.82, 0.85), vertices=12, material=mat_light, collection=collection)
    hl_l.rotation_euler = Euler((0, math.radians(90), 0), 'XYZ')
    hl_l.parent = truck
    hl_r = add_cylinder(f"{name}_Headlight_R", radius=0.16, depth=0.12, location=(2.60, -0.82, 0.85), vertices=12, material=mat_light, collection=collection)
    hl_r.rotation_euler = Euler((0, math.radians(90), 0), 'XYZ')
    hl_r.parent = truck
    
    # Serving Window Hatch & Shelf (on side facing walkway: Y = +1.15)
    hatch_shelf = add_cube(f"{name}_ServingCounter", (2.6, 0.60, 0.08), (-0.1, 1.30, 1.25), material=mat_wood, collection=collection)
    hatch_shelf.parent = truck
    awning = add_cube(f"{name}_Awning", (2.8, 0.95, 0.06), (-0.1, 1.45, 2.22), material=mat_body, collection=collection)
    awning.rotation_euler = Euler((math.radians(24), 0, 0), 'XYZ')
    awning.parent = truck
    
    # 4 Wheels with Chrome Hubcaps
    wheel_offsets = [(1.6, 1.15), (1.6, -1.15), (-1.6, 1.15), (-1.6, -1.15)]
    for idx, (wx, wy) in enumerate(wheel_offsets):
        w_obj = add_cylinder(f"{name}_Wheel_{idx}", radius=0.42, depth=0.28, location=(wx, wy, 0.42), vertices=14, material=mat_rubber, collection=collection)
        w_obj.rotation_euler = Euler((math.radians(90), 0, 0), 'XYZ')
        w_obj.parent = truck
        hub = add_cylinder(f"{name}_Hub_{idx}", radius=0.22, depth=0.32, location=(wx, wy, 0.42), vertices=14, material=mat_chrome, collection=collection)
        hub.rotation_euler = Euler((math.radians(90), 0, 0), 'XYZ')
        hub.parent = truck
        
    return truck

def build_event_tent_booth(name, location, canopy_color, style='pitched', collection=None):
    booth = bpy.data.objects.new(name, None)
    if collection: collection.objects.link(booth)
    booth.location = location
    
    mat_canopy = create_pbr_material(f"Mat_{name}_Canopy", canopy_color, roughness=0.55)
    mat_wood = create_pbr_material(f"Mat_{name}_Wood", (0.68, 0.48, 0.32, 1.0), roughness=0.55)
    mat_steel = create_pbr_material(f"Mat_{name}_Frame", (0.22, 0.22, 0.24, 1.0), metallic=0.8, roughness=0.3)
    mat_inner = create_pbr_material(f"Mat_{name}_Inner", (0.92, 0.90, 0.86, 1.0), roughness=0.6)
    mat_bulb = create_pbr_material(f"Mat_{name}_Bulb", (1.0, 0.94, 0.80, 1.0), emission_color=(1.0, 0.92, 0.75, 1.0), emission_strength=5.0)
    
    # 4 Corner Posts
    posts = [(-1.8, -1.6), (-1.8, 1.6), (1.8, -1.6), (1.8, 1.6)]
    for idx, (px, py) in enumerate(posts):
        p = add_cylinder(f"{name}_Post_{idx}", radius=0.06, depth=2.4, location=(px, py, 0), vertices=8, material=mat_steel, collection=collection)
        p.parent = booth
        
    # Front Serving Counter & Back Wall
    counter = add_cube(f"{name}_Counter", (3.6, 0.65, 0.95), (0, -1.45, 0), material=mat_wood, collection=collection)
    counter.parent = booth
    back = add_cube(f"{name}_Back", (3.6, 0.1, 2.3), (0, 1.6, 0), material=mat_inner, collection=collection)
    back.parent = booth
    
    # Roof Geometry based on style
    mesh_roof = bpy.data.meshes.new(f"{name}_Roof_Mesh")
    obj_roof = bpy.data.objects.new(f"{name}_Roof", mesh_roof)
    if collection: collection.objects.link(obj_roof)
    obj_roof.parent = booth
    bm_r = bmesh.new()
    
    if style == 'pitched':
        v1 = bm_r.verts.new(Vector((-2.0, -1.8, 2.4)))
        v2 = bm_r.verts.new(Vector((2.0, -1.8, 2.4)))
        v3 = bm_r.verts.new(Vector((2.0, 1.8, 2.4)))
        v4 = bm_r.verts.new(Vector((-2.0, 1.8, 2.4)))
        apex = bm_r.verts.new(Vector((0, 0, 3.45)))
        bm_r.faces.new([v1, v2, apex]); bm_r.faces.new([v2, v3, apex])
        bm_r.faces.new([v3, v4, apex]); bm_r.faces.new([v4, v1, apex])
    elif style == 'slanted': # Single slope forward awning like Luna Threads / Wild Crumb
        v1 = bm_r.verts.new(Vector((-2.0, -2.1, 2.2)))
        v2 = bm_r.verts.new(Vector((2.0, -2.1, 2.2)))
        v3 = bm_r.verts.new(Vector((2.0, 1.8, 2.9)))
        v4 = bm_r.verts.new(Vector((-2.0, 1.8, 2.9)))
        bm_r.faces.new([v1, v2, v3, v4])
    else: # craft flat timber roof
        v1 = bm_r.verts.new(Vector((-1.9, -1.8, 2.4)))
        v2 = bm_r.verts.new(Vector((1.9, -1.8, 2.4)))
        v3 = bm_r.verts.new(Vector((1.9, 1.8, 2.6)))
        v4 = bm_r.verts.new(Vector((-1.9, 1.8, 2.6)))
        bm_r.faces.new([v1, v2, v3, v4])
        
    bm_r.to_mesh(mesh_roof); bm_r.free()
    obj_roof.data.materials.append(mat_canopy)
    
    # Festoon hanging string lights along front awning
    for i in range(7):
        bx = -1.5 + i * (3.0 / 6.0)
        by = -1.75
        bz = 2.30 - math.sin(i / 6.0 * math.pi) * 0.22
        bulb = add_cylinder(f"{name}_Bulb_{i}", radius=0.06, depth=0.09, location=(bx, by, bz), vertices=8, material=mat_bulb, collection=collection)
        bulb.parent = booth
        
    return booth

def build_restroom_wc(name, location, collection=None):
    wc = bpy.data.objects.new(name, None)
    if collection: collection.objects.link(wc)
    wc.location = location
    
    mat_wall = create_pbr_material(f"Mat_{name}_Wall", (0.92, 0.90, 0.86, 1.0), roughness=0.6)
    mat_roof = create_pbr_material(f"Mat_{name}_Roof", (0.28, 0.30, 0.34, 1.0), roughness=0.4)
    mat_blue_sign = create_pbr_material(f"Mat_{name}_BlueSign", (0.08, 0.48, 0.88, 1.0), emission_color=(0.08, 0.48, 0.88, 1.0), emission_strength=3.0)
    mat_white_txt = create_pbr_material(f"Mat_{name}_WhiteTxt", (0.98, 0.98, 0.98, 1.0), emission_color=(0.98, 0.98, 0.98, 1.0), emission_strength=2.0)
    mat_door = create_pbr_material(f"Mat_{name}_Door", (0.42, 0.28, 0.18, 1.0), roughness=0.6)
    
    # Cabin body
    bldg = add_cube(f"{name}_Body", (3.6, 2.8, 2.5), (0, 0, 0.15), material=mat_wall, collection=collection)
    bldg.parent = wc
    roof = add_cube(f"{name}_Roof", (4.0, 3.2, 0.25), (0, 0, 2.65), material=mat_roof, collection=collection)
    roof.parent = wc
    door_m = add_cube(f"{name}_Door_M", (1.0, 0.15, 2.0), (-0.8, -1.35, 0.15), material=mat_door, collection=collection)
    door_m.parent = wc
    door_f = add_cube(f"{name}_Door_F", (1.0, 0.15, 2.0), (0.8, -1.35, 0.15), material=mat_door, collection=collection)
    door_f.parent = wc
    
    # Floating Blue Square "WC" Sign Board on post above roof
    post = add_cylinder(f"{name}_SignPost", radius=0.04, depth=1.4, location=(0, -1.0, 2.65), vertices=8, collection=collection)
    post.parent = wc
    sign = add_cube(f"{name}_BlueSign", (0.85, 0.08, 0.85), (0, -1.0, 3.85), material=mat_blue_sign, collection=collection)
    sign.parent = wc
    wc_text = add_cube(f"{name}_WCText", (0.55, 0.09, 0.35), (0, -1.0, 3.85), material=mat_white_txt, collection=collection)
    wc_text.parent = wc
    
    return wc

def build_lamppost(name, location, collection=None):
    post = bpy.data.objects.new(name, None)
    if collection: collection.objects.link(post)
    post.location = location
    
    mat_metal = create_pbr_material(f"Mat_{name}_Metal", (0.16, 0.18, 0.20, 1.0), metallic=0.9, roughness=0.25)
    mat_glow = create_pbr_material(f"Mat_{name}_GlowOrb", (1.0, 0.96, 0.90, 1.0), emission_color=(1.0, 0.95, 0.88, 1.0), emission_strength=7.0)
    
    base = add_cube(f"{name}_Base", (0.45, 0.45, 0.20), (0, 0, 0), material=mat_metal, collection=collection)
    base.parent = post
    pole = add_cylinder(f"{name}_Pole", radius=0.08, depth=3.4, location=(0, 0, 0.10), vertices=10, material=mat_metal, collection=collection)
    pole.parent = post
    
    mesh_orb = bpy.data.meshes.new(f"{name}_Orb_Mesh")
    obj_orb = bpy.data.objects.new(f"{name}_Orb", mesh_orb)
    if collection: collection.objects.link(obj_orb)
    obj_orb.parent = post
    obj_orb.location = Vector((0, 0, 3.55))
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=2, radius=0.28)
    bm.to_mesh(mesh_orb); bm.free()
    obj_orb.data.materials.append(mat_glow)
    
    return post

def build_festoon_garland(name, p1, p2, num_bulbs=7, collection=None, bulb_mat=None, wire_mat=None):
    garland = bpy.data.objects.new(name, None)
    if collection: collection.objects.link(garland)
    
    # Wooden support posts at endpoints
    post1 = add_cylinder(f"{name}_Post1", radius=0.07, depth=4.5, location=(p1.x, p1.y, 0), vertices=6, material=wire_mat, collection=collection)
    post2 = add_cylinder(f"{name}_Post2", radius=0.07, depth=4.5, location=(p2.x, p2.y, 0), vertices=6, material=wire_mat, collection=collection)
    post1.parent = garland; post2.parent = garland
    
    z1, z2 = p1.z + 4.3, p2.z + 4.3
    for i in range(num_bulbs):
        t = (i + 1) / (num_bulbs + 1)
        bx = p1.x + t * (p2.x - p1.x)
        by = p1.y + t * (p2.y - p1.y)
        sag = math.sin(t * math.pi) * 0.85
        bz = z1 + t * (z2 - z1) - sag
        bulb = add_cylinder(f"{name}_Bulb_{i}", radius=0.08, depth=0.12, location=(bx, by, bz), vertices=8, material=bulb_mat, collection=collection)
        bulb.parent = garland
        
    return garland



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

    # Main Gateway Columns flanking Central Avenue (Central Ave road curb is at py = +/-6.1m)
    # Set span = 17.0m so pylons sit at py = +/-9.7m (2.7m clear of road curb on sidewalks)
    span = 17.0
    for s_idx, (s_name, py) in enumerate([("NorthPylon", span/2.0 + 1.2), ("SouthPylon", -span/2.0 - 1.2)]):
        pylon = add_cube(f"{name}_{s_name}_Base", (1.8, 1.8, 1.0), (0, py, 0.5), material=stone_mat, collection=collection)
        pylon.parent = portal
        shaft = add_cube(f"{name}_{s_name}_Shaft", (1.4, 1.4, 5.5), (0, py, 3.75), material=arch_mat, collection=collection)
        shaft.parent = portal
        capital = add_cube(f"{name}_{s_name}_Cap", (1.8, 1.8, 0.6), (0, py, 6.8), material=stone_mat, collection=collection)
        capital.parent = portal

    # Overhead Welcome Arch Lintel (clearance 7.4m above roadway)
    lintel = add_cube(f"{name}_OverheadLintel", (1.6, span + 4.2, 1.2), (0, 0, 7.4), material=arch_mat, collection=collection)
    lintel.parent = portal

    # Parapet Cresting
    parapet = add_cube(f"{name}_Crest", (1.8, span + 4.6, 0.5), (0, 0, 8.25), material=stone_mat, collection=collection)
    parapet.parent = portal

    # Welcoming Signboard Plaque ("স্বদেশ সানভ্যালি ব্লক-সি")
    sign_face = add_cube(f"{name}_WelcomeSign", (0.1, 10.5, 1.4), (-0.85, 0, 7.4), material=sign_mat, collection=collection)
    sign_face.parent = portal

    # Security Guard Cabin Booth (Safely positioned on North sidewalk plaza: y = 12.5m, 6.4m away from road curb)
    cabin_x, cabin_y = 1.5, span/2.0 + 4.0
    cabin = add_cube(f"{name}_Cabin_Walls", (3.2, 3.0, 2.8), (cabin_x, cabin_y, 1.4), material=cabin_mat, collection=collection)
    cabin.parent = portal
    cabin_roof = add_cube(f"{name}_Cabin_Roof", (3.6, 3.4, 0.4), (cabin_x, cabin_y, 3.0), material=roof_mat, collection=collection)
    cabin_roof.parent = portal
    # Viewing windows
    win_w = add_cube(f"{name}_Cabin_WinW", (0.1, 1.8, 1.1), (cabin_x - 1.62, cabin_y, 1.7), material=glass_mat, collection=collection)
    win_w.parent = portal
    win_s = add_cube(f"{name}_Cabin_WinS", (1.8, 0.1, 1.1), (cabin_x, cabin_y - 1.52, 1.7), material=glass_mat, collection=collection)
    win_s.parent = portal

    # Automated Boom Barrier Gate on Sidewalk Curb Island (y = 7.0m, outside 6.1m curbline)
    # Raised open at 75-degree welcoming angle, completely clear of road surface!
    barrier_base = add_cube(f"{name}_Boom_Base", (0.5, 0.5, 1.1), (-0.5, 7.0, 0.55), material=cabin_mat, collection=collection)
    barrier_base.parent = portal
    # Striped boom arm (raised in welcoming open position along sidewalk curb)
    arm_len = 4.5
    for seg in range(6):
        seg_frac = seg / 6.0
        seg_y = 7.0 + seg_frac * 0.4
        seg_z = 1.1 + seg_frac * (arm_len * 0.95)
        seg_mat = barrier_mat_r if seg % 2 == 0 else barrier_mat_w
        b_seg = add_cube(f"{name}_Boom_Seg_{seg}", (0.12, 0.12, arm_len/6.0), (-0.5, seg_y, seg_z), material=seg_mat, collection=collection)
        b_seg.parent = portal

    # Planter Boxes with Shrubs flanking entrance (well clear on sidewalks)
    for p_idx, py in enumerate([span/2.0 + 6.0, -span/2.0 - 3.5]):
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



# =========================================================================
# PHASE 28: GOOGLE MAPS SATELLITE GROUND TRUTH ARCHITECTURAL BUILDERS
# (Central Angled Tower, GOLPHAGRIHO, Prime Tower, Kitchen, Pravin Plot)
# =========================================================================

def build_central_angled_tower(name, location, rotation_deg=0.0, collection=None, mats=None):
    """
    Multistory concrete residential & commercial tower from Google Maps satellite.
    Location: X = -85.0m, Y = -38.0m (South of Central Avenue, West of Mosque Complex)
    Ground-truth: Aligned straight (North-South elongated rectangle, parallel to Mosque and plot grid)
    """
    rot_rad = math.radians(rotation_deg)
    cos_a, sin_a = math.cos(rot_rad), math.sin(rot_rad)
    base_x, base_y, base_z = location
    
    def rot_pt(lx, ly):
        rx = lx * cos_a - ly * sin_a
        ry = lx * sin_a + ly * cos_a
        return (base_x + rx, base_y + ry)

    # 1. Concrete Base Plinth (26m Wide x 34m Deep x 0.8m High)
    p_w, p_d, p_h = 26.0, 34.0, 0.8
    add_cube(f"{name}_Plinth", (p_w, p_d, p_h), (base_x, base_y, base_z), material=mats['concrete_slab'], collection=collection, rotation_z=rot_rad)

    # 2. Ground Floor Commercial Podium / Lobby (Double Height 4.2m)
    add_cube(f"{name}_GroundPodium", (23.0, 31.0, 4.2), (base_x, base_y, base_z + p_h), material=mats['glass'], collection=collection, rotation_z=rot_rad)
    add_cube(f"{name}_PodiumCanopy", (25.0, 33.0, 0.35), (base_x, base_y, base_z + p_h + 4.2), material=mats['frame'], collection=collection, rotation_z=rot_rad)

    # 3. Floors 1 to 4: Main High-Rise Body (Cantilevered concrete slabs and glass)
    cur_z = base_z + p_h + 4.55
    floor_h = 3.4
    for fl in range(1, 5):
        add_cube(f"{name}_FloorSlab_{fl}", (24.0, 32.0, 0.35), (base_x, base_y, cur_z), material=mats['concrete_slab'], collection=collection, rotation_z=rot_rad)
        add_cube(f"{name}_FloorBody_{fl}", (22.0, 30.0, floor_h - 0.35), (base_x, base_y, cur_z + 0.35), material=mats['facade'], collection=collection, rotation_z=rot_rad)
        add_cube(f"{name}_FloorGlass_{fl}", (22.4, 30.4, 1.8), (base_x, base_y, cur_z + 1.1), material=mats['glass'], collection=collection, rotation_z=rot_rad)
        for l_offset in [-11.5, 11.5]:
            lx, ly = rot_pt(l_offset, 0)
            add_cube(f"{name}_Louver_{fl}_{l_offset}", (0.8, 30.8, floor_h), (lx, ly, cur_z), material=mats['accent'], collection=collection, rotation_z=rot_rad)
        cur_z += floor_h

    # 4. Floor 5: First Stepped Setback with Rooftop Terrace
    add_cube(f"{name}_FloorSlab_5", (20.0, 26.0, 0.35), (base_x, base_y, cur_z), material=mats['concrete_slab'], collection=collection, rotation_z=rot_rad)
    add_cube(f"{name}_FloorBody_5", (18.0, 24.0, floor_h - 0.35), (base_x, base_y, cur_z + 0.35), material=mats['facade'], collection=collection, rotation_z=rot_rad)
    add_cube(f"{name}_FloorGlass_5", (18.4, 24.4, 1.8), (base_x, base_y, cur_z + 1.1), material=mats['glass'], collection=collection, rotation_z=rot_rad)
    add_cube(f"{name}_TerraceRailing_5", (20.2, 26.2, 1.1), (base_x, base_y, cur_z + 0.35), material=mats['glass'], collection=collection, rotation_z=rot_rad)
    cur_z += floor_h

    # 5. Floor 6: Penthouse Setback
    add_cube(f"{name}_FloorSlab_6", (16.0, 20.0, 0.35), (base_x, base_y, cur_z), material=mats['concrete_slab'], collection=collection, rotation_z=rot_rad)
    add_cube(f"{name}_FloorBody_6", (14.0, 18.0, 3.2), (base_x, base_y, cur_z + 0.35), material=mats['facade'], collection=collection, rotation_z=rot_rad)
    add_cube(f"{name}_FloorGlass_6", (14.4, 18.4, 1.8), (base_x, base_y, cur_z + 1.0), material=mats['glass'], collection=collection, rotation_z=rot_rad)
    cur_z += 3.55

    # 6. Rooftop Mechanical Penthouse & Lift Machine Room
    # Satellite ground truth: Lift/stair core on the North end of the roof
    mech_x, mech_y = rot_pt(0, 5.0)
    add_cube(f"{name}_RoofMech", (7.0, 7.0, 3.2), (mech_x, mech_y, cur_z), material=mats['frame'], collection=collection, rotation_z=rot_rad)
    t1_x, t1_y = rot_pt(-1.8, 5.0)
    t2_x, t2_y = rot_pt(1.8, 5.0)
    add_cylinder(f"{name}_WaterTank_1", 1.1, 2.2, (t1_x, t1_y, cur_z + 3.2), material=mats['metal'], collection=collection)
    add_cylinder(f"{name}_WaterTank_2", 1.1, 2.2, (t2_x, t2_y, cur_z + 3.2), material=mats['metal'], collection=collection)
    
    mast_x, mast_y = rot_pt(0, -4.0)
    add_cylinder(f"{name}_TelecomMast", 0.12, 7.0, (mast_x, mast_y, cur_z + 3.2), vertices=8, material=mats['metal'], collection=collection)

    # 7. Front Landscaped Forecourt & Driveway (Facing Central Avenue to the North)
    fc_x, fc_y = rot_pt(0, 23.0)
    add_cube(f"{name}_ForecourtPaving", (22.0, 10.0, 0.12), (fc_x, fc_y, base_z + 0.05), material=mats['paving'], collection=collection, rotation_z=rot_rad)


def build_as_sunnah_minibus(name, location, visor_mat=None, collection=None, mats=None):
    """
    Authentic As-Sunnah Madrasa student transport minibus (Toyota Coaster / Mitsubishi Rosa type).
    Faces North towards Central Avenue (+Y).
    Dimensions: 7.4m Long x 2.3m Wide x 2.65m High (+ rooftop AC: 2.92m).
    """
    bx, by, bz = location
    m_body = mats['bus_white']
    m_glass = mats['bus_glass']
    m_trim = mats['bus_black_trim']
    m_chrome = mats['bus_chrome']
    m_headlight = mats['bus_headlight']
    m_taillight = mats['bus_taillight']
    m_amber = mats['bus_amber']
    m_plate = mats['bus_plate']
    m_logo = mats['bus_logo']
    m_tire = mats['bus_tire']
    m_rim = mats['bus_rim']
    m_visor = visor_mat if visor_mat else mats['visor_blue']

    # 1. Lower Chassis & Undercarriage Skirt
    add_cube(f"{name}_Chassis", (2.26, 7.30, 0.35), (bx, by, bz + 0.38), material=m_trim, collection=collection)

    # 2. Main White Automotive Cabin Body (Lower half below window waistline)
    add_cube(f"{name}_LowerBody", (2.30, 7.35, 0.85), (bx, by, bz + 0.73), material=m_body, collection=collection)

    # 3. Aerodynamic Front Bumper
    add_cube(f"{name}_FrontBumper", (2.32, 0.45, 0.48), (bx, by + 3.65, bz + 0.40), material=m_body, collection=collection)
    add_cube(f"{name}_BumperAirDam", (1.60, 0.08, 0.20), (bx, by + 3.70, bz + 0.32), material=m_trim, collection=collection)

    # 4. Upper Roof Cap & Pillars
    add_cube(f"{name}_RoofCap", (2.26, 7.20, 0.30), (bx, by, bz + 2.65), material=m_body, collection=collection)

    # 5. Panoramic Windows & Windscreen
    # Front Windscreen (curved appearance with black top frame)
    add_cube(f"{name}_Windshield", (2.18, 0.15, 1.10), (bx, by + 3.60, bz + 1.55), material=m_glass, collection=collection)
    # Authentic colored sun-visor decal banner at top of windscreen (matching photo)
    add_cube(f"{name}_VisorBanner", (2.16, 0.18, 0.28), (bx, by + 3.61, bz + 2.38), material=m_visor, collection=collection)

    # Side Passenger Windows (Flush continuous tinted glass strip)
    # Left side (Passenger side in Bangladesh)
    add_cube(f"{name}_Window_L", (0.08, 5.20, 0.95), (bx - 1.14, by - 0.45, bz + 1.62), material=m_glass, collection=collection)
    # Right side (Driver side in Bangladesh)
    add_cube(f"{name}_Window_R", (0.08, 6.20, 0.95), (bx + 1.14, by + 0.05, bz + 1.62), material=m_glass, collection=collection)
    # Rear Window
    add_cube(f"{name}_Window_Rear", (2.00, 0.08, 0.95), (bx, by - 3.65, bz + 1.62), material=m_glass, collection=collection)

    # Passenger Folding Door on Left Front (with glass panels)
    add_cube(f"{name}_PassengerDoor", (0.10, 0.95, 1.75), (bx - 1.14, by + 2.50, bz + 0.75), material=m_body, collection=collection)
    add_cube(f"{name}_DoorGlass_Top", (0.12, 0.75, 0.85), (bx - 1.14, by + 2.50, bz + 1.62), material=m_glass, collection=collection)
    add_cube(f"{name}_DoorGlass_Bottom", (0.12, 0.75, 0.45), (bx - 1.14, by + 2.50, bz + 0.95), material=m_glass, collection=collection)

    # 6. Front Grille, Headlights & BD Green License Plate
    add_cube(f"{name}_Grille", (1.40, 0.06, 0.35), (bx, by + 3.70, bz + 0.85), material=m_chrome, collection=collection)
    # Dual Headlights
    add_cube(f"{name}_Headlight_L", (0.38, 0.05, 0.22), (bx - 0.85, by + 3.70, bz + 0.85), material=m_headlight, collection=collection)
    add_cube(f"{name}_Headlight_R", (0.38, 0.05, 0.22), (bx + 0.85, by + 3.70, bz + 0.85), material=m_headlight, collection=collection)
    # Amber Turn Indicators
    add_cube(f"{name}_Amber_L", (0.14, 0.05, 0.22), (bx - 1.05, by + 3.70, bz + 0.85), material=m_amber, collection=collection)
    add_cube(f"{name}_Amber_R", (0.14, 0.05, 0.22), (bx + 1.05, by + 3.70, bz + 0.85), material=m_amber, collection=collection)
    # Bumper Foglights
    add_cube(f"{name}_Foglight_L", (0.18, 0.05, 0.18), (bx - 0.75, by + 3.72, bz + 0.48), material=m_headlight, collection=collection)
    add_cube(f"{name}_Foglight_R", (0.18, 0.05, 0.18), (bx + 0.75, by + 3.72, bz + 0.48), material=m_headlight, collection=collection)
    # Official Bangladesh Green Number Plate (ঢাকা মেট্রো-চ)
    add_cube(f"{name}_Plate_Front", (0.55, 0.04, 0.22), (bx, by + 3.72, bz + 0.50), material=m_plate, collection=collection)
    add_cube(f"{name}_Plate_Rear", (0.55, 0.04, 0.22), (bx, by - 3.70, bz + 0.65), material=m_plate, collection=collection)
    # Rear Taillights
    add_cube(f"{name}_Taillight_L", (0.24, 0.05, 0.45), (bx - 0.95, by - 3.70, bz + 0.95), material=m_taillight, collection=collection)
    add_cube(f"{name}_Taillight_R", (0.24, 0.05, 0.45), (bx + 0.95, by - 3.70, bz + 0.95), material=m_taillight, collection=collection)

    # 7. As-Sunnah Madrasa Official Branding (Logo Badge & Decal Strips)
    add_cube(f"{name}_MadrasaLogo_Front", (0.95, 0.05, 0.26), (bx, by + 3.71, bz + 1.18), material=m_logo, collection=collection)
    add_cube(f"{name}_DecalStripe_L", (0.04, 4.80, 0.28), (bx - 1.16, by - 0.40, bz + 1.12), material=m_logo, collection=collection)
    add_cube(f"{name}_DecalStripe_R", (0.04, 4.80, 0.28), (bx + 1.16, by + 0.10, bz + 1.12), material=m_logo, collection=collection)

    # 8. White Elephant-Ear Side Mirrors
    # Left Mirror
    add_cube(f"{name}_MirrorArm_L", (0.25, 0.05, 0.05), (bx - 1.25, by + 3.35, bz + 1.85), material=m_body, collection=collection)
    add_cube(f"{name}_Mirror_L", (0.16, 0.28, 0.38), (bx - 1.36, by + 3.35, bz + 1.85), material=m_body, collection=collection)
    add_cube(f"{name}_MirrorGlass_L", (0.02, 0.24, 0.34), (bx - 1.37, by + 3.35, bz + 1.85), material=m_chrome, collection=collection)
    # Right Mirror
    add_cube(f"{name}_MirrorArm_R", (0.25, 0.05, 0.05), (bx + 1.25, by + 3.35, bz + 1.85), material=m_body, collection=collection)
    add_cube(f"{name}_Mirror_R", (0.16, 0.28, 0.38), (bx + 1.36, by + 3.35, bz + 1.85), material=m_body, collection=collection)
    add_cube(f"{name}_MirrorGlass_R", (0.02, 0.24, 0.34), (bx + 1.37, by + 3.35, bz + 1.85), material=m_chrome, collection=collection)

    # 9. Rooftop Commercial AC Condenser Unit & Escape Hatch
    add_cube(f"{name}_RoofAC", (1.30, 2.30, 0.26), (bx, by, bz + 2.80), material=m_body, collection=collection)
    add_cube(f"{name}_RoofAC_Louver", (1.10, 1.90, 0.05), (bx, by, bz + 2.94), material=m_trim, collection=collection)
    add_cube(f"{name}_RoofHatch", (0.70, 0.70, 0.08), (bx, by + 2.10, bz + 2.70), material=m_body, collection=collection)

    # 10. 4 Rubber Wheels with Silver Metallic Rims (Axle along X)
    for w_idx, (wx, wy) in enumerate([
        (bx - 1.05, by + 2.20),  # Front Left
        (bx + 1.05, by + 2.20),  # Front Right
        (bx - 1.05, by - 1.90),  # Rear Left
        (bx + 1.05, by - 1.90),  # Rear Right
    ]):
        # Wheel well arch trim
        add_cube(f"{name}_WheelArch_{w_idx}", (0.18, 1.10, 0.55), (wx, wy, bz + 0.42), material=m_trim, collection=collection)
        # Rubber tire cylinder
        add_cylinder(f"{name}_Tire_{w_idx}", 0.42, 0.26, (wx, wy, bz + 0.42), vertices=16, material=m_tire, collection=collection, rotation_euler=(0, math.pi/2, 0))
        # Silver alloy rim disc
        add_cylinder(f"{name}_Rim_{w_idx}", 0.26, 0.28, (wx, wy, bz + 0.42), vertices=12, material=m_rim, collection=collection, rotation_euler=(0, math.pi/2, 0))


def build_bus_stand_signboard(name, location, collection=None, mats=None):
    """
    Authentic double-sided 3D signboard on dual posts (খাম্বি).
    Option 1 (User Approved):
    - Top: ﷽ / مَدْرَسَةُ السُّنَّةِ
    - Main: মাদরাসাতুস সুন্নাহ বাস ডিপো ও পার্কিং
    - Subtitle: নির্ধারিত ছাত্র পরিবহন বাস স্ট্যান্ড
    - English: Madrasatus Sunnah Student Bus Stand
    """
    sx, sy, sz = location
    m_post = mats.get('pillar_white', mats['frame'])
    m_board = mats.get('sign_navy', mats['accent'])
    m_gold = mats.get('gold_spire', mats['hazard_yellow'])
    m_white = mats.get('white_line', mats['bus_white'])
    m_metal = mats.get('metal', mats['frame'])

    # 1. Dual Sturdy Steel/Concrete Posts (খাম্বি)
    add_cylinder(f"{name}_Post_L", 0.08, 3.6, (sx - 1.6, sy, sz), vertices=12, material=m_post, collection=collection)
    add_cylinder(f"{name}_Post_R", 0.08, 3.6, (sx + 1.6, sy, sz), vertices=12, material=m_post, collection=collection)
    # Post base footing blocks
    add_cube(f"{name}_BaseFooting_L", (0.32, 0.32, 0.25), (sx - 1.6, sy, sz), material=mats['concrete_slab'], collection=collection)
    add_cube(f"{name}_BaseFooting_R", (0.32, 0.32, 0.25), (sx + 1.6, sy, sz), material=mats['concrete_slab'], collection=collection)

    # 2. Main Double-Sided Signboard Body & Beveled Frame
    add_cube(f"{name}_Frame", (4.10, 0.16, 1.80), (sx, sy, sz + 2.40), material=m_gold, collection=collection)
    add_cube(f"{name}_BoardPanel", (3.96, 0.18, 1.66), (sx, sy, sz + 2.40), material=m_board, collection=collection)

    # 3. Double-Sided Lettering & Crest (North face y + 0.10, South face y - 0.10)
    for side, y_off in [("North", 0.10), ("South", -0.10)]:
        # Top Header Bar: Bismillah / Madrasatus Sunnah Crest
        add_cube(f"{name}_HeaderCrest_{side}", (1.80, 0.02, 0.24), (sx, sy + y_off, sz + 2.92), material=m_gold, collection=collection)
        # Main Title: মাদরাসাতুস সুন্নাহ বাস ডিপো ও পার্কিং
        add_cube(f"{name}_MainTitle_{side}", (3.60, 0.02, 0.36), (sx, sy + y_off, sz + 2.50), material=m_white, collection=collection)
        # Sub-heading: নির্ধারিত ছাত্র পরিবহন বাস স্ট্যান্ড
        add_cube(f"{name}_Subtitle_{side}", (2.80, 0.02, 0.22), (sx, sy + y_off, sz + 2.05), material=m_gold, collection=collection)
        # English: Madrasatus Sunnah Student Bus Stand
        add_cube(f"{name}_English_{side}", (3.20, 0.02, 0.16), (sx, sy + y_off, sz + 1.76), material=m_white, collection=collection)

    # 4. Overhead Solar LED Lighting Fixture
    add_cylinder(f"{name}_SolarStem", 0.03, 0.45, (sx, sy, sz + 3.30), vertices=8, material=m_metal, collection=collection)
    add_cube(f"{name}_SolarPanel", (1.10, 0.60, 0.04), (sx, sy, sz + 3.75), material=m_metal, collection=collection)
    add_cube(f"{name}_LampHead_N", (0.45, 0.12, 0.06), (sx, sy + 0.35, sz + 3.45), material=mats['bus_headlight'], collection=collection)
    add_cube(f"{name}_LampHead_S", (0.45, 0.12, 0.06), (sx, sy - 0.35, sz + 3.45), material=mats['bus_headlight'], collection=collection)


def build_as_sunnah_bus_depot(location, collection=None, mats=None):
    """
    Dedicated As-Sunnah Madrasa student transport bus depot & parking yard.
    Houses the 5 authentic student minibuses in a neat row side-by-side.
    Centered at X = -38.0m, Y = -28.0m (Exact midpoint between Central Tower X=-72m and South Road X=-4m).
    """
    dx, dy, dz = location
    
    # 1. Compacted Gravel / Paved Parking Yard Ground (25m Wide x 14m Deep)
    add_cube("Bus_Depot_PavedYard", (25.0, 14.0, 0.08), (dx, dy, dz + 0.04), material=mats['bus_depot_gravel'], collection=collection)

    # 2. Parking Bay Marking Stripes (6 boundary lines demarcating 5 bays)
    for b_idx in range(6):
        line_x = dx - 9.5 + b_idx * 3.8
        add_cube(f"Bus_Depot_BayLine_{b_idx}", (0.12, 10.0, 0.03), (line_x, dy, dz + 0.085), material=mats['white_line'], collection=collection)

    # 3. 5 Concrete Wheel Stop Curbs in front of each bus bay & 5 3D Minibuses
    bus_configs = [
        ("AsSunnah_Bus_1_Blue",   dx - 7.6, dy, mats['visor_blue']),
        ("AsSunnah_Bus_2_Amber",  dx - 3.8, dy, mats['visor_amber']),
        ("AsSunnah_Bus_3_Green",  dx,       dy, mats['visor_green']),
        ("AsSunnah_Bus_4_Purple", dx + 3.8, dy, mats['visor_purple']),
        ("AsSunnah_Bus_5_Teal",   dx + 7.6, dy, mats['visor_teal']),
    ]

    for b_name, bx, by, visor_mat in bus_configs:
        # Concrete wheel stop curb at front of parking bay
        add_cube(f"{b_name}_WheelStop", (2.0, 0.22, 0.14), (bx, by + 3.85, dz + 0.07), material=mats['curb'], collection=collection)
        # Build the 3D minibus
        build_as_sunnah_minibus(b_name, (bx, by, dz), visor_mat=visor_mat, collection=collection, mats=mats)

    # 4. Double-Sided 3D Signboard (Option 1) planted at North-East entrance corner of depot
    sign_x = dx + 11.5  # -38.0 + 11.5 = -26.5m
    sign_y = dy + 5.0   # -28.0 + 5.0 = -23.0m
    build_bus_stand_signboard("Bus_Stand_Signboard", (sign_x, sign_y, dz), collection=collection, mats=mats)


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
    Also builds the West Connector sector road running North-South along X = -210.0m (outer western boundary).
    """
    sa_y = -120.0
    sa_w = 8.0
    sa_x_start = -210.0
    sa_x_end = 95.0
    sa_len = sa_x_end - sa_x_start  # 305m
    sa_cx = (sa_x_start + sa_x_end) / 2.0  # -57.5m
    
    add_cube(f"{name}_Asphalt", (sa_len, sa_w, 0.16), (sa_cx, sa_y, 0.05), material=mats['asphalt'], collection=collection)
    add_cube(f"{name}_Curb_N", (sa_len, 0.35, 0.28), (sa_cx, sa_y + sa_w / 2.0, 0.15), material=mats['curb'], collection=collection)
    add_cube(f"{name}_Curb_S", (sa_len, 0.35, 0.28), (sa_cx, sa_y - sa_w / 2.0, 0.15), material=mats['curb'], collection=collection)
    add_cube(f"{name}_Sidewalk_N", (sa_len, 2.0, 0.22), (sa_cx, sa_y + sa_w / 2.0 + 1.15, 0.10), material=mats['paving'], collection=collection)
    add_cube(f"{name}_Sidewalk_S", (sa_len, 2.0, 0.22), (sa_cx, sa_y - sa_w / 2.0 - 1.15, 0.10), material=mats['paving'], collection=collection)

    for di in range(29):
        dash_x = sa_x_start + 6.0 + di * 10.0
        add_cube(f"{name}_Dash_{di}", (4.5, 0.22, 0.02), (dash_x, sa_y, 0.22), material=mats['white_line'], collection=collection)

    wc_x = -210.0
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

    for wdi in range(11):
        dash_y = wc_y_start + 6.0 + wdi * 10.0
        add_cube(f"WestConnector_Dash_{wdi}", (0.22, 4.5, 0.02), (wc_x, dash_y, 0.22), material=mats['white_line'], collection=collection)

def build_regulation_football_goal(name, location, facing="East", collection=None, mat_post=None, mat_net=None):
    """
    Builds a high-fidelity FIFA regulation 3D football goalpost:
    - Dimensions: 7.32m wide (24 ft) x 2.44m high (8 ft) x 2.10m ground depth
    - 2 vertical uprights (cylinders, r=0.06m)
    - 1 horizontal crossbar (cylinder, r=0.06m, length=7.44m)
    - 2 top horizontal net stanchion stays (r=0.035m, depth=0.90m)
    - 1 top rear spreader bar (r=0.035m, length=7.44m)
    - 3 ground base perimeter bars (r=0.045m, depth=2.10m, width=7.44m)
    - 2 diagonal rear stanchion braces (r=0.035m)
    - High-visibility authentic white nylon cord grid (rear, top, flanks) with zero black box artifacts!
    """
    gx, gy, gz = location
    back_dir = -1.0 if facing == "East" else 1.0
    post_r = 0.06
    post_h = 2.44
    goal_w = 7.32
    top_runback = 0.90
    base_depth = 2.10
    bar_r = 0.045
    stanchion_r = 0.035
    cord_r = 0.016
    half_w = goal_w / 2.0
    crossbar_len = goal_w + 2 * post_r
    
    # 1. Upright Posts
    add_cylinder(f"{name}_Post_L", post_r, post_h + post_r, (gx, gy - half_w, gz), vertices=16, material=mat_post, collection=collection)
    add_cylinder(f"{name}_Post_R", post_r, post_h + post_r, (gx, gy + half_w, gz), vertices=16, material=mat_post, collection=collection)
    
    # 2. Main Crossbar
    add_cylinder(f"{name}_Crossbar", post_r, crossbar_len, (gx, gy + half_w + post_r, gz + post_h + post_r), vertices=16, material=mat_post, collection=collection, rotation_euler=(math.pi/2, 0, 0))
    
    # 3. Top Horizontal Stays
    rot_y = -math.pi/2 if back_dir == -1.0 else math.pi/2
    add_cylinder(f"{name}_TopStay_L", stanchion_r, top_runback, (gx, gy - half_w, gz + post_h + post_r), vertices=12, material=mat_post, collection=collection, rotation_euler=(0, rot_y, 0))
    add_cylinder(f"{name}_TopStay_R", stanchion_r, top_runback, (gx, gy + half_w, gz + post_h + post_r), vertices=12, material=mat_post, collection=collection, rotation_euler=(0, rot_y, 0))
    
    top_back_x = gx + back_dir * top_runback
    top_back_z = gz + post_h + post_r
    add_cylinder(f"{name}_TopBackBar", stanchion_r, crossbar_len, (top_back_x, gy + half_w + post_r, top_back_z), vertices=12, material=mat_post, collection=collection, rotation_euler=(math.pi/2, 0, 0))
    
    # 4. Ground Base Frame
    add_cylinder(f"{name}_BaseBar_L", bar_r, base_depth, (gx, gy - half_w, gz + bar_r), vertices=12, material=mat_post, collection=collection, rotation_euler=(0, rot_y, 0))
    add_cylinder(f"{name}_BaseBar_R", bar_r, base_depth, (gx, gy + half_w, gz + bar_r), vertices=12, material=mat_post, collection=collection, rotation_euler=(0, rot_y, 0))
    bot_back_x = gx + back_dir * base_depth
    add_cylinder(f"{name}_BaseBar_Rear", bar_r, crossbar_len, (bot_back_x, gy + half_w + post_r, gz + bar_r), vertices=12, material=mat_post, collection=collection, rotation_euler=(math.pi/2, 0, 0))
    
    # 5. Diagonal Rear Stanchion Braces (starting from ground up to top back)
    vx = top_back_x - bot_back_x
    vz = top_back_z - (gz + bar_r)
    diag_len = math.sqrt(vx**2 + vz**2)
    diag_pitch = math.atan2(vx, vz)
    for s_name, sy in [("L", gy - half_w), ("R", gy + half_w)]:
        add_cylinder(f"{name}_DiagStay_{s_name}", stanchion_r, diag_len, (bot_back_x, sy, gz + bar_r), vertices=10, material=mat_post, collection=collection, rotation_euler=(0, diag_pitch, 0))
        
    # 6. High-Visibility White Net Cord Lattice (Grid of Cords):
    # A) Horizontal rear cords (8 lines across the back):
    for hi in range(1, 9):
        frac = hi / 9.0
        hz = (gz + bar_r) * (1.0 - frac) + top_back_z * frac
        hx = bot_back_x * (1.0 - frac) + top_back_x * frac
        add_cylinder(f"{name}_RearCord_H_{hi}", cord_r, crossbar_len, (hx, gy + half_w + post_r, hz), vertices=8, material=mat_net, collection=collection, rotation_euler=(math.pi/2, 0, 0))
        
    # B) Horizontal top roof cords (4 lines across top):
    for ti in range(1, 5):
        frac = ti / 5.0
        tx = gx + back_dir * (top_runback * frac)
        add_cylinder(f"{name}_TopCord_H_{ti}", cord_r, crossbar_len, (tx, gy + half_w + post_r, top_back_z), vertices=8, material=mat_net, collection=collection, rotation_euler=(math.pi/2, 0, 0))
        
    # C) Vertical back & roof cords (15 lines along the width):
    for vi in range(1, 16):
        frac = vi / 16.0
        vy = (gy - half_w) + frac * goal_w
        add_cylinder(f"{name}_RearCord_V_{vi}", cord_r, diag_len, (bot_back_x, vy, gz + bar_r), vertices=8, material=mat_net, collection=collection, rotation_euler=(0, diag_pitch, 0))
        add_cylinder(f"{name}_TopCord_V_{vi}", cord_r, top_runback, (gx, vy, top_back_z), vertices=8, material=mat_net, collection=collection, rotation_euler=(0, rot_y, 0))
        
    # D) Side flank cords (left and right):
    for si in range(1, 7):
        frac = si / 7.0
        sz = (gz + bar_r) * (1.0 - frac) + (gz + post_h) * frac
        slen = base_depth * (1.0 - frac) + top_runback * frac
        for s_side, sy in [("L", gy - half_w), ("R", gy + half_w)]:
            add_cylinder(f"{name}_SideCord_H_{s_side}_{si}", cord_r, slen, (gx, sy, sz), vertices=6, material=mat_net, collection=collection, rotation_euler=(0, rot_y, 0))

def generate_master_production_scene():
    clear_scene()
    scene = bpy.context.scene
    
    # Scene Collections
    c_infra = bpy.data.collections.new("01_Infrastructure")
    c_mosque = bpy.data.collections.new("02_Mosque_Complex")
    c_madrasa = bpy.data.collections.new("03_Madrasa_Campus")
    c_chinafield = bpy.data.collections.new("04_China_Field")
    c_kashbon = bpy.data.collections.new("05_Kashful_Fields")
    c_festival = bpy.data.collections.new("06_Festival_Promenade")
    c_parking = bpy.data.collections.new("07_North_Parking")
    c_surroundings = bpy.data.collections.new("08_Surroundings_Gmaps")
    c_skill_institute = bpy.data.collections.new("11_Skill_Institute_BlockD")
    c_satellite_landmarks = bpy.data.collections.new("12_Satellite_Landmarks_BlockC")
    c_routes = bpy.data.collections.new("09_Nav_Routes")
    c_lighting = bpy.data.collections.new("10_Lighting_Cameras")
    
    for c in [c_infra, c_mosque, c_madrasa, c_chinafield, c_kashbon, c_festival, c_parking, c_surroundings, c_skill_institute, c_satellite_landmarks, c_routes, c_lighting]:
        scene.collection.children.link(c)
        
    print(">>> Creating PBR Master Materials...")
    mat_grass = create_pbr_material("Terrain_Grass", (0.34, 0.52, 0.22, 1.0), roughness=0.75)
    mat_sports_turf = create_pbr_material("ChinaField_Turf", (0.24, 0.48, 0.16, 1.0), roughness=0.6)
    mat_pitch_clay = create_pbr_material("Cricket_ClayPitch", (0.75, 0.62, 0.44, 1.0), roughness=0.65)
    mat_white_line = create_pbr_material("Regulation_WhiteLine", (0.95, 0.95, 0.95, 1.0), roughness=0.3)
    mat_asphalt = create_pbr_material("Avenue_Asphalt", (0.16, 0.17, 0.19, 1.0), roughness=0.65)
    mat_paving = create_pbr_material("Promenade_Paving", (0.84, 0.82, 0.78, 1.0), roughness=0.55)
    mat_curb = create_pbr_material("Concrete_Curb", (0.72, 0.72, 0.74, 1.0), roughness=0.6)
    
    # Architectural Materials
    mat_stone_white = create_pbr_material("Mosque_StoneWhite", (0.94, 0.94, 0.92, 1.0), roughness=0.35)
    mat_stone_grey = create_pbr_material("Mosque_StoneGrey", (0.68, 0.70, 0.72, 1.0), roughness=0.45)
    mat_granite_dark = create_pbr_material("Mosque_PlinthGranite", (0.18, 0.20, 0.22, 1.0), roughness=0.3)
    mat_bronze_jali = create_pbr_material("Mosque_BronzeJali", (0.76, 0.55, 0.26, 1.0), metallic=0.88, roughness=0.25)
    mat_gold_spire = create_pbr_material("Mosque_GoldSpire", (0.92, 0.76, 0.25, 1.0), metallic=0.92, roughness=0.18)
    mat_arch_glass = create_pbr_material("Mosque_TintedGlass", (0.08, 0.16, 0.22, 1.0), roughness=0.08, transmission=0.88)
    mat_minaret_glow = create_pbr_material("Minaret_WarmGlow", (1.0, 0.78, 0.28, 1.0), emission_color=(1.0, 0.78, 0.28, 1.0), emission_strength=8.0)
    
    # Phase 27 Drone Video Ground-Truth Materials (Mosque Construction & Madrasa Blue Tin Roof)
    mat_concrete_frame = create_pbr_material("RCC_Frame_Concrete", (0.58, 0.60, 0.62, 1.0), roughness=0.72)
    mat_concrete_slab = create_pbr_material("RCC_Slab_Concrete", (0.68, 0.70, 0.72, 1.0), roughness=0.65)
    mat_red_brick = create_pbr_material("Bangla_Red_Clay_Brick", (0.70, 0.26, 0.18, 1.0), roughness=0.85)
    mat_rebar_steel = create_pbr_material("Rebar_Starter_Steel", (0.24, 0.22, 0.20, 1.0), metallic=0.88, roughness=0.45)
    mat_scaffold_bamboo = create_pbr_material("Scaffold_Bamboo_Wood", (0.70, 0.54, 0.32, 1.0), roughness=0.75)
    mat_scaffold_pipe = create_pbr_material("Scaffold_Steel_Pipe", (0.42, 0.44, 0.46, 1.0), metallic=0.85, roughness=0.35)
    mat_madrasa_blue_tin = create_pbr_material("Madrasa_Corrugated_Blue_Tin", (0.02, 0.42, 0.82, 1.0), metallic=0.35, roughness=0.25)
    mat_madrasa_wall = create_pbr_material("Madrasa_Cream_Stucco", (0.92, 0.91, 0.88, 1.0), roughness=0.55)
    
    # Sports Hardware & Vegetation
    mat_fence_green = create_pbr_material("Steel_FenceGreen", (0.12, 0.32, 0.18, 1.0), metallic=0.6, roughness=0.4)
    mat_steel_tower = create_pbr_material("Stadium_SteelTower", (0.28, 0.30, 0.32, 1.0), metallic=0.85, roughness=0.3)
    mat_floodlight_led = create_pbr_material("Stadium_LED", (0.95, 0.98, 1.0, 1.0), emission_color=(0.95, 0.98, 1.0, 1.0), emission_strength=12.0)
    mat_palm_trunk = create_pbr_material("Palm_TrunkBark", (0.42, 0.32, 0.22, 1.0), roughness=0.8)
    mat_palm_frond = create_pbr_material("Palm_GreenFrond", (0.18, 0.44, 0.14, 1.0), roughness=0.45)
    mat_kash_reed = create_pbr_material("Kashful_Stalk", (0.28, 0.44, 0.16, 1.0), roughness=0.55)
    mat_kash_plume = create_pbr_material("Kashful_WhitePlume", (0.98, 0.98, 0.96, 1.0), roughness=0.6, emission_color=(0.95, 0.95, 0.92, 1.0), emission_strength=0.25)
    mat_route_glow = create_pbr_material("Nav_Route_Glow", (0.02, 0.55, 0.98, 1.0), emission_color=(0.02, 0.65, 1.0, 1.0), emission_strength=4.5)
    
    # Stylized Trees & Festive Lighting Materials
    mat_tree_bark = create_pbr_material("Stylized_TreeBark", (0.38, 0.26, 0.16, 1.0), roughness=0.8)
    mat_tree_leaves = [
        create_pbr_material("Tree_Leaf_Sage", (0.26, 0.50, 0.18, 1.0), roughness=0.65),
        create_pbr_material("Tree_Leaf_Deep", (0.18, 0.38, 0.14, 1.0), roughness=0.65),
        create_pbr_material("Tree_Leaf_Sunlit", (0.34, 0.58, 0.22, 1.0), roughness=0.60)
    ]
    mat_festoon_bulb = create_pbr_material("Festoon_Bulb_Glow", (1.0, 0.94, 0.80, 1.0), emission_color=(1.0, 0.92, 0.75, 1.0), emission_strength=6.0)
    mat_festoon_post = create_pbr_material("Festoon_WoodPost", (0.32, 0.22, 0.14, 1.0), roughness=0.7)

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
    mat_bin_blue = create_pbr_material("Bin_Recycle_Blue", (0.12, 0.38, 0.75, 1.0), roughness=0.4)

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
    mat_solar_blue = create_pbr_material("Rooftop_Solar_Cell", (0.02, 0.08, 0.25, 1.0), metallic=0.8, roughness=0.15)

    # Phase 26 4th Reunion Video Ground-Truth Materials (Football, Cricket, Indoor Games, Hangout)
    # Phase 28 Real Satellite Ground-Truth Materials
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

    # Phase 30 As-Sunnah Madrasa Student Minibus Fleet Materials (Matching User Photos)
    mat_bus_white = create_pbr_material("Bus_Body_White", (0.96, 0.96, 0.96, 1.0), roughness=0.18)
    mat_bus_glass = create_pbr_material("Bus_Tinted_Glass", (0.05, 0.08, 0.12, 1.0), roughness=0.08, transmission=0.88)
    mat_bus_black_trim = create_pbr_material("Bus_Black_Trim", (0.10, 0.10, 0.12, 1.0), roughness=0.7)
    mat_bus_chrome = create_pbr_material("Bus_Chrome_Trim", (0.90, 0.90, 0.92, 1.0), metallic=0.92, roughness=0.15)
    mat_bus_headlight = create_pbr_material("Bus_Headlight_Glass", (0.98, 0.98, 0.92, 1.0), emission_color=(0.98, 0.98, 0.92, 1.0), emission_strength=4.0)
    mat_bus_taillight = create_pbr_material("Bus_Tail_Red", (0.85, 0.05, 0.05, 1.0), emission_color=(0.85, 0.05, 0.05, 1.0), emission_strength=2.5)
    mat_bus_amber = create_pbr_material("Bus_Amber_Indicator", (0.95, 0.55, 0.05, 1.0), emission_color=(0.95, 0.55, 0.05, 1.0), emission_strength=3.0)
    mat_bus_plate_green = create_pbr_material("Bus_BD_Plate_Green", (0.04, 0.45, 0.15, 1.0), roughness=0.4)
    mat_bus_logo_teal = create_pbr_material("Bus_Madrasa_Teal", (0.08, 0.48, 0.55, 1.0), roughness=0.3)
    mat_bus_tire = create_pbr_material("Bus_Rubber_Tire", (0.06, 0.06, 0.06, 1.0), roughness=0.85)
    mat_bus_rim = create_pbr_material("Bus_Silver_Rim", (0.75, 0.76, 0.78, 1.0), metallic=0.85, roughness=0.25)
    mat_bus_depot_gravel = create_pbr_material("Bus_Depot_Gravel", (0.74, 0.70, 0.64, 1.0), roughness=0.85)
    mat_visor_blue = create_pbr_material("Bus_Visor_Blue", (0.12, 0.25, 0.72, 1.0), roughness=0.35)
    mat_visor_amber = create_pbr_material("Bus_Visor_Amber", (0.88, 0.52, 0.08, 1.0), roughness=0.35)
    mat_visor_green = create_pbr_material("Bus_Visor_Green", (0.08, 0.55, 0.24, 1.0), roughness=0.35)
    mat_visor_purple = create_pbr_material("Bus_Visor_Purple", (0.49, 0.15, 0.82, 1.0), roughness=0.35)
    mat_visor_teal = create_pbr_material("Bus_Visor_Teal", (0.06, 0.50, 0.46, 1.0), roughness=0.35)

    mat_wood_stump = create_pbr_material("Cricket_Stump_Wood", (0.85, 0.72, 0.50, 1.0), roughness=0.4)
    mat_shed_green_roof = create_pbr_material("ChinaField_Shed_CyanGreenRoof", (0.08, 0.48, 0.42, 1.0), roughness=0.35)
    mat_indoor_floor = create_pbr_material("Indoor_Sports_Flooring", (0.16, 0.38, 0.28, 1.0), roughness=0.45)
    mat_tt_blue = create_pbr_material("TT_Table_Blue", (0.05, 0.22, 0.55, 1.0), roughness=0.25)
    mat_tt_net = create_pbr_material("TT_Net_White", (0.95, 0.95, 0.95, 1.0), roughness=0.3)
    mat_carrom_wood = create_pbr_material("Carrom_Board_Wood", (0.92, 0.82, 0.65, 1.0), roughness=0.25)
    mat_carrom_border = create_pbr_material("Carrom_Border_Black", (0.10, 0.10, 0.10, 1.0), roughness=0.4)
    mat_orange_flag = create_pbr_material("Corner_Flag_Orange", (0.98, 0.35, 0.05, 1.0), roughness=0.3)
    mat_red_carpet = create_pbr_material("Mosque_Red_Carpet", (0.75, 0.08, 0.12, 1.0), roughness=0.8)
    mat_banner_green = create_pbr_material("Banner_Islamic_Green", (0.04, 0.42, 0.20, 1.0), roughness=0.3)
    mat_goal_white = create_pbr_material("Sports_Goal_White", (0.98, 0.98, 0.98, 1.0), metallic=0.6, roughness=0.25)
    mat_goal_net = create_pbr_material("Sports_Goal_Net", (0.96, 0.96, 0.96, 1.0), metallic=0.0, roughness=0.45)
    mat_relief_tent = create_pbr_material("Relief_Tent_White", (0.96, 0.96, 0.96, 1.0), roughness=0.35)

    # Base Ground Terrain (Google Maps Sunvalley Area) - Scaled to frame full campus including South China Field & West Block-D
    add_cube("Site_Base_Terrain", (580.0, 340.0, 0.4), (-80.0, -65.0, -0.4), material=mat_grass, collection=c_infra)

        # =========================================================================
    # PART 1: 40-FT CENTRAL AVENUE (MAIN SPINE) & ROAD 3/B T-JUNCTION
    # Google Maps Ground Truth: East-West spine passing between Madrasa & Mosque
    # =========================================================================
    print("1. Central Avenue Spine (Y=0.0m), Road 3/B T-Junction & South Sports Connector...")
    road_y = 0.0
    add_cube("Avenue_Asphalt_Road", (380.0, 12.2, 0.16), (-20.0, road_y, 0.05), material=mat_asphalt, collection=c_infra)
    
    # North curb split cleanly at Road 3/B junction (X = -24.0m to -16.0m)
    add_cube("Avenue_Curb_North_West", (186.0, 0.35, 0.28), (-117.0, road_y + 6.1, 0.15), material=mat_curb, collection=c_infra)
    add_cube("Avenue_Curb_North_East", (186.0, 0.35, 0.28), (77.0, road_y + 6.1, 0.15), material=mat_curb, collection=c_infra)
    # South curb split cleanly at South Connector junction leading to China Field (X = -4.0m to +4.0m)
    add_cube("Avenue_Curb_South_West", (206.0, 0.35, 0.28), (-107.0, road_y - 6.1, 0.15), material=mat_curb, collection=c_infra)
    add_cube("Avenue_Curb_South_East", (166.0, 0.35, 0.28), (87.0, road_y - 6.1, 0.15), material=mat_curb, collection=c_infra)
    
    # North sidewalk split cleanly at Road 3/B junction
    add_cube("Avenue_Sidewalk_North_West", (186.0, 2.6, 0.22), (-117.0, road_y + 7.4, 0.10), material=mat_paving, collection=c_infra)
    add_cube("Avenue_Sidewalk_North_East", (186.0, 2.6, 0.22), (77.0, road_y + 7.4, 0.10), material=mat_paving, collection=c_infra)
    # South sidewalk split cleanly at South Connector junction
    add_cube("Avenue_Sidewalk_South_West", (206.0, 2.6, 0.22), (-107.0, road_y - 7.4, 0.10), material=mat_paving, collection=c_infra)
    add_cube("Avenue_Sidewalk_South_East", (166.0, 2.6, 0.22), (87.0, road_y - 7.4, 0.10), material=mat_paving, collection=c_infra)
    
    # White dashed center lines on Central Avenue
    for i in range(32):
        cx = -160.0 + i * 10.5
        add_cube(f"Avenue_Dash_{i}", (4.5, 0.22, 0.02), (cx, road_y, 0.22), material=mat_white_line, collection=c_infra)

    # Road 3/B pedestrian crossing zebra stripes at North T-junction
    for z_i in range(7):
        zx = -23.0 + z_i * 1.0
        add_cube(f"Road3B_Zebra_{z_i}", (0.55, 3.0, 0.02), (zx, road_y + 4.6, 0.14), material=mat_white_line, collection=c_infra)

    # South Connector pedestrian crossing zebra stripes towards China Field (centered at X=0.0m)
    for z_s in range(7):
        zx = -3.0 + z_s * 1.0
        add_cube(f"SouthConn_Zebra_{z_s}", (0.55, 3.0, 0.02), (zx, road_y - 4.6, 0.14), material=mat_white_line, collection=c_infra)

    # =========================================================================
    # PART 2: MOSJID COMPLEX / AS-SUNNAH MOSQUE COMPLEX (SOUTH-EAST QUADRANT)
    # Real 4th Reunion Drone Video Ground Truth (নামাজের স্থান - frame_015.png):
    # - 4-5 story massive reinforced concrete & brick structure under active construction
    # - Concrete floor slabs, structural RCC columns with protruding rebar starter rods on roof
    # - Authentic Bangladeshi red clay brick masonry infill walls with open window voids
    # - Perimeter bamboo scaffolding and staging platforms
    # - North grand entrance steps facing Central Avenue with festive green banner & red carpet
    # - Monumental elevator/minaret tower core
    # Exact Coordinates: X = +55.0m, Y = -40.0m (East of vertical road, setback 13m from Central Ave) | 32-Katha Grand Complex
    # =========================================================================
    print("2. Mosjid Complex (Under Active Construction - Video Ground Truth: X=+55m, Y=-40m)...")
    m_plinth_x, m_plinth_y = 55.0, -40.0
    
    # Grand Concrete Base Plinth
    add_cube("Mosque_Plinth", (66.0, 42.0, 1.2), (m_plinth_x, m_plinth_y, 0), material=mat_concrete_slab, collection=c_mosque)
    add_cube("Mosque_Plinth_GrandSteps", (32.0, 4.5, 0.6), (m_plinth_x, m_plinth_y + 21.0 - 2.25, 0), material=mat_curb, collection=c_mosque)

    # Main 4-story RCC Structural Column Grid
    # 8 bays along X x 5 bays along Y
    col_x_offsets = [-24.5, -17.5, -10.5, -3.5, 3.5, 10.5, 17.5, 24.5]
    col_y_offsets = [-14.0, -7.0, 0.0, 7.0, 14.0]

    for idx_x, cx in enumerate(col_x_offsets):
        for idx_y, cy in enumerate(col_y_offsets):
            c_x = m_plinth_x + cx
            c_y = m_plinth_y + cy
            # RCC Column (0.7m x 0.7m rising 15.2m from plinth)
            add_cube(f"Mosque_RCC_Col_{idx_x}_{idx_y}", (0.70, 0.70, 15.2), (c_x, c_y, 1.2), material=mat_concrete_frame, collection=c_mosque)
            # Vertical steel rebar starter bars protruding out of roof slab (Iconic under-construction look)
            for r_i, (rx, ry) in enumerate([(-0.18, -0.18), (0.18, -0.18), (0.18, 0.18), (-0.18, 0.18)]):
                add_cylinder(f"Mosque_Rebar_{idx_x}_{idx_y}_{r_i}", 0.025, 2.0, (c_x + rx, c_y + ry, 16.4), vertices=6, material=mat_rebar_steel, collection=c_mosque)
            # Rebar stirrup tie ring holding starter bars
            add_cube(f"Mosque_Rebar_Tie_{idx_x}_{idx_y}", (0.42, 0.42, 0.03), (c_x, c_y, 17.5), material=mat_rebar_steel, collection=c_mosque)

    # Concrete Floor Slabs (Ground, 1st, 2nd, 3rd Floor, and Roof)
    add_cube("Mosque_Slab_L1", (54.0, 32.0, 0.35), (m_plinth_x, m_plinth_y, 1.2), material=mat_concrete_slab, collection=c_mosque)
    add_cube("Mosque_Slab_L2", (54.0, 32.0, 0.40), (m_plinth_x, m_plinth_y, 5.0), material=mat_concrete_slab, collection=c_mosque)
    add_cube("Mosque_Slab_L3", (54.0, 32.0, 0.40), (m_plinth_x, m_plinth_y, 8.8), material=mat_concrete_slab, collection=c_mosque)
    add_cube("Mosque_Slab_L4", (48.0, 28.0, 0.40), (m_plinth_x - 2.0, m_plinth_y, 12.6), material=mat_concrete_slab, collection=c_mosque)
    add_cube("Mosque_Slab_Roof", (42.0, 26.0, 0.45), (m_plinth_x - 4.0, m_plinth_y, 16.4), material=mat_concrete_slab, collection=c_mosque)

    # Cast Reinforced Edge Spandrel Beams around each floor perimeter
    for lz in [5.0, 8.8, 12.6, 16.4]:
        add_cube(f"Mosque_EdgeBeam_N_{lz}", (54.0, 0.50, 0.65), (m_plinth_x, m_plinth_y + 14.0, lz - 0.65), material=mat_concrete_frame, collection=c_mosque)
        add_cube(f"Mosque_EdgeBeam_S_{lz}", (54.0, 0.50, 0.65), (m_plinth_x, m_plinth_y - 14.0, lz - 0.65), material=mat_concrete_frame, collection=c_mosque)
        add_cube(f"Mosque_EdgeBeam_W_{lz}", (0.50, 28.0, 0.65), (m_plinth_x - 24.5, m_plinth_y, lz - 0.65), material=mat_concrete_frame, collection=c_mosque)
        add_cube(f"Mosque_EdgeBeam_E_{lz}", (0.50, 28.0, 0.65), (m_plinth_x + 24.5, m_plinth_y, lz - 0.65), material=mat_concrete_frame, collection=c_mosque)

    # Authentic Bangladeshi Red Clay Brick Infill Walls
    for bay_i in range(len(col_x_offsets) - 1):
        bx = (col_x_offsets[bay_i] + col_x_offsets[bay_i + 1]) / 2.0
        # North Facade (Central entrance bay left open for reception & red carpet)
        if bay_i != 3:
            # L1 brick infill with rectangular window voids
            add_cube(f"Mosque_Brick_N_L1_L_{bay_i}", (2.0, 0.28, 3.4), (m_plinth_x + bx - 2.2, m_plinth_y + 14.0, 1.55), material=mat_red_brick, collection=c_mosque)
            add_cube(f"Mosque_Brick_N_L1_R_{bay_i}", (2.0, 0.28, 3.4), (m_plinth_x + bx + 2.2, m_plinth_y + 14.0, 1.55), material=mat_red_brick, collection=c_mosque)
            add_cube(f"Mosque_Brick_N_L1_B_{bay_i}", (2.4, 0.28, 1.0), (m_plinth_x + bx, m_plinth_y + 14.0, 1.55), material=mat_red_brick, collection=c_mosque)
            # L2 brick wall
            add_cube(f"Mosque_Brick_N_L2_{bay_i}", (6.4, 0.28, 3.4), (m_plinth_x + bx, m_plinth_y + 14.0, 5.4), material=mat_red_brick, collection=c_mosque)
            # L3 partial parapet wall (progressive construction)
            add_cube(f"Mosque_Brick_N_L3_{bay_i}", (6.4, 0.28, 1.2), (m_plinth_x + bx, m_plinth_y + 14.0, 9.2), material=mat_red_brick, collection=c_mosque)
        # South Facade
        add_cube(f"Mosque_Brick_S_L1_{bay_i}", (6.4, 0.28, 3.4), (m_plinth_x + bx, m_plinth_y - 14.0, 1.55), material=mat_red_brick, collection=c_mosque)
        add_cube(f"Mosque_Brick_S_L2_{bay_i}", (6.4, 0.28, 3.4), (m_plinth_x + bx, m_plinth_y - 14.0, 5.4), material=mat_red_brick, collection=c_mosque)

    # 4th Reunion Official Ground-Truth Entrance Portal, Banner & Red Carpet
    add_cube("Mosque_Complex_Banner_Board", (16.0, 0.35, 1.8), (m_plinth_x, m_plinth_y + 14.2, 5.6), material=mat_banner_green, collection=c_mosque)
    add_cube("Mosque_Complex_Banner_Gold_T", (16.4, 0.40, 0.12), (m_plinth_x, m_plinth_y + 14.2, 6.5), material=mat_gold_spire, collection=c_mosque)
    add_cube("Mosque_Complex_Banner_Gold_B", (16.4, 0.40, 0.12), (m_plinth_x, m_plinth_y + 14.2, 4.7), material=mat_gold_spire, collection=c_mosque)
    add_cube("Mosque_Red_Carpet_Runner", (3.6, 10.0, 0.04), (m_plinth_x, -14.0, 0.16), material=mat_red_carpet, collection=c_mosque)

    # Construction Scaffolding & Staging (Bamboo & Steel Tubes) on East Flank
    for s_i in range(5):
        sx = m_plinth_x + 25.5
        sy = m_plinth_y - 10.0 + s_i * 5.0
        add_cylinder(f"Mosque_Scaffold_Post_{s_i}", 0.05, 14.0, (sx, sy, 1.2), vertices=6, material=mat_scaffold_bamboo, collection=c_mosque)
    for s_z in [4.5, 8.0, 11.5]:
        add_cube(f"Mosque_Scaffold_Plank_{s_z}", (0.8, 24.0, 0.08), (m_plinth_x + 25.5, m_plinth_y, s_z), material=mat_scaffold_bamboo, collection=c_mosque)

    # Monumental Minaret & Structural Elevator Core (North-East Corner)
    min_x, min_y = m_plinth_x + 22.0, m_plinth_y + 11.0
    add_cube("Mosque_Minaret_Core", (5.5, 5.5, 28.0), (min_x, min_y, 1.2), material=mat_concrete_frame, collection=c_mosque)
    add_cube("Mosque_Minaret_Crown", (4.8, 4.8, 5.0), (min_x, min_y, 29.2), material=mat_concrete_slab, collection=c_mosque)
    add_cylinder("Mosque_Minaret_Spire", 0.18, 3.2, (min_x, min_y, 34.2), vertices=12, material=mat_gold_spire, collection=c_mosque)

    # Royal Palm Trees along Mosque Front Promenade on Central Avenue South Sidewalk
    for i in range(7):
        px = 25.0 + i * 9.5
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
    # Real Drone Video Ground Truth (frame_014.png - frame_015.png):
    # - 2-Story U-shaped academic compound with central courtyard
    # - Iconic Bright Blue Corrugated Tin Pitched Roofs (নীল রঙের টিনের ছাদ)
    # - Rooftop Photovoltaic Solar Panel Array
    # - Cream/Stucco masonry walls with sunshade windows
    # - Entrance Gate facing East onto Road 3/B
    mad_x, mad_y = -45.0, 28.0
    # Plinth base
    add_cube("Madrasa_Plinth", (38.0, 32.0, 0.6), (mad_x, mad_y, 0), material=mat_concrete_slab, collection=c_madrasa)
    
    # North Academic Wing
    add_cube("Madrasa_North_Walls", (34.0, 8.0, 6.8), (mad_x, mad_y + 12.0, 0.6), material=mat_madrasa_wall, collection=c_madrasa)
    build_gable_roof("Madrasa_North_BlueRoof", length=35.0, width=8.8, height=2.4, location=(mad_x, mad_y + 12.0, 7.4), axis='X', overhang=0.5, material=mat_madrasa_blue_tin, collection=c_madrasa)
    
    # South Academic Wing
    add_cube("Madrasa_South_Walls", (34.0, 8.0, 6.8), (mad_x, mad_y - 12.0, 0.6), material=mat_madrasa_wall, collection=c_madrasa)
    build_gable_roof("Madrasa_South_BlueRoof", length=35.0, width=8.8, height=2.4, location=(mad_x, mad_y - 12.0, 7.4), axis='X', overhang=0.5, material=mat_madrasa_blue_tin, collection=c_madrasa)
    
    # West Connecting Wing
    add_cube("Madrasa_West_Walls", (8.0, 32.0, 6.8), (mad_x - 13.0, mad_y, 0.6), material=mat_madrasa_wall, collection=c_madrasa)
    build_gable_roof("Madrasa_West_BlueRoof", length=32.0, width=8.8, height=2.4, location=(mad_x - 13.0, mad_y, 7.4), axis='Y', overhang=0.5, material=mat_madrasa_blue_tin, collection=c_madrasa)
    
    # Rooftop Solar Panel Arrays on South-Facing Pitch of North Wing
    for sp_i in range(8):
        sp_x = mad_x - 12.0 + sp_i * 3.2
        add_cube(f"Madrasa_Solar_Panel_{sp_i}", (2.8, 1.8, 0.08), (sp_x, mad_y + 10.5, 8.8), material=mat_solar_blue, collection=c_madrasa)

    # Madrasa Courtyard & Colonnade
    add_cube("Madrasa_Courtyard", (22.0, 16.0, 0.1), (mad_x + 3.0, mad_y, 0.65), material=mat_paving, collection=c_madrasa)
    for c_idx in range(7):
        cx = mad_x - 7.0 + c_idx * 3.0
        add_cylinder(f"Madrasa_Colonnade_{c_idx}", radius=0.22, depth=3.2, location=(cx, mad_y - 6.0, 0.65), vertices=8, material=mat_concrete_frame, collection=c_madrasa)

    # Madrasatus Sunnah Entrance Gate Arch facing East directly onto Road 3/B
    add_cube("Madrasa_Gate_Pillar_L", (0.8, 0.8, 4.2), (mad_x + 18.0, mad_y - 3.5, 0), material=mat_madrasa_wall, collection=c_madrasa)
    add_cube("Madrasa_Gate_Pillar_R", (0.8, 0.8, 4.2), (mad_x + 18.0, mad_y + 3.5, 0), material=mat_madrasa_wall, collection=c_madrasa)
    add_cube("Madrasa_Gate_Header", (0.9, 8.2, 0.8), (mad_x + 18.0, mad_y, 4.2), material=mat_madrasa_wall, collection=c_madrasa)

    # 3.3 Swadesh Eidgah & Sports Field (Directly WEST of Madrasa, extending along North of Central Ave)
    # Real 4th Reunion Video Ground Truth (ক্রিকেট খেলার মাঠ):
    # Dimensions: 120m long (East-West) x 32m wide (North-South)
    field_w, field_d = 120.0, 32.0
    field_x, field_y = -125.0, 28.0  # Center: X = -125.0m, Y = +28.0m (Starts from Madrasa west wall at X=-65m to X=-185m)
    add_cube("Madrasa_West_Eidgah_Relief_Field", (field_w, field_d, 0.12), (field_x, field_y, 0.04), material=mat_sports_turf, collection=c_madrasa)
    # White regulation chalk boundary line
    add_cube("Eidgah_Field_Chalk_Line", (field_w - 4.0, field_d - 4.0, 0.02), (field_x, field_y, 0.11), material=mat_white_line, collection=c_madrasa)
    
    # Swadesh Eidgah Mihrab & Boundary Wall on West end
    add_cube("Eidgah_West_Mihrab_Wall", (0.6, 28.0, 2.8), (field_x - field_w / 2 + 0.5, field_y, 0.1), material=mat_stone_white, collection=c_madrasa)
    add_cube("Eidgah_Mihrab_Arch", (1.2, 4.0, 3.8), (field_x - field_w / 2 + 0.6, field_y, 0.1), material=mat_stone_grey, collection=c_madrasa)

    # Regulation 22-Yard Cricket Clay Pitch (Central East-West axis: 20.12m x 3.05m)
    pitch_len, pitch_w = 20.12, 3.05
    add_cube("Swadesh_Cricket_ClayPitch", (pitch_len, pitch_w, 0.14), (field_x, field_y, 0.05), material=mat_pitch_clay, collection=c_madrasa)
    
    # White Bowling Crease and Popping Crease on both ends
    for side, cx in [("East", field_x + 10.06), ("West", field_x - 10.06)]:
        add_cube(f"Cricket_BowlingCrease_{side}", (0.12, 2.64, 0.02), (cx, field_y, 0.15), material=mat_white_line, collection=c_madrasa)
        pop_x = cx - 1.22 if side == "East" else cx + 1.22
        add_cube(f"Cricket_PoppingCrease_{side}", (0.12, 3.66, 0.02), (pop_x, field_y, 0.15), material=mat_white_line, collection=c_madrasa)
        
        # 3 Wooden Stumps with Bails
        for s_idx in [-1, 0, 1]:
            sy = field_y + s_idx * 0.11
            add_cylinder(f"Cricket_Stump_{side}_{s_idx}", 0.035, 0.71, (cx, sy, 0.15 + 0.355), vertices=8, material=mat_wood_stump, collection=c_madrasa)
        add_cube(f"Cricket_Bails_{side}", (0.04, 0.26, 0.02), (cx, field_y, 0.15 + 0.72), material=mat_wood_stump, collection=c_madrasa)

    # Cricket Boundary Rope & Pennant Flags
    add_cube("Cricket_Boundary_Rope_N", (field_w - 10.0, 0.16, 0.12), (field_x, field_y + field_d / 2 - 2.5, 0.1), material=mat_white_line, collection=c_madrasa)
    add_cube("Cricket_Boundary_Rope_S", (field_w - 10.0, 0.16, 0.12), (field_x, field_y - field_d / 2 + 2.5, 0.1), material=mat_white_line, collection=c_madrasa)
    for bi in range(9):
        bx = field_x - 48.0 + bi * 12.0
        add_cylinder(f"Cricket_Flag_Pole_N_{bi}", 0.025, 0.85, (bx, field_y + field_d / 2 - 2.5, 0.1 + 0.425), vertices=6, material=mat_cast_iron, collection=c_madrasa)
        add_cube(f"Cricket_Flag_Pennant_N_{bi}", (0.35, 0.02, 0.22), (bx + 0.18, field_y + field_d / 2 - 2.5, 0.7), material=mat_orange_flag, collection=c_madrasa)
        add_cylinder(f"Cricket_Flag_Pole_S_{bi}", 0.025, 0.85, (bx, field_y - field_d / 2 + 2.5, 0.1 + 0.425), vertices=6, material=mat_cast_iron, collection=c_madrasa)
        add_cube(f"Cricket_Flag_Pennant_S_{bi}", (0.35, 0.02, 0.22), (bx + 0.18, field_y - field_d / 2 + 2.5, 0.7), material=mat_orange_flag, collection=c_madrasa)

    # 4th Reunion Cricket Tournament Digital Scoreboard
    add_cube("Cricket_Scoreboard_Stand_L", (0.3, 0.3, 3.8), (field_x + 35.0, field_y + field_d / 2 - 1.5, 0.1), material=mat_steel_tower, collection=c_madrasa)
    add_cube("Cricket_Scoreboard_Stand_R", (0.3, 0.3, 3.8), (field_x + 41.0, field_y + field_d / 2 - 1.5, 0.1), material=mat_steel_tower, collection=c_madrasa)
    add_cube("Cricket_Scoreboard_Board", (6.5, 0.4, 2.6), (field_x + 38.0, field_y + field_d / 2 - 1.5, 2.6), material=mat_skill_navy, collection=c_madrasa)
    add_cube("Cricket_Scoreboard_Display", (6.1, 0.45, 2.2), (field_x + 38.0, field_y + field_d / 2 - 1.5, 2.6), material=mat_minaret_glow, collection=c_madrasa)

    # Cricket Team Dugouts & Spectator Shade
    add_cube("Cricket_Dugout_Batting", (10.0, 3.2, 2.5), (field_x - 25.0, field_y + field_d / 2 - 1.0, 0.1), material=mat_fence_green, collection=c_madrasa)
    add_cube("Cricket_Dugout_Bowling", (10.0, 3.2, 2.5), (field_x + 10.0, field_y + field_d / 2 - 1.0, 0.1), material=mat_fence_green, collection=c_madrasa)

    # As-Sunnah Relief Operations Structured Tents (East portion of field)
    for ti in range(3):
        tx = field_x - 45.0 + ti * 12.0
        ty = field_y + 8.5
        add_cube(f"Relief_Supply_Tent_{ti}", (8.0, 6.0, 3.0), (tx, ty, 0.1), material=mat_relief_tent, collection=c_madrasa)

    # Perimeter Hedge and Greenery along Central Avenue North Sidewalk
    for hi in range(12):
        hx = -180.0 + hi * 10.0
        add_cube(f"Eidgah_Border_Hedge_{hi}", (9.2, 1.2, 1.2), (hx, road_y + 9.5, 0.1), material=mat_plot_hedge, collection=c_madrasa)

    # =========================================================================
    # PART 4: CHINA FIELD (CHINESE SPORTS CLUB - FOOTBALL & INDOOR GAMES ARENA)
    # Real 4th Reunion Video Ground Truth:
    # 1. Outdoor Turf Football Field (চতুর্থ রিইউনিয়নের ফুটবল খেলার মাঠ)
    # 2. Attached Sunvalley Sports Shed (INDOOR GAMES GROUND)
    # Vertical Axis: X = 0.0m sector road line | Distance: ~127m South (Y = -155.0m)
    # =========================================================================
    print("4. China Field Sports Arena (Football Turf & Indoor Games Shed: X=0m, Y=-155m)...")
    cf_x, cf_y = 0.0, -155.0
    cf_w, cf_d = 115.0, 75.0

    # 4.1 Outdoor Football Pitch Ground (70m x 48m, centered at X=-18m for 5m clearance from Indoor Shed)
    fb_w, fb_d = 70.0, 48.0
    fb_cx, fb_cy = cf_x - 18.0, cf_y  # Shifted West to leave 4.9m clear setback before East Indoor Sports Shed
    add_cube("ChinaField_Turf_Pitch", (fb_w + 6.0, fb_d + 6.0, 0.12), (fb_cx, fb_cy, 0.04), material=mat_sports_turf, collection=c_chinafield)
    
    # Regulation White Football Boundary Lines
    add_cube("ChinaField_Football_ChalkBoundary", (fb_w, fb_d, 0.02), (fb_cx, fb_cy, 0.11), material=mat_white_line, collection=c_chinafield)
    # Halfway Line
    add_cube("ChinaField_HalfwayLine", (0.2, fb_d, 0.02), (fb_cx, fb_cy, 0.115), material=mat_white_line, collection=c_chinafield)
    # Center Circle (Radius 7.0m)
    add_cylinder("ChinaField_CenterCircle", 7.0, 0.02, (fb_cx, fb_cy, 0.115), vertices=32, material=mat_white_line, collection=c_chinafield)
    add_cylinder("ChinaField_CenterCircle_Hollow", 6.8, 0.025, (fb_cx, fb_cy, 0.116), vertices=32, material=mat_sports_turf, collection=c_chinafield)
    add_cylinder("ChinaField_CenterSpot", 0.35, 0.03, (fb_cx, fb_cy, 0.12), vertices=16, material=mat_white_line, collection=c_chinafield)
    
    # Penalty Boxes (14m deep x 26m wide) on West & East ends
    add_cube("ChinaField_PenaltyBox_West", (14.0, 26.0, 0.02), (fb_cx - fb_w / 2 + 7.0, fb_cy, 0.115), material=mat_white_line, collection=c_chinafield)
    add_cube("ChinaField_PenaltyBox_West_Fill", (13.6, 25.6, 0.025), (fb_cx - fb_w / 2 + 7.0, fb_cy, 0.116), material=mat_sports_turf, collection=c_chinafield)
    add_cube("ChinaField_PenaltyBox_East", (14.0, 26.0, 0.02), (fb_cx + fb_w / 2 - 7.0, fb_cy, 0.115), material=mat_white_line, collection=c_chinafield)
    add_cube("ChinaField_PenaltyBox_East_Fill", (13.6, 25.6, 0.025), (fb_cx + fb_w / 2 - 7.0, fb_cy, 0.116), material=mat_sports_turf, collection=c_chinafield)
    
    # 2 Regulation High-Fidelity 3D Football Goalposts (7.32m wide x 2.44m high x 2.10m deep) with authentic white nylon cord net
    build_regulation_football_goal("ChinaField_Goal_West", (fb_cx - fb_w / 2, fb_cy, 0.1), facing="East", collection=c_chinafield, mat_post=mat_goal_white, mat_net=mat_goal_net)
    build_regulation_football_goal("ChinaField_Goal_East", (fb_cx + fb_w / 2, fb_cy, 0.1), facing="West", collection=c_chinafield, mat_post=mat_goal_white, mat_net=mat_goal_net)
        
    # 4 Corner Flags (Orange Pennants)
    for fx_name, fx_val in [("W", fb_cx - fb_w / 2), ("E", fb_cx + fb_w / 2)]:
        for fy_name, fy_val in [("S", fb_cy - fb_d / 2), ("N", fb_cy + fb_d / 2)]:
            add_cylinder(f"Football_CornerPole_{fx_name}_{fy_name}", 0.03, 1.5, (fx_val, fy_val, 0.1 + 0.75), vertices=8, material=mat_cast_iron, collection=c_chinafield)
            add_cube(f"Football_CornerPennant_{fx_name}_{fy_name}", (0.35, 0.02, 0.25), (fx_val + 0.18, fy_val, 0.1 + 1.35), material=mat_orange_flag, collection=c_chinafield)

    # Perimeter Green Mesh Netting Fence around Football Field (as seen in video!)
    fence_h = 5.0
    add_cube("ChinaField_NetFence_West", (0.15, fb_d + 8.0, fence_h), (fb_cx - fb_w / 2 - 3.0, fb_cy, 0.1), material=mat_fence_green, collection=c_chinafield)
    add_cube("ChinaField_NetFence_North", (fb_w + 6.0, 0.15, fence_h), (fb_cx, fb_cy + fb_d / 2 + 3.0, 0.1), material=mat_fence_green, collection=c_chinafield)
    add_cube("ChinaField_NetFence_South", (fb_w + 6.0, 0.15, fence_h), (fb_cx, fb_cy - fb_d / 2 - 3.0, 0.1), material=mat_fence_green, collection=c_chinafield)

    # 4 Corner Stadium Floodlight Towers
    c_corners = [
        ("NW", fb_cx - fb_w / 2 - 4.5, fb_cy + fb_d / 2 + 4.5),
        ("NE", fb_cx + fb_w / 2 + 2.5, fb_cy + fb_d / 2 + 4.5),
        ("SW", fb_cx - fb_w / 2 - 4.5, fb_cy - fb_d / 2 - 4.5),
        ("SE", fb_cx + fb_w / 2 + 2.5, fb_cy - fb_d / 2 - 4.5),
    ]
    for c_name, tx, ty in c_corners:
        build_stadium_floodlight_tower(f"ChinaField_Tower_{c_name}", (tx, ty, 0.1), height=22.0, collection=c_chinafield, steel_mat=mat_steel_tower, light_mat=mat_floodlight_led)

    # Team Dugouts on North side facing the field
    add_cube("ChinaField_Dugout_West", (12.0, 3.0, 2.4), (fb_cx - 16.0, fb_cy + fb_d / 2 + 2.2, 0.1), material=mat_fence_green, collection=c_chinafield)
    add_cube("ChinaField_Dugout_East", (12.0, 3.0, 2.4), (fb_cx + 16.0, fb_cy + fb_d / 2 + 2.2, 0.1), material=mat_fence_green, collection=c_chinafield)

    # North Main Entrance Gate Arch facing Central Avenue
    add_cube("ChinaField_Gate_Pillar_L", (1.0, 1.0, 4.5), (cf_x - 4.5, cf_y + cf_d / 2, 0), material=mat_stone_white, collection=c_chinafield)
    add_cube("ChinaField_Gate_Pillar_R", (1.0, 1.0, 4.5), (cf_x + 4.5, cf_y + cf_d / 2, 0), material=mat_stone_white, collection=c_chinafield)
    add_cube("ChinaField_Gate_Header", (10.2, 1.1, 1.0), (cf_x, cf_y + cf_d / 2, 4.5), material=mat_stone_white, collection=c_chinafield)

    # 4.2 INDOOR GAMES GROUND (Sunvalley Sports Club Covered Shed)
    # Exactly matching video frame_005.png and frame_007.png:
    # Located immediately East of the football field, green/cyan corrugated gabled roof!
    shed_w, shed_d, shed_h = 24.0, 46.0, 7.8
    shed_cx, shed_cy = cf_x + 36.0, cf_y
    
    # Sports Pavilion Flooring (Smooth Polyurethane Court)
    add_cube("IndoorGames_Floor", (shed_w, shed_d, 0.15), (shed_cx, shed_cy, 0.05), material=mat_indoor_floor, collection=c_chinafield)
    
    # Open Steel Frame Columns
    for col_x in [shed_cx - shed_w / 2 + 0.4, shed_cx + shed_w / 2 - 0.4]:
        for col_i in range(5):
            col_y = shed_cy - shed_d / 2 + 2.0 + col_i * 10.5
            add_cube(f"Indoor_SteelColumn_{int(col_x)}_{col_i}", (0.5, 0.5, shed_h), (col_x, col_y, 0.1), material=mat_steel_tower, collection=c_chinafield)
            
    # Distinctive Green/Cyan Gabled Roof (as seen in video!)
    add_cube("Indoor_Corrugated_Roof", (shed_w + 2.0, shed_d + 1.5, 1.4), (shed_cx, shed_cy, shed_h + 0.7), material=mat_shed_green_roof, collection=c_chinafield)
    
    # Front Fascia Signboard: "SUNVALLEY SPORTS CLUB - INDOOR GAMES GROUND"
    add_cube("Indoor_Sign_Backing", (0.3, 20.0, 1.4), (shed_cx - shed_w / 2 - 0.2, shed_cy, shed_h - 0.2), material=mat_skill_white, collection=c_chinafield)
    add_cube("Indoor_Sign_TealBand", (0.35, 18.0, 1.0), (shed_cx - shed_w / 2 - 0.25, shed_cy, shed_h - 0.2), material=mat_skill_teal, collection=c_chinafield)

    # Table Tennis Tables (2x) inside Shed
    for tt_idx, tt_y in [(1, shed_cy - 12.0), (2, shed_cy + 12.0)]:
        tt_x = shed_cx - 4.5
        add_cube(f"TT_Table_{tt_idx}_Surface", (1.52, 2.74, 0.06), (tt_x, tt_y, 0.76), material=mat_tt_blue, collection=c_chinafield)
        add_cube(f"TT_Table_{tt_idx}_Line_L", (0.04, 2.74, 0.07), (tt_x - 0.74, tt_y, 0.765), material=mat_white_line, collection=c_chinafield)
        add_cube(f"TT_Table_{tt_idx}_Line_R", (0.04, 2.74, 0.07), (tt_x + 0.74, tt_y, 0.765), material=mat_white_line, collection=c_chinafield)
        add_cube(f"TT_Table_{tt_idx}_Line_C", (0.03, 2.74, 0.07), (tt_x, tt_y, 0.765), material=mat_white_line, collection=c_chinafield)
        add_cube(f"TT_Table_{tt_idx}_Net", (1.68, 0.04, 0.16), (tt_x, tt_y, 0.86), material=mat_tt_net, collection=c_chinafield)
        add_cube(f"TT_Table_{tt_idx}_Legs", (1.3, 2.2, 0.72), (tt_x, tt_y, 0.1), material=mat_cast_iron, collection=c_chinafield)

    # Carrom Boards (2x) with dark border and seating
    for cr_idx, cr_y in [(1, shed_cy - 5.0), (2, shed_cy + 5.0)]:
        cr_x = shed_cx + 5.0
        add_cube(f"Carrom_{cr_idx}_Stand", (0.9, 0.9, 0.65), (cr_x, cr_y, 0.1), material=mat_cast_iron, collection=c_chinafield)
        add_cube(f"Carrom_{cr_idx}_Border", (1.05, 1.05, 0.08), (cr_x, cr_y, 0.70), material=mat_carrom_border, collection=c_chinafield)
        add_cube(f"Carrom_{cr_idx}_Playfield", (0.85, 0.85, 0.085), (cr_x, cr_y, 0.705), material=mat_carrom_wood, collection=c_chinafield)
        for st_x, st_y in [(cr_x - 0.7, cr_y), (cr_x + 0.7, cr_y), (cr_x, cr_y - 0.7), (cr_x, cr_y + 0.7)]:
            add_cube(f"Carrom_{cr_idx}_Stool_{int(st_x*10)}_{int(st_y*10)}", (0.35, 0.35, 0.45), (st_x, st_y, 0.1), material=mat_bench_wood, collection=c_chinafield)

    # Badminton Court Lines (Center of Shed)
    add_cube("Indoor_Badminton_Court", (6.1, 13.4, 0.02), (shed_cx, shed_cy, 0.16), material=mat_white_line, collection=c_chinafield)
    add_cube("Indoor_Badminton_Fill", (5.9, 13.2, 0.025), (shed_cx, shed_cy, 0.165), material=mat_indoor_floor, collection=c_chinafield)
    add_cube("Indoor_Badminton_Net", (6.5, 0.06, 0.76), (shed_cx, shed_cy, 0.16 + 1.15), material=mat_tt_net, collection=c_chinafield)
    add_cylinder("Indoor_Badminton_Post_L", 0.04, 1.55, (shed_cx - 3.2, shed_cy, 0.16 + 0.775), vertices=8, material=mat_steel_tower, collection=c_chinafield)
    add_cylinder("Indoor_Badminton_Post_R", 0.04, 1.55, (shed_cx + 3.2, shed_cy, 0.16 + 0.775), vertices=8, material=mat_steel_tower, collection=c_chinafield)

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
        Vector((95.0, road_y + 8.0, 0.15)),
        Vector((101.0, 16.0, 0.15)),
        Vector((109.0, 24.0, 0.15)),
        Vector((121.0, 26.0, 0.15)),
        Vector((133.0, 20.0, 0.15)),
        Vector((141.0, 10.0, 0.15)),
        Vector((145.0, -4.0, 0.15)),
        Vector((141.0, -18.0, 0.15)),
        Vector((131.0, -26.0, 0.15)),
        Vector((119.0, -28.0, 0.15)),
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
        (97.0, 24.0, 1.1),
        (107.0, 32.0, 1.15),
        (123.0, 34.0, 1.2),
        (139.0, 28.0, 1.1),
        (151.0, 14.0, 1.25),
        (153.0, -6.0, 1.05),
        (147.0, -22.0, 1.15),
    ]
    for idx, (tx, ty, ts) in enumerate(tree_locs):
        build_stylized_tree(f"Promenade_Tree_{idx}", (tx, ty, 0.1), scale=ts, collection=c_festival, trunk_mat=mat_tree_bark, foliage_mats=mat_tree_leaves)

    # 5.3 Event Vendor Booths along Promenade
    b1 = build_event_tent_booth("Booth_Registration", (105.0, 12.0, 0.18), (0.08, 0.16, 0.38, 1.0), style='pitched', collection=c_festival)
    b1.rotation_euler = Euler((0, 0, math.radians(-45)), 'XYZ')
    
    b2 = build_event_tent_booth("Booth_Batch04", (113.0, 18.0, 0.18), (0.12, 0.28, 0.65, 1.0), style='slanted', collection=c_festival)
    b2.rotation_euler = Euler((0, 0, math.radians(-30)), 'XYZ')
    
    b3 = build_event_tent_booth("Booth_Souvenirs", (123.0, 18.0, 0.18), (0.92, 0.88, 0.78, 1.0), style='slanted', collection=c_festival)
    b3.rotation_euler = Euler((0, 0, math.radians(0)), 'XYZ')
    
    b4 = build_event_tent_booth("Booth_Yearbook", (133.0, 12.0, 0.18), (0.28, 0.40, 0.55, 1.0), style='pitched', collection=c_festival)
    b4.rotation_euler = Euler((0, 0, math.radians(35)), 'XYZ')

    # Dedicated Restroom (WC) Pavilion
    build_restroom_wc("Restroom_Promenade_WC", (107.0, -10.0, 0.18), collection=c_festival)

    # Vintage Retro Food Trucks along Path
    t1 = build_vintage_food_truck("Truck_KacchiExpress", (137.0, 2.0, 0.18), (0.55, 0.82, 0.72, 1.0), roof_color=(0.96, 0.96, 0.92, 1.0), style='rounded', collection=c_festival)
    t1.rotation_euler = Euler((0, 0, math.radians(110)), 'XYZ')
    
    t2 = build_vintage_food_truck("Truck_TraditionalChai", (137.0, -12.0, 0.18), (0.48, 0.75, 0.92, 1.0), roof_color=(0.98, 0.98, 0.98, 1.0), style='rounded', collection=c_festival)
    t2.rotation_euler = Euler((0, 0, math.radians(98)), 'XYZ')

    # Promenade Lampposts
    build_lamppost("Promenade_Lamp_Foreground", (103.0, 6.0, 0.15), collection=c_festival)
    build_lamppost("Promenade_Lamp_Mid", (123.0, 12.0, 0.15), collection=c_festival)
    build_lamppost("Promenade_Lamp_Far", (131.0, -6.0, 0.15), collection=c_festival)

    # 5.9 Reunion Main Concert Stage
    stage_x, stage_y = 125.0, -42.0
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

    # 5.11 Course / Batch Networking Pavilion: "কোর্স ভিত্তিক আড্ডা দেওয়ার স্থান"
    # Exactly matching video frame_018.png!
    print("5.11 Course/Batch Networking Pavilion (কোর্স ভিত্তিক আড্ডা দেওয়ার স্থান)...")
    bh_x, bh_y = 100.0, 10.0
    add_cube("BatchHangout_Plaza_Deck", (32.0, 24.0, 0.15), (bh_x, bh_y, 0.08), material=mat_paving, collection=c_festival)
    
    # 4 Festive Color-Coded Canopies for Different Batches (Batch 1, 2, 3, 4...)
    batch_canopy_colors = [
        (0.08, 0.45, 0.25, 1.0), # Emerald Green
        (0.12, 0.28, 0.65, 1.0), # Royal Blue
        (0.68, 0.15, 0.22, 1.0), # Burgundy Red
        (0.85, 0.55, 0.10, 1.0), # Saffron Amber
    ]
    for bi, bc_color in enumerate(batch_canopy_colors):
        b_mat = create_pbr_material(f"Batch_Canopy_{bi}", bc_color, roughness=0.35)
        bx = bh_x - 9.0 + (bi % 2) * 18.0
        by = bh_y - 6.0 + (bi // 2) * 12.0
        build_event_tent_booth(f"Batch_Canopy_Pavilion_{bi}", (bx, by, 0.15), bc_color, style='pitched', collection=c_festival)
        # Circular Umbrella Picnic Table
        add_cylinder(f"Batch_Table_{bi}", 1.1, 0.75, (bx, by, 0.15 + 0.375), vertices=16, material=mat_bench_wood, collection=c_festival)
        add_cylinder(f"Batch_Umbrella_Pole_{bi}", 0.04, 2.6, (bx, by, 0.15 + 1.3), vertices=8, material=mat_cast_iron, collection=c_festival)
        add_cylinder(f"Batch_Umbrella_Top_{bi}", 1.8, 0.4, (bx, by, 0.15 + 2.5), vertices=16, material=b_mat, collection=c_festival)

    # Overhead Welcome Arch for Course Hangout
    add_cube("BatchHangout_Sign_Arch", (12.0, 0.4, 1.4), (bh_x, bh_y - 12.5, 4.2), material=mat_banner_green, collection=c_festival)
    add_cube("BatchHangout_Sign_Pillar_L", (0.5, 0.5, 4.2), (bh_x - 5.8, bh_y - 12.5, 0.1), material=mat_portal_stone, collection=c_festival)
    add_cube("BatchHangout_Sign_Pillar_R", (0.5, 0.5, 4.2), (bh_x + 5.8, bh_y - 12.5, 0.1), material=mat_portal_stone, collection=c_festival)
    build_festoon_garland("Festoon_BatchHangout", Vector((bh_x - 14.0, bh_y, 0.15)), Vector((bh_x + 14.0, bh_y, 0.15)), num_bulbs=7, collection=c_festival, bulb_mat=mat_festoon_bulb, wire_mat=mat_festoon_post)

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

    # 8.1 West Central Avenue Grand Entrance Portal & Security Checkpost (Outer Entrance at X = -205m: exactly 260m from Mosque)
    build_grand_entrance_portal(
        "Sunvalley_BlockC_WestPortal",
        location=Vector((-205.0, road_y, 0)),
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
    # Exact Coordinates: 23.787916° N, 90.441966° E | West of Block-C Grand Entrance Gate
    # =========================================================================
    print("8.8 As-Sunnah Skill Development Institute (Block-D Campus) & Western Shadhinata Sharani Road 10...")

    # Extended Shadhinata Sharani (Road 10, Block-D) heading West towards Satarkul Road
    # Continuing from Central Avenue West Gate (X = -190.0m / -210.0m) westward to X = -360.0m
    w_road_len = 150.0
    w_road_mid_x = -285.0  # (-210.0 + -360.0) / 2.0
    add_cube("ShadhinataSharani_Asphalt", (w_road_len, 12.2, 0.16), (w_road_mid_x, road_y, 0.05), material=mat_asphalt, collection=c_skill_institute)

    # North curb & sidewalk
    add_cube("ShadhinataSharani_Curb_N", (w_road_len, 0.35, 0.28), (w_road_mid_x, road_y + 6.1, 0.15), material=mat_curb, collection=c_skill_institute)
    add_cube("ShadhinataSharani_Sidewalk_N", (w_road_len, 2.6, 0.22), (w_road_mid_x, road_y + 7.4, 0.10), material=mat_paving, collection=c_skill_institute)

    # South curb split for Skill Institute entrance driveway (Driveway centered at X = -310.0m, width 12.0m -> X: -316 to -304)
    # South segment 1 (from -210 to -304, len 94m, mid -257.0)
    add_cube("ShadhinataSharani_Curb_S1", (94.0, 0.35, 0.28), (-257.0, road_y - 6.1, 0.15), material=mat_curb, collection=c_skill_institute)
    add_cube("ShadhinataSharani_Sidewalk_S1", (94.0, 2.6, 0.22), (-257.0, road_y - 7.4, 0.10), material=mat_paving, collection=c_skill_institute)
    # South segment 2 (from -316 to -360, len 44m, mid -338.0)
    add_cube("ShadhinataSharani_Curb_S2", (44.0, 0.35, 0.28), (-338.0, road_y - 6.1, 0.15), material=mat_curb, collection=c_skill_institute)
    add_cube("ShadhinataSharani_Sidewalk_S2", (44.0, 2.6, 0.22), (-338.0, road_y - 7.4, 0.10), material=mat_paving, collection=c_skill_institute)

    # Entrance Driveway connecting Shadhinata Sharani to Skill Institute Plinth (from Y = -6.1m to Y = -25.0m, length 19m)
    add_cube("ShadhinataSharani_Institute_Driveway", (12.0, 19.0, 0.16), (-310.0, -15.5, 0.05), material=mat_asphalt, collection=c_skill_institute)

    # Dashed center white lines
    for di in range(14):
        cx = -215.0 - di * 10.0
        add_cube(f"ShadhinataSharani_Dash_{di}", (4.5, 0.22, 0.02), (cx, road_y, 0.22), material=mat_white_line, collection=c_skill_institute)

    # Modern Streetlights along Shadhinata Sharani
    for sli, slx in enumerate([-230.0, -265.0, -300.0, -335.0]):
        build_modern_streetlight(f"Streetlight_Shadhinata_{sli}", location=Vector((slx, road_y + 8.2, 0.1)), rotation_z=0, collection=c_skill_institute, steel_mat=mat_streetlight_steel, light_mat=mat_streetlight_led)

    # Build As-Sunnah Skill Development Institute Campus Complex (True Block-D Position: X = -310.0m, Y = -60.0m)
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
    build_assunnah_skill_institute("AsSunnah_Skill_Institute_BlockD", location=Vector((-310.0, -60.0, 0)), collection=c_skill_institute, mats=skill_mats)

    # =========================================================================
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
        'bus_white': mat_bus_white,
        'bus_glass': mat_bus_glass,
        'bus_black_trim': mat_bus_black_trim,
        'bus_chrome': mat_bus_chrome,
        'bus_headlight': mat_bus_headlight,
        'bus_taillight': mat_bus_taillight,
        'bus_amber': mat_bus_amber,
        'bus_plate': mat_bus_plate_green,
        'bus_logo': mat_bus_logo_teal,
        'bus_tire': mat_bus_tire,
        'bus_rim': mat_bus_rim,
        'bus_depot_gravel': mat_bus_depot_gravel,
        'visor_blue': mat_visor_blue,
        'visor_amber': mat_visor_amber,
        'visor_green': mat_visor_green,
        'visor_purple': mat_visor_purple,
        'visor_teal': mat_visor_teal,
    }

    # 9.1 Central High-Rise Tower (True Satellite Position: West of Mosque along Central Ave, Straight Aligned 0 deg)
    print("  - Central High-Rise Tower (X=-85m, Y=-38m, Straight Aligned 0 deg)...")
    build_central_angled_tower("Central_Angled_Tower", (-85.0, -38.0, 0), rotation_deg=0.0, collection=c_satellite_landmarks, mats=sat_mats)

    # 9.1b As-Sunnah Madrasa Bus Fleet (5 Student Minibuses centered in open yard at X=-38m + Option-1 3D Signboard)
    print("  - As-Sunnah Madrasa Bus Fleet & Signboard (X=-38m, Y=-28m, Centered in Yard)...")
    build_as_sunnah_bus_depot((-38.0, -28.0, 0), collection=c_satellite_landmarks, mats=sat_mats)

    # 9.2 GOLPHAGRIHO Pavilion & Putting Green (True Satellite Position: West of Tower, opposite Swadesh Eidgah)
    print("  - GOLPHAGRIHO Pavilion (X=-160m, Y=-45m)...")
    build_golphagriho("Golphagriho_Pavilion", (-160.0, -45.0, 0), collection=c_satellite_landmarks, mats=sat_mats)

    # 9.3 Prime Tower Residential Construction (Safely set back north of South Avenue: Y = -95m, Z in Three.js = +95m)
    print("  - Prime Tower (X=-160m, Y=-95m)...")
    build_prime_tower("Prime_Tower", (-160.0, -95.0, 0), collection=c_satellite_landmarks, mats=sat_mats)

    # 9.4 South Avenue Road Grid & West Connector Sector Road
    print("  - South Avenue Grid (Y=-120m) & West Connector (X=-210m)...")
    build_south_avenue_grid("South_Avenue", collection=c_satellite_landmarks, mats=sat_mats)

    # 9.5 As-Sunnah Central Kitchen & Catering Compound (South tier west of Chinese Sports Club)
    print("  - As-Sunnah Kitchen (X=-120m, Y=-165m)...")
    build_as_sunnah_kitchen("As_Sunnah_Kitchen", (-120.0, -165.0, 0), collection=c_satellite_landmarks, mats=sat_mats)

    # 9.6 Rehana Pravin Plot (South-west demarcated plot)
    print("  - Rehana Pravin Plot (X=-175m, Y=-165m)...")
    build_rehana_pravin_plot("Rehana_Pravin_Plot", (-175.0, -165.0, 0), collection=c_satellite_landmarks, mats=sat_mats)

    # 9.7 Additional Demarcated Housing Plots matching Satellite Grid
    build_housing_plot_boundary("Plot_BlockC_Mid_1", origin=(-55.0, -75.0), size=(22.0, 28.0), collection=c_satellite_landmarks, pillar_mat=mat_pillar_white, hedge_mat=mat_plot_hedge)
    build_housing_plot_boundary("Plot_BlockC_Mid_2", origin=(10.0, -75.0), size=(24.0, 28.0), collection=c_satellite_landmarks, pillar_mat=mat_pillar_white, hedge_mat=mat_plot_hedge)
    build_housing_plot_boundary("Plot_BlockC_East_1", origin=(95.0, -75.0), size=(32.0, 28.0), collection=c_satellite_landmarks, pillar_mat=mat_pillar_white, hedge_mat=mat_plot_hedge)

    # =========================================================================
    # PART 10: STUDIO LIGHTING & OPTIMIZED MULTI-ANGLE CAMERAS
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
    cam2.location = Vector((55.0, 10.0, 22.0))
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
    cam5.location = Vector((-140.0, -22.0, 18.0))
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
    cam7.location = Vector((-265.0, -15.0, 36.0))
    cam7.rotation_euler = Euler((math.radians(65.0), 0.0, math.radians(45.0)), 'XYZ')

    # Camera 8: Satellite Top-Down Ground Truth Alignment Verification (Orthographic / Nadir)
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
    cam9.location = Vector((-85.0, 10.0, 26.0))
    cam9.rotation_euler = Euler((math.radians(65.0), 0.0, math.radians(180.0)), 'XYZ')

    # Camera 10: South Avenue, As-Sunnah Kitchen & Chinese Sports Club Showcase
    cam_data10 = bpy.data.cameras.new("Cam_South_Avenue_Kitchen_Data")
    cam_data10.lens = 28.0
    cam_data10.clip_start = 0.5
    cam_data10.clip_end = 900.0
    cam10 = bpy.data.objects.new("Cam_South_Avenue_Kitchen", cam_data10)
    c_lighting.objects.link(cam10)
    cam10.location = Vector((-75.0, -210.0, 45.0))
    cam10.rotation_euler = Euler((math.radians(65.0), 0.0, math.radians(10.0)), 'XYZ')
# =========================================================================
    # PART 10: RENDER & EXPORT SETTINGS
    # =========================================================================
    print("10. Configuring Cycles GPU & Saving Files...")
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
        print("GPU note:", e)
        
    scene.cycles.samples = 24
    scene.cycles.use_denoising = True
    
    os.makedirs("models", exist_ok=True)
    os.makedirs("renders", exist_ok=True)
    
    # Save clean master .blend
    blend_path = os.path.abspath("models/reunion_event_venue_master.blend")
    bpy.ops.wm.save_as_mainfile(filepath=blend_path)
    print(f"Saved master .blend: {blend_path}")
    
    # Export production GLB (without clumsy 3D billboard text meshes!)
    glb_path = os.path.abspath("models/reunion_event_venue_master.glb")
    bpy.ops.export_scene.gltf(
        filepath=glb_path,
        export_format='GLB',
        use_selection=False,
        export_apply=True,
        export_materials='EXPORT',
        export_lights=False
    )
    print(f"Exported master .glb: {glb_path}")
    import shutil
    web_glb_path = os.path.abspath("web/models/reunion_event_venue_master.glb")
    shutil.copyfile(glb_path, web_glb_path)
    print(f"Synchronized master .glb to web: {web_glb_path}")
    pub_glb_path = os.path.abspath("web/public/models/reunion_event_venue_master.glb")
    if os.path.exists(os.path.dirname(pub_glb_path)):
        shutil.copyfile(glb_path, pub_glb_path)
        print(f"Synchronized master .glb to public: {pub_glb_path}")

    if os.environ.get('SKIP_CYCLES_RENDERS'):
        print("\n>>> MASTER PRODUCTION GLB EXPORTED (Skipping Cycles renders as requested) <<<")
        return

    # Render 1: Complete Venue Master Overview
    print("\nRendering 1/4: Venue Master Overview...")
    scene.camera = cam1
    scene.render.filepath = os.path.abspath("renders/reunion_venue_master_overview.png")
    bpy.ops.render.render(write_still=True)
    print("Rendered: renders/reunion_venue_master_overview.png")

    # Render 2: As-Sunnah Mosque Architectural Facade
    print("\nRendering 2/4: As-Sunnah Mosque Architectural...")
    scene.camera = cam2
    scene.render.filepath = os.path.abspath("renders/as_sunnah_mosque_architectural.png")
    bpy.ops.render.render(write_still=True)
    print("Rendered: renders/as_sunnah_mosque_architectural.png")

    # Render 3: Road 3/B Ground Truth Corridor (Mosque to Madrasatus Sunnah 33m walk)
    print("\nRendering 3/4: Road 3/B Madrasa Ground Truth Corridor...")
    scene.camera = cam3
    scene.render.filepath = os.path.abspath("renders/road3b_madrasa_corridor_showcase.png")
    bpy.ops.render.render(write_still=True)
    print("Rendered: renders/road3b_madrasa_corridor_showcase.png")

    # Render 4: China Field Sports Arena & Kashful Fields
    print("\nRendering 4/6: China Field & Kashful Fields...")
    scene.camera = cam4
    scene.render.filepath = os.path.abspath("renders/china_field_and_kashful.png")
    bpy.ops.render.render(write_still=True)
    print("Rendered: renders/china_field_and_kashful.png")

    # Render 5: West Entrance Portal & Security Checkpost
    print("\nRendering 5/6: West Central Avenue Grand Portal...")
    scene.camera = cam5
    scene.render.filepath = os.path.abspath("renders/west_entrance_portal_showcase.png")
    bpy.ops.render.render(write_still=True)
    print("Rendered: renders/west_entrance_portal_showcase.png")

    # Render 6: Sunvalley Eastern Lake Waterfront Promenade
    print("\nRendering 6/7: Sunvalley Eastern Lake Waterfront Promenade...")
    scene.camera = cam6
    scene.render.filepath = os.path.abspath("renders/sunvalley_lake_waterfront_showcase.png")
    bpy.ops.render.render(write_still=True)
    print("Rendered: renders/sunvalley_lake_waterfront_showcase.png")

    # Render 7: As-Sunnah Skill Development Institute (Block-D Campus)
    print("\nRendering 7/7: As-Sunnah Skill Development Institute...")
    scene.camera = cam7
    scene.render.filepath = os.path.abspath("renders/as_sunnah_skill_institute_showcase.png")
    bpy.ops.render.render(write_still=True)
    print("Rendered: renders/as_sunnah_skill_institute_showcase.png")

    
    # Render 8: Satellite Top-Down Ground Truth Alignment
    print("\nRendering 8/10: Satellite Top-Down Ground Truth Alignment...")
    scene.camera = cam8
    scene.render.filepath = os.path.abspath("renders/satellite_ground_truth_topdown_alignment.png")
    bpy.ops.render.render(write_still=True)
    print("Rendered: renders/satellite_ground_truth_topdown_alignment.png")

    # Render 9: Central Angled Tower, Golphagriho & Prime Tower Middle Tier
    print("\nRendering 9/10: Central Angled Tower & Middle Tier...")
    scene.camera = cam9
    scene.render.filepath = os.path.abspath("renders/central_tower_and_middle_tier.png")
    bpy.ops.render.render(write_still=True)
    print("Rendered: renders/central_tower_and_middle_tier.png")

    # Render 10: South Avenue, As-Sunnah Kitchen & Chinese Sports Club
    print("\nRendering 10/10: South Avenue & As-Sunnah Kitchen...")
    scene.camera = cam10
    scene.render.filepath = os.path.abspath("renders/south_avenue_and_kitchen.png")
    bpy.ops.render.render(write_still=True)
    print("Rendered: renders/south_avenue_and_kitchen.png")

    print("\n>>> MASTER PRODUCTION 3D SCENE & RENDERS GENERATED SUCCESSFULLY! <<<")

if __name__ == "__main__":
    generate_master_production_scene()
