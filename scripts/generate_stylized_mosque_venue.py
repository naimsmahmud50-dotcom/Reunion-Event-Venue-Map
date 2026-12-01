"""
Stylized Low-Poly Interactive Event Venue 3D Generator
Matches User Reference: Low-poly trees, winding pathways, festival stalls,
floating billboards/pins, street lamps, and Stylized Mosque Complex Centerpiece.
"""

import bpy
import math
import os

def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)

def create_color_material(name, rgba, roughness=0.4, metallic=0.0, emission=None):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    bsdf = nodes.get("Principled BSDF")
    if bsdf:
        if "Base Color" in bsdf.inputs:
            bsdf.inputs["Base Color"].default_value = rgba
        if "Roughness" in bsdf.inputs:
            bsdf.inputs["Roughness"].default_value = roughness
        if "Metallic" in bsdf.inputs:
            bsdf.inputs["Metallic"].default_value = metallic
        if emission and "Emission Color" in bsdf.inputs:
            bsdf.inputs["Emission Color"].default_value = emission
            if "Emission Strength" in bsdf.inputs:
                bsdf.inputs["Emission Strength"].default_value = 2.0
    return mat

def apply_transforms(obj):
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    obj.select_set(False)

def create_lowpoly_tree(col, x, y, z=0, scale=1.0):
    # Trunk
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.6*scale, depth=3.5*scale, location=(x, y, z + 1.75*scale))
    trunk = bpy.context.active_object
    trunk.name = "Tree_Trunk"
    apply_transforms(trunk)
    trunk.data.materials.append(bpy.data.materials.get("Mat_Wood_Trunk"))
    col.objects.link(trunk)
    
    # Foliage (3 tiered lowpoly icospheres/cones)
    foliage_colors = ["Mat_Foliage_Green1", "Mat_Foliage_Green2"]
    for i, (offset_z, rad) in enumerate([(3.2, 3.2), (5.2, 2.6), (7.0, 1.8)]):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=rad*scale, location=(x, y, z + offset_z*scale))
        leaf = bpy.context.active_object
        leaf.name = f"Tree_Foliage_{i}"
        apply_transforms(leaf)
        mat_name = foliage_colors[i % 2]
        leaf.data.materials.append(bpy.data.materials.get(mat_name))
        col.objects.link(leaf)

def create_festival_stall(col, x, y, rot_z, name, tent_color_name):
    # Base booth
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, 1.1))
    booth = bpy.context.active_object
    booth.name = f"Stall_{name}_Base"
    booth.scale = (3.5, 2.8, 2.2)
    booth.rotation_euler = (0, 0, rot_z)
    apply_transforms(booth)
    booth.data.materials.append(bpy.data.materials.get("Mat_Stall_Wood"))
    col.objects.link(booth)
    
    # Canopy Tent Roof (Wedge/Pyramid)
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=2.6, depth=1.4, location=(x, y, 2.9))
    roof = bpy.context.active_object
    roof.name = f"Stall_{name}_Roof"
    roof.rotation_euler = (0, 0, rot_z + math.radians(45))
    apply_transforms(roof)
    roof.data.materials.append(bpy.data.materials.get(tent_color_name))
    col.objects.link(roof)
    
    # Floating 3D Text Label Billboard
    bpy.ops.object.text_add(location=(x, y, 4.0))
    text_obj = bpy.context.active_object
    text_obj.name = f"Label_{name}"
    text_obj.data.body = name
    text_obj.data.size = 0.75
    text_obj.data.extrude = 0.08
    text_obj.rotation_euler = (math.radians(65), 0, rot_z)
    text_obj.data.materials.append(bpy.data.materials.get("Mat_Label_Text"))
    col.objects.link(text_obj)

def create_street_lamp(col, x, y):
    # Post
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.1, depth=3.2, location=(x, y, 1.6))
    post = bpy.context.active_object
    apply_transforms(post)
    post.data.materials.append(bpy.data.materials.get("Mat_Dark_Metal"))
    col.objects.link(post)
    
    # Glowing Globe
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=0.4, location=(x, y, 3.4))
    globe = bpy.context.active_object
    globe.data.materials.append(bpy.data.materials.get("Mat_Lamp_Glow"))
    col.objects.link(globe)

