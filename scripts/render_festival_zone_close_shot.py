"""
Render Festival Promenade Close Shot
Framed and styled to match the user's reference image:
- Top-down 3D angled view of curved promenade
- Vendor booths with string lights on the left
- Vintage food trucks with service awnings on the right
- Floating 3D billboard labels
- Audience crowd and stage in the background
- As-Sunnah Mosque complex rising grandly in the background distance
"""

import bpy
import bmesh
import math
import os
from mathutils import Vector, Euler

def set_bsdf(bsdf, input_names, val):
    for name in input_names:
        if name in bsdf.inputs:
            bsdf.inputs[name].default_value = val
            return True
    return False

def create_pbr_material(name, base_color, metallic=0.0, roughness=0.4, emission_color=(0,0,0,1), emission_strength=0.0):
    mat = bpy.data.materials.get(name)
    if not mat:
        mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        set_bsdf(bsdf, ["Base Color"], base_color)
        set_bsdf(bsdf, ["Metallic"], metallic)
        set_bsdf(bsdf, ["Roughness"], roughness)
        if emission_strength > 0:
            set_bsdf(bsdf, ["Emission Color"], emission_color)
            set_bsdf(bsdf, ["Emission Strength"], emission_strength)
    return mat

def add_lamppost(name, location, collection=None):
    post_group = bpy.data.objects.new(name, None)
    if collection:
        collection.objects.link(post_group)
    post_group.location = location
    
    mat_metal = create_pbr_material("Lamp_DarkMetal", (0.15, 0.16, 0.2, 1.0), metallic=0.9, roughness=0.25)
    mat_glow = create_pbr_material("Lamp_WarmGlow", (1.0, 0.96, 0.88, 1.0), emission_color=(1.0, 0.95, 0.85, 1.0), emission_strength=8.0)
    
    # Base plinth
    b_mesh = bpy.data.meshes.new(f"{name}_Base_Mesh")
    b_obj = bpy.data.objects.new(f"{name}_Base", b_mesh)
    if collection: collection.objects.link(b_obj)
    b_obj.parent = post_group
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co.x *= 0.6; v.co.y *= 0.6; v.co.z = (v.co.z + 0.5) * 0.2
    bm.to_mesh(b_mesh); bm.free()
    b_obj.data.materials.append(mat_metal)
    
    # Pole
    p_mesh = bpy.data.meshes.new(f"{name}_Pole_Mesh")
    p_obj = bpy.data.objects.new(f"{name}_Pole", p_mesh)
    if collection: collection.objects.link(p_obj)
    p_obj.parent = post_group
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=12, radius1=0.08, radius2=0.06, depth=3.2)
    for v in bm.verts: v.co.z += 1.6
    bm.to_mesh(p_mesh); bm.free()
    p_obj.data.materials.append(mat_metal)
    
    # Glowing sphere
    s_mesh = bpy.data.meshes.new(f"{name}_Orb_Mesh")
    s_obj = bpy.data.objects.new(f"{name}_Orb", s_mesh)
    if collection: collection.objects.link(s_obj)
    s_obj.parent = post_group
    s_obj.location = Vector((0, 0, 3.4))
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=2, radius=0.28)
    bm.to_mesh(s_mesh); bm.free()
    s_obj.data.materials.append(mat_glow)
    
    # Point light for realistic warm illumination
    light_data = bpy.data.lights.new(f"{name}_Light", type='POINT')
    light_data.energy = 180.0
    light_data.color = (1.0, 0.95, 0.85)
    light_data.shadow_soft_size = 0.4
    light_obj = bpy.data.objects.new(f"{name}_PointLight", light_data)
    if collection: collection.objects.link(light_obj)
    light_obj.parent = post_group
    light_obj.location = Vector((0, 0, 3.4))
    
    return post_group

def main():
    blend_path = os.path.abspath("models/reunion_event_venue_master.blend")
    bpy.ops.wm.open_mainfile(filepath=blend_path)
    print("Opened master blend:", blend_path)
    
    scene = bpy.context.scene
    c_festival = bpy.data.collections.get("04_Reunion_Festival") or scene.collection
    
    # Add decorative street lampposts matching user reference
    add_lamppost("Promenade_Lamp_1", (68.0, -26.0, 0.15), collection=c_festival)
    add_lamppost("Promenade_Lamp_2", (86.0, -12.0, 0.15), collection=c_festival)
    add_lamppost("Promenade_Lamp_3", (52.0, -16.0, 0.15), collection=c_festival)
    
    # Create Dedicated Close-Up Camera for Festival Promenade
    cam_data = bpy.data.cameras.new("Camera_Festival_Promenade_Data")
    cam_data.lens = 36.0
    cam_data.clip_start = 0.5
    cam_data.clip_end = 500.0
    
    cam_promenade = bpy.data.objects.new("Camera_Festival_Promenade", cam_data)
    scene.collection.objects.link(cam_promenade)
    
    # Position camera to look down the curved promenade matching reference
    cam_promenade.location = Vector((50.0, -42.0, 24.0))
    cam_promenade.rotation_euler = Euler((math.radians(60.0), 0.0, math.radians(16.0)), 'XYZ')
    scene.camera = cam_promenade
    
    # Render Settings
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
        
    scene.cycles.samples = 128
    scene.cycles.use_denoising = True
    
    out_path = os.path.abspath("renders/festival_promenade_reference_shot.png")
    scene.render.filepath = out_path
    print(f"Rendering Festival Promenade close shot to {out_path}...")
    bpy.ops.render.render(write_still=True)
    print("Render complete!")

if __name__ == "__main__":
    main()
