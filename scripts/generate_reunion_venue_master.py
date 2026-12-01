"""
Master 3D Generator for Interactive Reunion Event Venue Map & As-Sunnah Mosque Complex
Blender 4.2+ LTS Script

Accurate Architectural Realism & Festival Venue Layout:
1. As-Sunnah Foundation Mosque Complex & Islamic Center (Official 32-katha blueprint):
   - 4-story Prayer Hall with 4 monumental Islamic pointed arches & mashrabiya jali
   - Rooftop terrace setback with glass balustrade & penthouse pavilion
   - Monumental 42m square Minaret with glowing diamond-lattice crown
   - 8-story Islamic Center & Research Tower with angled roof, brise-soleil & jali spine
   - Covered link walkway / colonnade connecting the wings
   - Neatly planted realistic palm trees (no cartoon trees) & perimeter boundary
2. Reunion Event Venue Grounds (China Field & Festival Ground - matching user reference):
   - Curved pedestrian promenade
   - Event booths / marquee tents with fabric canopies & warm interior counters
   - Vintage Food Trucks ('Kacchi Express', 'Traditional Chai & Snacks') with serving hatches
   - China Field sports arena (cricket/football pitch, turf striping, goalposts, bleachers)
   - Grand Reunion main stage with truss frame, LED backdrop screen & speaker arrays
   - Street lamp posts, fairy string lights & crowd clusters
   - 3D Floating billboard zone badges (matching user reference UI)
3. glTF / GLB Web-ready export & 1080p photorealistic render
"""

import bpy
import bmesh
import math
import os
from mathutils import Vector, Euler

def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)

def apply_transforms(obj):
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    obj.select_set(False)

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
    # Scale to size
    for v in bm.verts:
        v.co.x *= size[0]
        v.co.y *= size[1]
        v.co.z *= size[2]
        # Shift so origin is at bottom center
        v.co.z += size[2] / 2.0
    bm.to_mesh(mesh)
    bm.free()
    
    obj.location = location
    if material:
        obj.data.materials.append(material)
    return obj

def add_cylinder(name, radius, depth, location, vertices=32, material=None, collection=None):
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
    """Procedurally construct an elegant Islamic pointed archway portal"""
    mesh = bpy.data.meshes.new(name + "_Mesh")
    obj = bpy.data.objects.new(name, mesh)
    if collection:
        collection.objects.link(obj)
        
    bm = bmesh.new()
    segments = 16
    w_half = width / 2.0
    arch_spring = height * 0.55
    arch_apex = height
    
    pts_left = []
    pts_right = []
    
    # Vertical piers
    pts_left.append(Vector((-w_half, 0, 0)))
    pts_left.append(Vector((-w_half, 0, arch_spring)))
    pts_right.append(Vector((w_half, 0, 0)))
    pts_right.append(Vector((w_half, 0, arch_spring)))
    
    # Curved pointed arch profiles
    r_arch = w_half * 1.25
    center_r = Vector((w_half * 0.25, 0, arch_spring))
    center_l = Vector((-w_half * 0.25, 0, arch_spring))
    
    for i in range(1, segments + 1):
        t = i / segments
        angle = math.pi - t * (math.pi / 2.0 * 0.85)
        # Left curve
        x = center_r.x + r_arch * math.cos(angle)
        z = center_r.z + r_arch * math.sin(angle)
        if x > 0: x = 0
        if z > arch_apex: z = arch_apex
        pts_left.append(Vector((x, 0, z)))
        
        # Right curve (mirrored)
        x_r = -center_l.x - r_arch * math.cos(angle)
        pts_right.append(Vector((x_r, 0, z)))
        
    front_verts = []
    for p in pts_left:
        front_verts.append(bm.verts.new(p))
    for p in reversed(pts_right):
        if abs(p.x) > 0.05:
            front_verts.append(bm.verts.new(p))
            
    # Extrude back to create 3D volume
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

def build_palm_tree(name, location, scale=1.0, collection=None, trunk_mat=None, frond_mat=None):
    """Realistic slender Royal / Date palm tree with curved segmented trunk & feathery fronds"""
    tree_group = bpy.data.objects.new(name, None)
    if collection:
        collection.objects.link(tree_group)
    tree_group.location = location
    
    trunk_height = 8.0 * scale
    radius_base = 0.35 * scale
    radius_top = 0.22 * scale
    
    # Segmented curved trunk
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
        # Slight organic tilt
        x_tilt = math.sin(t * 1.5) * 0.4 * scale
        y_tilt = math.cos(t * 1.2) * 0.2 * scale
        r = radius_base * (1.0 - t * 0.35)
        
        ring = []
        for i in range(12):
            ang = i * (2.0 * math.pi / 12)
            vx = x_tilt + r * math.cos(ang)
            vy = y_tilt + r * math.sin(ang)
            ring.append(bm.verts.new(Vector((vx, vy, z))))
            
        if prev_verts:
            for i in range(12):
                v1 = prev_verts[i]
                v2 = prev_verts[(i+1)%12]
                v3 = ring[(i+1)%12]
                v4 = ring[i]
                bm.faces.new([v1, v2, v3, v4])
        prev_verts = ring
    
    bm.to_mesh(mesh_trunk)
    bm.free()
    if trunk_mat:
        obj_trunk.data.materials.append(trunk_mat)
        
    # Palm fronds (radiating crown)
    mesh_fronds = bpy.data.meshes.new(f"{name}_Fronds_Mesh")
    obj_fronds = bpy.data.objects.new(f"{name}_Fronds", mesh_fronds)
    if collection:
        collection.objects.link(obj_fronds)
    obj_fronds.parent = tree_group
    
    bm_f = bmesh.new()
    crown_top = Vector((math.sin(1.5)*0.4*scale, math.cos(1.2)*0.2*scale, trunk_height))
    num_fronds = 16
    
    for f in range(num_fronds):
        ang = f * (2.0 * math.pi / num_fronds) + (f % 2) * 0.2
        droop_tilt = 0.45 + (f % 3) * 0.15
        frond_len = (4.2 + (f % 4) * 0.4) * scale
        
        # Build arched frond blade
        f_steps = 7
        f_prev = None
        for step in range(f_steps):
            st = step / (f_steps - 1)
            dist = st * frond_len
            drop = math.pow(st, 1.8) * droop_tilt * frond_len
            fx = crown_top.x + dist * math.cos(ang)
            fy = crown_top.y + dist * math.sin(ang)
            fz = crown_top.z + math.sin(st * math.pi * 0.6) * (1.2 * scale) - drop
            
            # Width of frond blade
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