def build_scene():
    clear_scene()
    scene = bpy.context.scene
    
    # World setup
    if not scene.world:
        scene.world = bpy.data.worlds.new("World")
    scene.world.use_nodes = True
    bg = scene.world.node_tree.nodes.get("Background")
    if bg:
        bg.inputs["Color"].default_value = (0.75, 0.88, 0.95, 1.0)
        bg.inputs["Strength"].default_value = 1.0
        
    scene.unit_settings.system = 'METRIC'
    scene.unit_settings.scale_length = 1.0

    # Collections
    venue_col = bpy.data.collections.new("Stylized_Venue")
    scene.collection.children.link(venue_col)

    # -------------------------------------------------------------------------
    # 1. Pastel & Stylized Palette Materials
    # -------------------------------------------------------------------------
    create_color_material("Mat_Grass_Field", (0.52, 0.70, 0.42, 1.0), roughness=0.8) # Pastel Green Lawn
    create_color_material("Mat_Walkway_Path", (0.74, 0.76, 0.84, 1.0), roughness=0.5) # Soft Blue-Gray Road
    create_color_material("Mat_Mosque_Cream", (0.95, 0.93, 0.88, 1.0), roughness=0.3) # Pristine Marble
    create_color_material("Mat_Mosque_Emerald", (0.08, 0.45, 0.30, 1.0), roughness=0.2, metallic=0.2) # Emerald Dome
    create_color_material("Mat_Gold_Accent", (0.95, 0.78, 0.25, 1.0), roughness=0.2, metallic=0.8) # Gold
    create_color_material("Mat_Wood_Trunk", (0.42, 0.28, 0.18, 1.0), roughness=0.7)
    create_color_material("Mat_Foliage_Green1", (0.22, 0.58, 0.26, 1.0), roughness=0.6)
    create_color_material("Mat_Foliage_Green2", (0.35, 0.68, 0.32, 1.0), roughness=0.6)
    create_color_material("Mat_Stall_Wood", (0.85, 0.75, 0.62, 1.0), roughness=0.6)
    create_color_material("Mat_Tent_Blue", (0.20, 0.38, 0.65, 1.0), roughness=0.5)
    create_color_material("Mat_Tent_Teal", (0.30, 0.65, 0.70, 1.0), roughness=0.5)
    create_color_material("Mat_Tent_Coral", (0.88, 0.42, 0.35, 1.0), roughness=0.5)
    create_color_material("Mat_Tent_Yellow", (0.92, 0.75, 0.28, 1.0), roughness=0.5)
    create_color_material("Mat_Dark_Metal", (0.2, 0.2, 0.22, 1.0), roughness=0.4, metallic=0.7)
    create_color_material("Mat_Lamp_Glow", (1.0, 0.95, 0.7, 1.0), roughness=0.1, emission=(1.0, 0.95, 0.7, 1.0))
    create_color_material("Mat_Label_Text", (0.1, 0.1, 0.15, 1.0), roughness=0.3)
    create_color_material("Mat_Water_Cyan", (0.25, 0.65, 0.75, 1.0), roughness=0.1, metallic=0.1)

    # -------------------------------------------------------------------------
    # 2. Main Ground Lawn (Terrain)
    # -------------------------------------------------------------------------
    bpy.ops.mesh.primitive_plane_add(size=250, location=(0, 0, 0))
    ground = bpy.context.active_object
    ground.name = "Venue_Ground_Lawn"
    ground.data.materials.append(bpy.data.materials.get("Mat_Grass_Field"))
    venue_col.objects.link(ground)

    # -------------------------------------------------------------------------
    # 3. Winding Pedestrian Walkway (Pastel Curved Path from Mosque to Field)
    # -------------------------------------------------------------------------
    # Create smooth curved walkway via bezier curve with bevel
    curve_data = bpy.data.curves.new(name="Walkway_Curve", type='CURVE')
    curve_data.dimensions = '3D'
    curve_data.bevel_depth = 3.2 # 6.4m wide road
    curve_data.bevel_resolution = 4
    
    spline = curve_data.splines.new(type='BEZIER')
    # 5 Key control points curving from Mosque -> Stalls -> China Field
    points = [
        (-40.0,  30.0, 0.05), # Near Madrasatus Sunnah
        (  0.0,  25.0, 0.05), # Mosque North Plaza Entrance
        ( 25.0,   5.0, 0.05), # Curve past Food Stalls
        ( 45.0, -15.0, 0.05), # Approaching China Field
        ( 70.0, -35.0, 0.05)  # Entry to Cricket/Sports Turf
    ]
    spline.bezier_points.add(len(points) - 1)
    for i, p in enumerate(points):
        bp = spline.bezier_points[i]
        bp.co = p
        bp.handle_left_type = 'AUTO'
        bp.handle_right_type = 'AUTO'
        
    road_obj = bpy.data.objects.new("Walkway_Road", curve_data)
    road_obj.data.materials.append(bpy.data.materials.get("Mat_Walkway_Path"))
    venue_col.objects.link(road_obj)

    # -------------------------------------------------------------------------
    # 4. Stylized As-Sunnah Mosque Complex (Centerpiece, 60m x 45m x 16m)
    # -------------------------------------------------------------------------
    # Plinth Base
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0.6))
    plinth = bpy.context.active_object
    plinth.name = "Mosque_Base_Plinth"
    plinth.scale = (62.0, 47.0, 1.2)
    apply_transforms(plinth)
    plinth.data.materials.append(bpy.data.materials.get("Mat_Mosque_Cream"))
    venue_col.objects.link(plinth)

    # Main Prayer Hall (Stylized Chamfered Form)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 1.2 + 7.5))
    hall = bpy.context.active_object
    hall.name = "Mosque_Prayer_Hall"
    hall.scale = (58.0, 43.0, 15.0)
    apply_transforms(hall)
    hall.data.materials.append(bpy.data.materials.get("Mat_Mosque_Cream"))
    venue_col.objects.link(hall)

    # Roof Parapet Gold Trim
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 1.2 + 15.0 + 0.4))
    trim = bpy.context.active_object
    trim.scale = (59.2, 44.2, 0.8)
    apply_transforms(trim)
    trim.data.materials.append(bpy.data.materials.get("Mat_Gold_Accent"))
    venue_col.objects.link(trim)

    # Central Grand Dome (Octagonal Drum + Stylized Emerald Dome + Gold Crescent)
    dome_z = 1.2 + 15.8
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=9.0, depth=4.5, location=(0, 0, dome_z + 2.25))
    drum = bpy.context.active_object
    drum.name = "Mosque_Dome_Drum"
    apply_transforms(drum)
    drum.data.materials.append(bpy.data.materials.get("Mat_Mosque_Cream"))
    venue_col.objects.link(drum)

    # Stylized Emerald Dome
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=8.8, location=(0, 0, dome_z + 4.5))
    dome = bpy.context.active_object
    dome.name = "Mosque_Central_Dome"
    dome.scale = (1.0, 1.0, 1.15)
    apply_transforms(dome)
    dome.data.materials.append(bpy.data.materials.get("Mat_Mosque_Emerald"))
    venue_col.objects.link(dome)

    # Golden Finial / Crescent
    bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=0.7, radius2=0.05, depth=4.0, location=(0, 0, dome_z + 4.5 + 8.8*1.15 + 2.0))
    spire = bpy.context.active_object
    spire.data.materials.append(bpy.data.materials.get("Mat_Gold_Accent"))
    venue_col.objects.link(spire)

    # 4 Corner Stylized Minarets (45m Height)
    for mx, my, tag in [(-29.0, -21.5, "SW"), (29.0, -21.5, "SE"), (-29.0, 21.5, "NW"), (29.0, 21.5, "NE")]:
        # Shaft
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=1.8, depth=36.0, location=(mx, my, 18.0))
        shaft = bpy.context.active_object
        shaft.name = f"Minaret_{tag}"
        apply_transforms(shaft)
        shaft.data.materials.append(bpy.data.materials.get("Mat_Mosque_Cream"))
        venue_col.objects.link(shaft)
        
        # Balcony
        bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=2.6, depth=1.0, location=(mx, my, 33.0))
        balc = bpy.context.active_object
        balc.data.materials.append(bpy.data.materials.get("Mat_Gold_Accent"))
        venue_col.objects.link(balc)
        
        # Cupola Dome
        bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=1.6, location=(mx, my, 37.0))
        cupola = bpy.context.active_object
        cupola.scale = (1.0, 1.0, 1.4)
        apply_transforms(cupola)
        cupola.data.materials.append(bpy.data.materials.get("Mat_Mosque_Emerald"))
        venue_col.objects.link(cupola)

    # Floating 3D Text Label over Mosque (Just like reference image!)
    bpy.ops.object.text_add(location=(0, 0, 36.0))
    m_label = bpy.context.active_object
    m_label.name = "Label_Mosque_Complex"
    m_label.data.body = "As-Sunnah Mosque Complex"
    m_label.data.size = 2.2
    m_label.data.extrude = 0.2
    m_label.rotation_euler = (math.radians(65), 0, 0)
    m_label.data.materials.append(bpy.data.materials.get("Mat_Label_Text"))
    venue_col.objects.link(m_label)

    # -------------------------------------------------------------------------
    # 5. Low-Poly Trees along the Pathway (Matching Reference Image)
    # -------------------------------------------------------------------------
    tree_spots = [
        (-48, 38), (-38, 42), (-25, 45), (-10, 43), (12, 41), (28, 36),
        (38, 26), (46, 12), (54, -2), (62, -18), (72, -28),
        (-28, 12), (-36, -5), (-42, -20), (15, -28), (28, -38)
    ]
    for tx, ty in tree_spots:
        create_lowpoly_tree(venue_col, tx, ty, scale=1.1)

    # -------------------------------------------------------------------------
    # 6. Event Tents, Stalls & Food Carts (Matching Reference Image)
    # -------------------------------------------------------------------------
    create_festival_stall(venue_col, x=16.0, y=14.0, rot_z=math.radians(-30), name="Registration & Kit", tent_color_name="Mat_Tent_Blue")
    create_festival_stall(venue_col, x=24.0, y=2.0,  rot_z=math.radians(-45), name="Reunion Refreshments", tent_color_name="Mat_Tent_Coral")
    create_festival_stall(venue_col, x=34.0, y=-12.0, rot_z=math.radians(-40), name="Batch Photo Booth", tent_color_name="Mat_Tent_Teal")
    create_festival_stall(venue_col, x=-18.0, y=28.0, rot_z=math.radians(15),  name="Prayer Washroom & WC", tent_color_name="Mat_Tent_Yellow")

    # Food Truck (Light Blue Van like "Ice Fjord Creamery" in reference)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(38.0, -2.0, 1.4))
    truck = bpy.context.active_object
    truck.name = "Food_Truck_Van"
    truck.scale = (4.5, 2.2, 2.4)
    truck.rotation_euler = (0, 0, math.radians(-25))
    apply_transforms(truck)
    truck.data.materials.append(bpy.data.materials.get("Mat_Tent_Teal"))
    venue_col.objects.link(truck)
    
    # Food Truck Label
    bpy.ops.object.text_add(location=(38.0, -2.0, 3.2))
    t_label = bpy.context.active_object
    t_label.data.body = "Sunvalley Coffee & Snack Truck"
    t_label.data.size = 0.65
    t_label.data.extrude = 0.08
    t_label.rotation_euler = (math.radians(65), 0, math.radians(-25))
    t_label.data.materials.append(bpy.data.materials.get("Mat_Label_Text"))
    venue_col.objects.link(t_label)

    # Street Lamps along the Walkway
    for lx, ly in [(6, 28), (20, 18), (32, 6), (42, -8), (55, -22)]:
        create_street_lamp(venue_col, lx, ly)

    # -------------------------------------------------------------------------
    # 7. China Field / Sports Turf (Boundary preview)
    # -------------------------------------------------------------------------
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=42.0, depth=0.1, location=(85.0, -50.0, 0.02))
    turf = bpy.context.active_object
    turf.name = "China_Field_Turf"
    turf.scale = (1.2, 0.9, 1.0)
    apply_transforms(turf)
    turf.data.materials.append(bpy.data.materials.get("Mat_Foliage_Green1"))
    venue_col.objects.link(turf)
    
    # China Field Floating 3D Text Label
    bpy.ops.object.text_add(location=(85.0, -50.0, 8.0))
    f_label = bpy.context.active_object
    f_label.name = "Label_China_Field"
    f_label.data.body = "China Field (Cricket & Concert Ground)"
    f_label.data.size = 2.0
    f_label.data.extrude = 0.2
    f_label.rotation_euler = (math.radians(65), 0, 0)
    f_label.data.materials.append(bpy.data.materials.get("Mat_Label_Text"))
    venue_col.objects.link(f_label)

    # -------------------------------------------------------------------------
    # 8. Sunlight & Soft Shadow Lighting (Matching Reference Image)
    # -------------------------------------------------------------------------
    sun_data = bpy.data.lights.new(name="Sun_Warm_Key", type='SUN')
    sun_data.energy = 3.8
    sun_data.color = (1.0, 0.98, 0.92) # Clean warm daylight
    sun_obj = bpy.data.objects.new(name="Sun_Warm_Key", object_data=sun_data)
    sun_obj.location = (60, -80, 100)
    sun_obj.rotation_euler = (math.radians(48), math.radians(12), math.radians(-30))
    venue_col.objects.link(sun_obj)

    # -------------------------------------------------------------------------
    # 9. Camera Setup (Isometric 3/4 Bird's Eye Angle Matching Reference)
    # -------------------------------------------------------------------------
    cam_data = bpy.data.cameras.new(name="Camera_Isometric_View")
    cam_data.lens = 50.0
    cam_data.clip_start = 1.0
    cam_data.clip_end = 1000.0
    cam_obj = bpy.data.objects.new(name="Camera_Isometric_View", object_data=cam_data)
    cam_obj.location = (85.0, -115.0, 95.0)
    cam_obj.rotation_euler = (math.radians(52), 0, math.radians(38))
    venue_col.objects.link(cam_obj)
    scene.camera = cam_obj

    # Render settings
    scene.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items] else 'BLENDER_EEVEE'
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.render.image_settings.file_format = 'PNG'

    # -------------------------------------------------------------------------
    # 10. Save .blend, Export .glb and Render Image
    # -------------------------------------------------------------------------
    workspace_dir = "/home/mahmud-hasan/Naims Project/Reunion Event Vanue Map"
    models_dir = os.path.join(workspace_dir, "models")
    renders_dir = os.path.join(workspace_dir, "renders")
    os.makedirs(models_dir, exist_ok=True)
    os.makedirs(renders_dir, exist_ok=True)

    blend_file = os.path.join(models_dir, "reunion_stylized_venue.blend")
    glb_file = os.path.join(models_dir, "reunion_stylized_venue.glb")
    render_file = os.path.join(renders_dir, "stylized_venue_hero_render.png")

    bpy.ops.wm.save_as_mainfile(filepath=blend_file)
    print(f"[SUCCESS] Saved .blend: {blend_file}")

    bpy.ops.export_scene.gltf(
        filepath=glb_file,
        export_format='GLB',
        use_selection=False,
        export_apply=True,
        export_materials='EXPORT',
        export_cameras=True,
        export_lights=True
    )
    print(f"[SUCCESS] Exported Web 3D GLB: {glb_file}")

    scene.render.filepath = render_file
    bpy.ops.render.render(write_still=True)
    print(f"[SUCCESS] Rendered Image: {render_file}")

if __name__ == "__main__":
    build_scene()