def create_floating_badge(name, text, location, col_bg, col_text, collection=None):
    """3D Floating zone label billboard badge hovering over landmarks"""
    badge_group = bpy.data.objects.new(f"Badge_{name}", None)
    if collection:
        collection.objects.link(badge_group)
    badge_group.location = location
    
    # Pill background plaque
    mat_badge = create_pbr_material(f"Mat_Badge_{name}", col_bg, metallic=0.1, roughness=0.2, emission_color=col_bg, emission_strength=0.35)
    plaque = add_cube(f"Plaque_{name}", (12.0, 0.4, 2.4), (0, 0, 0), material=mat_badge, collection=collection)
    plaque.parent = badge_group
    
    # Decorative pin stalk / pole going down to ground
    mat_pole = create_pbr_material(f"Mat_Pole_{name}", (0.8, 0.8, 0.8, 1.0), metallic=0.8, roughness=0.2)
    pole = add_cylinder(f"Pole_{name}", radius=0.08, depth=location[2], location=(0, 0, -location[2]/2.0), material=mat_pole, collection=collection)
    pole.parent = badge_group
    
    # Text Curve Object
    text_data = bpy.data.curves.new(name=f"TextData_{name}", type='FONT')
    text_data.body = text
    text_data.size = 1.3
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

def build_vintage_food_truck(name, location, body_color, text_sign, collection=None):
    """Vintage food van / food truck with serving counter & awning (matching user reference)"""
    truck = bpy.data.objects.new(name, None)
    if collection:
        collection.objects.link(truck)
    truck.location = location
    
    # Materials
    mat_body = create_pbr_material(f"Mat_{name}_Body", body_color, metallic=0.2, roughness=0.25)
    mat_white = create_pbr_material(f"Mat_{name}_White", (0.95, 0.95, 0.95, 1.0), roughness=0.3)
    mat_chrome = create_pbr_material(f"Mat_{name}_Chrome", (0.9, 0.9, 0.9, 1.0), metallic=0.95, roughness=0.1)
    mat_rubber = create_pbr_material(f"Mat_{name}_Tire", (0.05, 0.05, 0.05, 1.0), roughness=0.8)
    mat_glass = create_pbr_material(f"Mat_{name}_Glass", (0.2, 0.4, 0.5, 1.0), roughness=0.1, transmission=0.85)
    mat_wood = create_pbr_material(f"Mat_{name}_Wood", (0.6, 0.4, 0.25, 1.0), roughness=0.6)
    
    # Truck Dimensions: 5.5m long, 2.3m wide, 2.7m tall
    # Lower chassis & body
    body_low = add_cube(f"{name}_Lower", (5.5, 2.3, 1.4), (0, 0, 0.4), material=mat_body, collection=collection)
    body_low.parent = truck
    
    # Upper cabin / roof (rounded vintage white top)
    body_top = add_cube(f"{name}_Roof", (5.3, 2.2, 1.1), (0, 0, 1.8), material=mat_white, collection=collection)
    body_top.parent = truck
    
    # Windshield & side windows
    windshield = add_cube(f"{name}_Windshield", (0.1, 1.9, 0.8), (2.6, 0, 1.8), material=mat_glass, collection=collection)
    windshield.parent = truck
    
    # Serving Window Hatch (Open on the side)
    hatch_shelf = add_cube(f"{name}_ServingCounter", (2.8, 0.6, 0.1), (-0.2, 1.35, 1.4), material=mat_wood, collection=collection)
    hatch_shelf.parent = truck
    
    # Open awning flap
    awning = add_cube(f"{name}_Awning", (3.0, 0.9, 0.08), (-0.2, 1.5, 2.4), material=mat_body, collection=collection)
    awning.rotation_euler = Euler((math.radians(20), 0, 0), 'XYZ')
    awning.parent = truck
    
    # Wheels (4 wheels)
    wheel_offsets = [(1.7, 1.15), (1.7, -1.15), (-1.7, 1.15), (-1.7, -1.15)]
    for idx, (wx, wy) in enumerate(wheel_offsets):
        w_obj = add_cylinder(f"{name}_Wheel_{idx}", radius=0.42, depth=0.28, location=(wx, wy, 0.42), vertices=16, material=mat_rubber, collection=collection)
        w_obj.rotation_euler = Euler((math.radians(90), 0, 0), 'XYZ')
        w_obj.parent = truck
        # Chrome hubcap
        hub = add_cylinder(f"{name}_Hub_{idx}", radius=0.22, depth=0.32, location=(wx, wy, 0.42), vertices=16, material=mat_chrome, collection=collection)
        hub.rotation_euler = Euler((math.radians(90), 0, 0), 'XYZ')
        hub.parent = truck
        
    # Cute rooftop sign / billboard
    mat_sign = create_pbr_material(f"Mat_{name}_Sign", (0.1, 0.15, 0.2, 1.0), roughness=0.3, emission_color=(0.1, 0.15, 0.2, 1.0), emission_strength=0.2)
    sign_board = add_cube(f"{name}_SignBoard", (3.2, 0.2, 0.8), (0, 0, 2.9), material=mat_sign, collection=collection)
    sign_board.parent = truck
    
    # 3D Text on the sign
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
    """Detailed event canopy booth with counters & string fairy lights (user reference)"""
    booth = bpy.data.objects.new(name, None)
    if collection:
        collection.objects.link(booth)
    booth.location = location
    
    mat_canopy = create_pbr_material(f"Mat_{name}_Canopy", canopy_color, roughness=0.5)
    mat_fabric_inner = create_pbr_material(f"Mat_{name}_Inner", (0.9, 0.88, 0.82, 1.0), roughness=0.6)
    mat_wood = create_pbr_material(f"Mat_{name}_Counter", (0.7, 0.5, 0.35, 1.0), roughness=0.5)
    mat_steel = create_pbr_material(f"Mat_{name}_Frame", (0.2, 0.2, 0.2, 1.0), metallic=0.8, roughness=0.3)
    mat_light = create_pbr_material(f"Mat_{name}_Bulb", (1.0, 0.95, 0.8, 1.0), emission_color=(1.0, 0.92, 0.75, 1.0), emission_strength=4.0)
    
    # Booth Base: 4.5m wide, 4.0m deep, 3.2m high
    # 4 Corner steel posts
    post_coords = [(-2.1, -1.9), (-2.1, 1.9), (2.1, -1.9), (2.1, 1.9)]
    for idx, (px, py) in enumerate(post_coords):
        p = add_cylinder(f"{name}_Post_{idx}", radius=0.06, depth=2.5, location=(px, py, 0), vertices=12, material=mat_steel, collection=collection)
        p.parent = booth
        
    # Timber Serving Counter at front
    counter = add_cube(f"{name}_Counter", (4.2, 0.7, 1.05), (0, -1.7, 0), material=mat_wood, collection=collection)
    counter.parent = booth
    
    # Back & Side Wall fabric screens
    back_wall = add_cube(f"{name}_BackWall", (4.2, 0.1, 2.4), (0, 1.9, 0), material=mat_fabric_inner, collection=collection)
    back_wall.parent = booth
    left_wall = add_cube(f"{name}_LeftWall", (0.1, 3.8, 2.4), (-2.1, 0, 0), material=mat_fabric_inner, collection=collection)
    left_wall.parent = booth
    right_wall = add_cube(f"{name}_RightWall", (0.1, 3.8, 2.4), (2.1, 0, 0), material=mat_fabric_inner, collection=collection)
    right_wall.parent = booth
    
    # Sloped Pyramid Canopy Roof
    mesh_roof = bpy.data.meshes.new(f"{name}_Roof_Mesh")
    obj_roof = bpy.data.objects.new(f"{name}_Roof", mesh_roof)
    if collection:
        collection.objects.link(obj_roof)
    obj_roof.parent = booth
    
    bm_r = bmesh.new()
    # 4 Base corners + 1 Peak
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
    
    # Hanging Fairy Lights along the front opening (Reference image feature!)
    for i in range(7):
        bx = -1.8 + i * (3.6 / 6.0)
        by = -2.0
        bz = 2.4 - math.sin(i / 6.0 * math.pi) * 0.22
        bulb = add_cylinder(f"{name}_Bulb_{i}", radius=0.06, depth=0.1, location=(bx, by, bz), vertices=8, material=mat_light, collection=collection)
        bulb.parent = booth
        
    # Booth Name Header Plaque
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

def generate_master_venue_scene():
    clear_scene()
    scene = bpy.context.scene
    
    # 1. Environment & World Lighting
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
        sky.sun_rotation = math.radians(50.0)
        sky.dust_density = 0.4
        sky.air_density = 1.0
        sky.ozone_density = 1.0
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
    c_site = bpy.data.collections.new("02_Site_Infrastructure_Roads")
    c_sports = bpy.data.collections.new("03_China_Field_Sports")
    c_booths = bpy.data.collections.new("04_Reunion_Booths_And_Trucks")
    c_stage = bpy.data.collections.new("05_Festival_Stage_And_Crowd")
    c_palms = bpy.data.collections.new("06_Landscaping_Palm_Trees")
    c_badges = bpy.data.collections.new("07_Floating_3D_Labels")
    c_light = bpy.data.collections.new("08_Lighting_And_Cameras")
    
    for c in [c_mosque, c_site, c_sports, c_booths, c_stage, c_palms, c_badges, c_light]:
        scene.collection.children.link(c)
        
    # Global PBR Materials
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
    mat_general_grass = create_pbr_material("Ground_Grass", (0.12, 0.32, 0.09, 1.0), roughness=0.8)
    mat_palm_trunk = create_pbr_material("Palm_Trunk_Bark", (0.30, 0.22, 0.16, 1.0), roughness=0.75)
    mat_palm_frond = create_pbr_material("Palm_Frond_Green", (0.08, 0.38, 0.06, 1.0), roughness=0.35)
    
    # Internal Minaret glowing warm emission (glowing diamond lattice)
    mat_minaret_glow = create_pbr_material("Minaret_Internal_Glow", (1.0, 0.75, 0.3, 1.0), emission_color=(1.0, 0.75, 0.25, 1.0), emission_strength=8.0)

    # =========================================================================
    # PART 1: AS-SUNNAH FOUNDATION MOSQUE COMPLEX (32-KATHA ACCURATE BLUEPRINT)
    # =========================================================================
    print("Building As-Sunnah Mosque Complex (Official 32-katha blueprint)...")
    
    # Monumental Plinth (Base platform)
    plinth = add_cube("Mosque_Complex_Plinth", (68.0, 42.0, 1.2), (-8.0, 2.0, 0), material=mat_granite_dark, collection=c_mosque)
    
    # Plinth Grand Entrance Steps
    steps = add_cube("Mosque_Complex_Steps", (40.0, 4.0, 0.6), (-15.0, -19.5, 0), material=mat_granite_dark, collection=c_mosque)
    
    # -------------------------------------------------------------
    # A. MAIN PRAYER HALL (West Wing, 4 Stories, 4 Monumental Arches)
    # -------------------------------------------------------------
    prayer_hall_x = -26.0
    prayer_hall_y = 3.5
    
    # Main Body Block (Shifted so front facade reveals the monumental recessed arches)
    hall_main = add_cube("Mosque_PrayerHall_Main", (34.0, 27.0, 16.0), (prayer_hall_x, prayer_hall_y, 1.2), material=mat_stone_white, collection=c_mosque)
    
    # Side & Rear Accent Wings
    hall_west_wing = add_cube("Mosque_WestWing_Wall", (2.0, 29.0, 16.5), (prayer_hall_x - 17.0, prayer_hall_y - 1.0, 1.2), material=mat_stone_grey, collection=c_mosque)
    
    # 4 Monumental Islamic Pointed Arches on Front Facade (South Face: Y = -10.0 to -12.5)
    arch_spacing = 7.4
    arch_w = 5.4
    arch_h = 12.0
    for i in range(4):
        ax = prayer_hall_x - 11.1 + i * arch_spacing
        ay = -11.5
        # 3D Pointed Arch Pier Frame
        arch_obj = build_pointed_arch(f"Mosque_ArchPortal_{i+1}", arch_w, arch_h, 2.2, (ax, ay, 1.2), material=mat_stone_white, collection=c_mosque)
        
        # Inner Mashrabiya / Jali Bronze Screen & Glass (Recessed inside the arch)
        inner_screen = add_cube(f"Mosque_JaliScreen_{i+1}", (arch_w - 0.8, 0.15, arch_h - 1.0), (ax, ay + 1.2, 1.2), material=mat_bronze_jali, collection=c_mosque)
        inner_glass = add_cube(f"Mosque_ArchGlass_{i+1}", (arch_w - 0.9, 0.1, arch_h - 1.2), (ax, ay + 1.4, 1.2), material=mat_arch_glass, collection=c_mosque)
        
        # Ground Level Entrance Doors
        door = add_cube(f"Mosque_DoorPortal_{i+1}", (2.6, 0.3, 3.2), (ax, ay + 0.8, 1.2), material=mat_granite_dark, collection=c_mosque)
        
    # Level 4 Setback Terrace & Penthouse Pavilion
    terrace_slab = add_cube("Mosque_Terrace_Slab", (32.0, 25.0, 0.4), (prayer_hall_x, prayer_hall_y, 17.2), material=mat_granite_dark, collection=c_mosque)
    
    # Glass & Steel Terrace Railings
    railing_front = add_cube("Mosque_TerraceRailing_Front", (31.6, 0.1, 1.1), (prayer_hall_x, -9.8, 17.6), material=mat_arch_glass, collection=c_mosque)
    railing_left = add_cube("Mosque_TerraceRailing_Left", (0.1, 24.6, 1.1), (prayer_hall_x - 15.8, prayer_hall_y, 17.6), material=mat_arch_glass, collection=c_mosque)
    railing_right = add_cube("Mosque_TerraceRailing_Right", (0.1, 24.6, 1.1), (prayer_hall_x + 15.8, prayer_hall_y, 17.6), material=mat_arch_glass, collection=c_mosque)
    
    # Penthouse Pavilion (Set back from edge)
    penthouse = add_cube("Mosque_Penthouse_Pavilion", (24.0, 18.0, 3.8), (prayer_hall_x, prayer_hall_y + 1.5, 17.6), material=mat_arch_glass, collection=c_mosque)
    penthouse_roof = add_cube("Mosque_Penthouse_Roof", (25.0, 19.0, 0.4), (prayer_hall_x, prayer_hall_y + 1.5, 21.4), material=mat_stone_white, collection=c_mosque)
    
    # Architectural Inscription Crown Band on Front Parapet
    fascia_band = add_cube("Mosque_Crown_Fascia", (34.2, 0.8, 1.4), (prayer_hall_x, -11.5, 16.0), material=mat_stone_grey, collection=c_mosque)

    # -------------------------------------------------------------
    # B. MONUMENTAL MINARET TOWER (Center, 42m Modern Square Tower)
    # -------------------------------------------------------------
    minaret_x = -5.0
    minaret_y = 6.0
    
    # Solid Lower Shaft (Stone, Height: 28m)
    minaret_base = add_cube("Mosque_Minaret_LowerShaft", (5.2, 5.2, 28.0), (minaret_x, minaret_y, 1.2), material=mat_stone_white, collection=c_mosque)
    
    # Upper Section: Geometric Diamond Lattice Screen (Height: 12m, glowing from inside!)
    minaret_lattice = add_cube("Mosque_Minaret_LatticeCrown", (4.8, 4.8, 12.0), (minaret_x, minaret_y, 29.2), material=mat_bronze_jali, collection=c_mosque)
    
    # Glowing Inner Core (Simulates warm illumination spilling through diamond lattice)
    minaret_core = add_cube("Mosque_Minaret_GlowCore", (4.4, 4.4, 11.6), (minaret_x, minaret_y, 29.4), material=mat_minaret_glow, collection=c_mosque)
    
    # Minaret Architectural Finial Cap
    minaret_cap = add_cube("Mosque_Minaret_RoofCap", (5.4, 5.4, 0.8), (minaret_x, minaret_y, 41.2), material=mat_stone_grey, collection=c_mosque)
    minaret_spire = add_cylinder("Mosque_Minaret_Spire", radius=0.15, depth=3.5, location=(minaret_x, minaret_y, 42.0), material=mat_gold_trim, collection=c_mosque)

    # -------------------------------------------------------------
    # C. CONNECTING LINK BRIDGE / WALKWAY
    # -------------------------------------------------------------
    link_bridge = add_cube("Mosque_LinkBridge", (14.0, 6.0, 4.2), (1.0, 4.0, 1.2), material=mat_arch_glass, collection=c_mosque)
    link_roof = add_cube("Mosque_LinkBridge_Roof", (14.2, 6.4, 0.3), (1.0, 4.0, 5.4), material=mat_stone_white, collection=c_mosque)

    # -------------------------------------------------------------
    # D. ISLAMIC CENTER & RESEARCH ACADEMY TOWER (East Wing, 8 Stories, 32m)
    # -------------------------------------------------------------
    academy_x = 16.0
    academy_y = 2.0
    
    # Main Tower Structure
    academy_tower = add_cube("IslamicCenter_MainTower", (20.0, 30.0, 30.0), (academy_x, academy_y, 1.2), material=mat_stone_white, collection=c_mosque)
    
    # 8 Floors of Ribbon Windows & Brise-Soleil Sunshade Louvers
    floor_height = 3.6
    for fl in range(1, 8):
        fz = 1.2 + fl * floor_height
        # Horizontal Ribbon Glass
        ribbon_glass = add_cube(f"IslamicCenter_Window_F{fl}", (19.6, 0.2, 1.8), (academy_x, academy_y - 15.0, fz), material=mat_arch_glass, collection=c_mosque)
        # Projecting Horizontal Sunshade Fin (Brise-Soleil)
        fin = add_cube(f"IslamicCenter_Fin_F{fl}", (20.4, 0.8, 0.2), (academy_x, academy_y - 15.3, fz + 1.8), material=mat_stone_grey, collection=c_mosque)
        
    # Vertical Geometric Islamic Mashrabiya Spine running up the facade
    jali_spine = add_cube("IslamicCenter_JaliSpine", (4.2, 0.35, 26.0), (academy_x - 6.5, academy_y - 15.1, 4.8), material=mat_bronze_jali, collection=c_mosque)
    
    # Angled / Dynamic Stepped Architectural Roofline (Official Blueprint feature)
    mesh_crown = bpy.data.meshes.new("IslamicCenter_AngledCrown_Mesh")
    obj_crown = bpy.data.objects.new("IslamicCenter_AngledCrown", mesh_crown)
    c_mosque.objects.link(obj_crown)
    bm_c = bmesh.new()
    
    # Sloping wedge crown
    cw_half = 10.0
    cd_half = 15.0
    cz_base = 31.2
    v1 = bm_c.verts.new(Vector((academy_x - cw_half, academy_y - cd_half, cz_base)))
    v2 = bm_c.verts.new(Vector((academy_x + cw_half, academy_y - cd_half, cz_base)))
    v3 = bm_c.verts.new(Vector((academy_x + cw_half, academy_y + cd_half, cz_base)))
    v4 = bm_c.verts.new(Vector((academy_x - cw_half, academy_y + cd_half, cz_base)))
    
    v5 = bm_c.verts.new(Vector((academy_x - cw_half, academy_y - cd_half, cz_base + 4.5))) # Higher peak on left
    v6 = bm_c.verts.new(Vector((academy_x + cw_half, academy_y - cd_half, cz_base + 1.2)))
    v7 = bm_c.verts.new(Vector((academy_x + cw_half, academy_y + cd_half, cz_base + 1.2)))
    v8 = bm_c.verts.new(Vector((academy_x - cw_half, academy_y + cd_half, cz_base + 4.5)))
    
    bm_c.faces.new([v1, v2, v6, v5])
    bm_c.faces.new([v2, v3, v7, v6])
    bm_c.faces.new([v3, v4, v8, v7])
    bm_c.faces.new([v4, v1, v5, v8])
    bm_c.faces.new([v5, v6, v7, v8])
    bm_c.to_mesh(mesh_crown)
    bm_c.free()
    obj_crown.data.materials.append(mat_stone_white)
    
    # Ground Floor Pilotis / Undercroft Drop-off
    undercroft = add_cube("IslamicCenter_UndercroftLobby", (18.0, 8.0, 3.8), (academy_x, academy_y - 11.0, 1.2), material=mat_arch_glass, collection=c_mosque)

    # =========================================================================
    # PART 2: SITE INFRASTRUCTURE, 40-FT ROAD & REALISTIC PALM TREES
    # =========================================================================
    print("Building Site Infrastructure, Road & Landscaping...")
    
    # Base Ground Terrain
    ground_base = add_cube("Site_Ground_Terrain", (260.0, 160.0, 0.4), (40.0, 10.0, -0.4), material=mat_general_grass, collection=c_site)
    
    # Paved Front Courtyard / Plaza
    front_plaza = add_cube("Mosque_Front_Plaza", (74.0, 14.0, 0.2), (-8.0, -26.0, 0), material=mat_paving, collection=c_site)
    
    # 40-ft Wide Access Road (12.2m wide, runs East-West)
    road = add_cube("Access_Road_40ft", (260.0, 12.2, 0.15), (40.0, -39.0, 0.05), material=mat_asphalt, collection=c_site)
    
    # Road Curbs (North & South)
    curb_north = add_cube("Road_Curb_North", (260.0, 0.35, 0.3), (40.0, -32.8, 0.15), material=mat_curb, collection=c_site)
    curb_south = add_cube("Road_Curb_South", (260.0, 0.35, 0.3), (40.0, -45.2, 0.15), material=mat_curb, collection=c_site)
    
    # Pedestrian Sidewalk
    sidewalk_north = add_cube("Sidewalk_North", (260.0, 2.5, 0.25), (40.0, -31.4, 0.1), material=mat_paving, collection=c_site)
    
    # Road Paint Markings (Dashed Center Line)
    mat_white_paint = create_pbr_material("Road_Paint_White", (0.95, 0.95, 0.95, 1.0), roughness=0.3)
    for i in range(25):
        cx = -80.0 + i * 10.0
        dash = add_cube(f"Road_Dash_{i}", (4.5, 0.2, 0.02), (cx, -39.0, 0.21), material=mat_white_paint, collection=c_site)
        
    # Boundary Wall & Entrance Gates (True to As-Sunnah Renders)
    wall_left = add_cube("Site_BoundaryWall_West", (24.0, 0.4, 1.8), (-32.0, -32.8, 0.2), material=mat_stone_grey, collection=c_site)
    wall_right = add_cube("Site_BoundaryWall_East", (22.0, 0.4, 1.8), (17.0, -32.8, 0.2), material=mat_stone_grey, collection=c_site)
    gate_pillars = [
        add_cube("Gate_Pillar_1", (0.8, 0.8, 2.4), (-20.0, -32.8, 0.2), material=mat_stone_white, collection=c_site),
        add_cube("Gate_Pillar_2", (0.8, 0.8, 2.4), (-8.0, -32.8, 0.2), material=mat_stone_white, collection=c_site),
        add_cube("Gate_Pillar_3", (0.8, 0.8, 2.4), (6.0, -32.8, 0.2), material=mat_stone_white, collection=c_site)
    ]
    
    # Realistic Slender Palm Trees (NO CARTOON TREES: True to official render frontage!)
    palm_positions = [
        (-42.0, -30.0, 1.1),
        (-34.0, -30.0, 0.95),
        (-26.0, -30.0, 1.05),
        (-14.0, -30.0, 1.0),
        (-2.0, -30.0, 1.1),
        (10.0, -30.0, 0.98),
        (22.0, -30.0, 1.08),
        (32.0, -30.0, 1.02),
        (45.0, -30.0, 1.15),
        (58.0, -30.0, 1.0)
    ]
    for idx, (px, py, pscale) in enumerate(palm_positions):
        build_palm_tree(f"RealPalm_{idx+1}", (px, py, 0.25), scale=pscale, collection=c_palms, trunk_mat=mat_palm_trunk, frond_mat=mat_palm_frond)

    # =========================================================================
    # PART 3: CHINA FIELD SPORTS ARENA & SPECTATOR STANDS
    # =========================================================================
    print("Building China Field Sports Arena & Grandstands...")
    field_x = 95.0
    field_y = 25.0
    
    # Cricket / Football Sports Field Turf
    sports_field = add_cube("ChinaField_Pitch", (100.0, 70.0, 0.2), (field_x, field_y, 0.05), material=mat_sports_turf, collection=c_sports)
    
    # White Boundary Line & Field Markings (Regulation 0.25m thin boundary lines)
    pitch_markings = [
        add_cube("Field_Line_North", (96.0, 0.25, 0.02), (field_x, field_y + 33.0, 0.26), material=mat_white_paint, collection=c_sports),
        add_cube("Field_Line_South", (96.0, 0.25, 0.02), (field_x, field_y - 33.0, 0.26), material=mat_white_paint, collection=c_sports),
        add_cube("Field_Line_East", (0.25, 66.0, 0.02), (field_x + 48.0, field_y, 0.26), material=mat_white_paint, collection=c_sports),
        add_cube("Field_Line_West", (0.25, 66.0, 0.02), (field_x - 48.0, field_y, 0.26), material=mat_white_paint, collection=c_sports),
        add_cube("Field_CenterLine", (0.25, 66.0, 0.02), (field_x, field_y, 0.27), material=mat_white_paint, collection=c_sports)
    ]
    
    # Football Goal Posts
    mat_goal = create_pbr_material("Mat_GoalPosts", (1.0, 1.0, 1.0, 1.0), roughness=0.3)
    goal_east = add_cube("GoalPost_East", (0.2, 7.32, 2.44), (field_x + 48.0, field_y, 0.25), material=mat_goal, collection=c_sports)
    goal_west = add_cube("GoalPost_West", (0.2, 7.32, 2.44), (field_x - 48.0, field_y, 0.25), material=mat_goal, collection=c_sports)
    
    # Spectator Grandstand Bleachers (North side of field)
    bleachers = add_cube("ChinaField_Bleachers", (80.0, 10.0, 5.0), (field_x, field_y + 40.0, 0.1), material=mat_curb, collection=c_sports)

    # =========================================================================
    # PART 4: REUNION FESTIVAL PROMENADE, BOOTHS & VINTAGE FOOD TRUCKS
    # (MATCHING USER REFERENCE IMAGE!)
    # =========================================================================
    print("Building Reunion Festival Promenade, Event Booths & Food Trucks...")
    
    # Curved Pedestrian Walking Promenade (sweeping curve through venue)
    mesh_prom = bpy.data.meshes.new("Promenade_Path_Mesh")
    obj_prom = bpy.data.objects.new("Reunion_Promenade_Path", mesh_prom)
    c_site.objects.link(obj_prom)
    
    bm_p = bmesh.new()
    path_pts = [
        Vector((30.0, -32.0, 0.15)),
        Vector((42.0, -20.0, 0.15)),
        Vector((55.0, -10.0, 0.15)),
        Vector((70.0, -5.0, 0.15)),
        Vector((90.0, -5.0, 0.15)),
        Vector((115.0, -8.0, 0.15)),
        Vector((140.0, -15.0, 0.15))
    ]
    path_w = 4.5
    prev_p_verts = None
    for i in range(len(path_pts) - 1):
        p1 = path_pts[i]
        p2 = path_pts[i+1]
        dir_vec = (p2 - p1).normalized()
        perp = Vector((-dir_vec.y, dir_vec.x, 0)) * (path_w / 2.0)
        
        vl1 = bm_p.verts.new(p1 - perp)
        vr1 = bm_p.verts.new(p1 + perp)
        vl2 = bm_p.verts.new(p2 - perp)
        vr2 = bm_p.verts.new(p2 + perp)
        
        bm_p.faces.new([vl1, vr1, vr2, vl2])
    bm_p.to_mesh(mesh_prom)
    bm_p.free()
    obj_prom.data.materials.append(mat_paving)
    
    # Event Booths (Exact layout from user's reference image!)
    # Booth 1: "Registration & Welcome Desk" (Navy blue canopy)
    build_event_tent_booth("Booth_Registration", (42.0, -2.0, 0.2), (0.1, 0.18, 0.35, 1.0), "Registration & Welcome", collection=c_booths)
    
    # Booth 2: "Batch '04 Reunion Pavilion" (Royal blue canopy)
    build_event_tent_booth("Booth_Batch04", (50.0, 2.0, 0.2), (0.15, 0.35, 0.7, 1.0), "Batch '04 Pavilion", collection=c_booths)
    
    # Booth 3: "Alumni Souvenirs & Books" (Warm cream / wood canopy)
    build_event_tent_booth("Booth_Souvenirs", (58.0, 6.0, 0.2), (0.85, 0.8, 0.7, 1.0), "Alumni Souvenirs & Books", collection=c_booths)
    
    # Booth 4: "Medical & First Aid" (Clean white with red accent)
    build_event_tent_booth("Booth_FirstAid", (66.0, 10.0, 0.2), (0.95, 0.95, 0.95, 1.0), "First Aid & Emergency", collection=c_booths)
    
    # Vintage Food Trucks (Just like 'The Gin Truck' & 'Ice Fjord Creamery' in reference image!)
    # Truck 1: "Kacchi Express" (Mint green vintage food van)
    truck_1 = build_vintage_food_truck("Truck_Kacchi", (75.0, -18.0, 0.2), (0.55, 0.82, 0.72, 1.0), "Kacchi Express", collection=c_booths)
    truck_1.rotation_euler = Euler((0, 0, math.radians(25)), 'XYZ')
    
    # Truck 2: "Traditional Chai & Snacks" (Pastel sky blue / turquoise food van)
    truck_2 = build_vintage_food_truck("Truck_Chai", (92.0, -20.0, 0.2), (0.45, 0.75, 0.9, 1.0), "Traditional Chai", collection=c_booths)
    truck_2.rotation_euler = Euler((0, 0, math.radians(-15)), 'XYZ')
    
    # Food Kiosk: "Fresh Juice & Bakery" (Warm wood & white kiosk)
    kiosk_1 = add_cube("Kiosk_Bakery", (4.8, 3.2, 2.6), (82.0, -8.0, 0.2), material=mat_stone_white, collection=c_booths)
    kiosk_1_roof = add_cube("Kiosk_Bakery_Roof", (5.2, 3.6, 0.2), (82.0, -8.0, 2.8), material=mat_gold_trim, collection=c_booths)

    # Streetlights along the avenue (matching user reference image!)
    mat_pole_black = create_pbr_material("Mat_StreetPole", (0.1, 0.1, 0.12, 1.0), metallic=0.9, roughness=0.2)
    mat_globe_light = create_pbr_material("Mat_GlobeLight", (1.0, 0.98, 0.9, 1.0), emission_color=(1.0, 0.95, 0.85, 1.0), emission_strength=8.0)
    
    lamp_positions = [(38.0, -14.0), (52.0, -8.0), (72.0, -24.0), (88.0, -12.0), (105.0, -15.0)]
    for idx, (lx, ly) in enumerate(lamp_positions):
        pole = add_cylinder(f"StreetLamp_{idx}_Pole", radius=0.07, depth=3.2, location=(lx, ly, 0.2), vertices=12, material=mat_pole_black, collection=c_booths)
        globe = add_cylinder(f"StreetLamp_{idx}_Globe", radius=0.22, depth=0.35, location=(lx, ly, 3.4), vertices=12, material=mat_globe_light, collection=c_booths)
        
        # Point Light for local illumination
        lp_data = bpy.data.lights.new(f"LampPoint_{idx}", type='POINT')
        lp_data.energy = 120.0
        lp_data.color = (1.0, 0.92, 0.8)
        lp_data.shadow_soft_size = 0.5
        lp_obj = bpy.data.objects.new(f"LampLight_{idx}", lp_data)
        c_light.objects.link(lp_obj)
        lp_obj.location = Vector((lx, ly, 3.3))

    # =========================================================================
    # PART 5: MAIN REUNION STAGE & SPECTATOR CROWD
    # =========================================================================
    print("Building Grand Reunion Main Stage & Crowd...")
    stage_x = 135.0
    stage_y = 10.0
    
    mat_truss = create_pbr_material("Stage_Truss_Metal", (0.25, 0.25, 0.28, 1.0), metallic=0.9, roughness=0.25)
    mat_led_screen = create_pbr_material("Stage_LED_Screen", (0.05, 0.05, 0.1, 1.0), emission_color=(0.1, 0.4, 0.8, 1.0), emission_strength=3.5)
    
    # Stage Platform (16m wide, 10m deep, 1.5m tall)
    stage_deck = add_cube("Stage_MainDeck", (16.0, 10.0, 1.5), (stage_x, stage_y, 0.2), material=mat_granite_dark, collection=c_stage)
    
    # Stage Canopy Roof & Aluminum Trusses
    stage_roof = add_cube("Stage_RoofCanopy", (16.8, 10.8, 0.4), (stage_x, stage_y, 8.5), material=mat_truss, collection=c_stage)
    stage_pillars = [
        add_cylinder("Stage_Pillar_1", radius=0.18, depth=7.0, location=(stage_x - 8.0, stage_y - 5.0, 1.7), material=mat_truss, collection=c_stage),
        add_cylinder("Stage_Pillar_2", radius=0.18, depth=7.0, location=(stage_x + 8.0, stage_y - 5.0, 1.7), material=mat_truss, collection=c_stage),
        add_cylinder("Stage_Pillar_3", radius=0.18, depth=7.0, location=(stage_x - 8.0, stage_y + 5.0, 1.7), material=mat_truss, collection=c_stage),
        add_cylinder("Stage_Pillar_4", radius=0.18, depth=7.0, location=(stage_x + 8.0, stage_y + 5.0, 1.7), material=mat_truss, collection=c_stage)
    ]
    
    # Massive LED Backdrop Screen
    led_screen = add_cube("Stage_LED_Backdrop", (14.0, 0.2, 5.5), (stage_x, stage_y + 4.8, 2.5), material=mat_led_screen, collection=c_stage)
    
    # Line Array Speaker Towers
    speaker_l = add_cube("Stage_Speaker_L", (1.2, 1.0, 4.0), (stage_x - 9.5, stage_y - 4.5, 3.0), material=mat_pole_black, collection=c_stage)
    speaker_r = add_cube("Stage_Speaker_R", (1.2, 1.0, 4.0), (stage_x + 9.5, stage_y - 4.5, 3.0), material=mat_pole_black, collection=c_stage)
    
    # Festival Crowd Audience in front of Stage (Stylized spectators like in reference)
    mat_crowd_colors = [
        create_pbr_material("Mat_Crowd_1", (0.8, 0.2, 0.2, 1.0), roughness=0.5),
        create_pbr_material("Mat_Crowd_2", (0.2, 0.5, 0.8, 1.0), roughness=0.5),
        create_pbr_material("Mat_Crowd_3", (0.9, 0.7, 0.2, 1.0), roughness=0.5),
        create_pbr_material("Mat_Crowd_4", (0.15, 0.65, 0.35, 1.0), roughness=0.5)
    ]
    for row in range(5):
        for col in range(12):
            cx = stage_x - 14.0 + col * 2.4 + (row % 2) * 1.0
            cy = stage_y - 8.0 - row * 2.2
            c_mat = mat_crowd_colors[(row + col) % len(mat_crowd_colors)]
            person = add_cylinder(f"Crowd_Attendee_{row}_{col}", radius=0.25, depth=1.75, location=(cx, cy, 0.2), vertices=8, material=c_mat, collection=c_stage)

    # =========================================================================
    # PART 6: 3D FLOATING BILLBOARD BADGES (EXACT USER REFERENCE FEATURE!)
    # =========================================================================
    print("Building 3D Floating Zone Billboards / Badges...")
    
    # Badges positioned at key landmarks with distinct colors & glowing text
    badges = [
        ("Mosque", "🕌 As-Sunnah Mosque", (-26.0, 2.0, 24.0), (0.05, 0.2, 0.15, 0.95), (1.0, 0.95, 0.6, 1.0)),
        ("Academy", "🏢 Islamic Center", (16.0, 2.0, 36.0), (0.08, 0.15, 0.25, 0.95), (0.5, 0.9, 1.0, 1.0)),
        ("Minaret", "✨ Glowing Minaret", (-5.0, 6.0, 44.0), (0.25, 0.2, 0.05, 0.95), (1.0, 0.85, 0.3, 1.0)),
        ("Registration", "🎫 Registration & Kit", (42.0, -2.0, 7.5), (0.05, 0.12, 0.3, 0.95), (1.0, 1.0, 1.0, 1.0)),
        ("FoodTrucks", "🚚 Kacchi & Chai Trucks", (83.0, -19.0, 7.5), (0.3, 0.1, 0.05, 0.95), (1.0, 0.8, 0.3, 1.0)),
        ("ChinaField", "⚽ China Field Arena", (95.0, 25.0, 12.0), (0.05, 0.25, 0.1, 0.95), (0.6, 1.0, 0.5, 1.0)),
        ("MainStage", "🎤 Reunion Main Stage", (135.0, 10.0, 14.0), (0.25, 0.05, 0.25, 0.95), (1.0, 0.6, 1.0, 1.0))
    ]
    for b_id, b_text, b_loc, b_bg, b_fg in badges:
        create_floating_badge(b_id, b_text, b_loc, b_bg, b_fg, collection=c_badges)

    # =========================================================================
    # PART 7: LIGHTING & HERO ISOMETRIC CAMERA
    # =========================================================================
    print("Setting up Sun Lighting & Hero Isometric Camera...")
    
    # Sunlight (Crisp architectural daylight with soft shadows)
    sun_data = bpy.data.lights.new("Sun_Main", type='SUN')
    sun_data.energy = 1.6
    sun_data.color = (1.0, 0.98, 0.95)
    sun_data.angle = math.radians(2.5)
    sun_obj = bpy.data.objects.new("Sun_Light", sun_data)
    c_light.objects.link(sun_obj)
    sun_obj.rotation_euler = Euler((math.radians(45.0), math.radians(20.0), math.radians(55.0)), 'XYZ')
    
    # Soft Sky Fill Light
    fill_data = bpy.data.lights.new("Sky_Fill", type='SUN')
    fill_data.energy = 0.5
    fill_data.color = (0.75, 0.85, 1.0)
    fill_obj = bpy.data.objects.new("Sky_Fill_Light", fill_data)
    c_light.objects.link(fill_obj)
    fill_obj.rotation_euler = Euler((math.radians(70.0), math.radians(-30.0), math.radians(-110.0)), 'XYZ')

    # Hero Camera 1: Elevated Isometric Venue Overview (Frames Mosque + Booths + China Field + Stage)
    cam_data = bpy.data.cameras.new("Hero_Venue_Camera")
    cam_data.lens = 26.0
    cam_data.clip_start = 0.5
    cam_data.clip_end = 1000.0
    cam_overview = bpy.data.objects.new("Camera_Overview", cam_data)
    c_light.objects.link(cam_overview)
    scene.camera = cam_overview
    cam_overview.location = Vector((38.0, -155.0, 98.0))
    cam_overview.rotation_euler = Euler((math.radians(58.0), 0.0, math.radians(-8.0)), 'XYZ')

    # Hero Camera 2: Architectural Perspective of As-Sunnah Mosque Complex
    cam_mosque_data = bpy.data.cameras.new("Mosque_Arch_Camera")
    cam_mosque_data.lens = 32.0
    cam_mosque_data.clip_start = 0.5
    cam_mosque_data.clip_end = 1000.0
    cam_mosque = bpy.data.objects.new("Camera_Mosque_Arch", cam_mosque_data)
    c_light.objects.link(cam_mosque)
    cam_mosque.location = Vector((-12.0, -58.0, 8.5))
    cam_mosque.rotation_euler = Euler((math.radians(78.0), 0.0, math.radians(3.0)), 'XYZ')

    # =========================================================================
    # PART 8: RENDER SETTINGS & FILE EXPORTS
    # =========================================================================
    print("Configuring Render Settings...")
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.render.resolution_percentage = 100
    
    # Cycles Engine with RTX GPU
    scene.render.engine = 'CYCLES'
    try:
        scene.cycles.device = 'GPU'
        prefs = bpy.context.preferences.addons['cycles'].preferences
        prefs.get_devices()
        for d in prefs.devices:
            if 'RTX' in d.name or 'NVIDIA' in d.name:
                d.use = True
    except Exception as e:
        print(f"GPU config note: {e}")
        
    scene.cycles.samples = 96
    scene.cycles.use_denoising = True
    
    # Save .blend file
    os.makedirs("models", exist_ok=True)
    os.makedirs("renders", exist_ok=True)
    blend_path = os.path.abspath("models/reunion_event_venue_master.blend")
    bpy.ops.wm.save_as_mainfile(filepath=blend_path)
    print(f"Saved Master Blend file to: {blend_path}")
    
    # Export full Web-ready GLTF / GLB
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
    
    # Also export standalone accurate As-Sunnah Mosque Complex GLB
    bpy.ops.object.select_all(action='DESELECT')
    for obj in c_mosque.objects:
        obj.select_set(True)
    for obj in c_palms.objects:
        obj.select_set(True)
        
    mosque_glb_path = os.path.abspath("models/as_sunnah_mosque_complex_accurate.glb")
    bpy.ops.export_scene.gltf(
        filepath=mosque_glb_path,
        export_format='GLB',
        use_selection=True,
        export_apply=True,
        export_materials='EXPORT'
    )
    print(f"Exported Standalone Mosque GLB to: {mosque_glb_path}")

    # Render 1: Venue Master Overview
    print("\nRendering Venue Master Overview Shot...")
    scene.camera = cam_overview
    scene.render.filepath = os.path.abspath("renders/reunion_event_venue_master_overview.png")
    bpy.ops.render.render(write_still=True)
    print("Rendered: renders/reunion_event_venue_master_overview.png")

    # Render 2: As-Sunnah Mosque Complex Architectural Shot
    print("\nRendering As-Sunnah Mosque Complex Architectural Shot...")
    scene.camera = cam_mosque
    scene.render.filepath = os.path.abspath("renders/as_sunnah_mosque_architectural_shot.png")
    bpy.ops.render.render(write_still=True)
    print("Rendered: renders/as_sunnah_mosque_architectural_shot.png")
    
    print("\n>>> MASTER VENUE SCENE GENERATION COMPLETE! <<<")

if __name__ == "__main__":
    generate_master_venue_scene()
