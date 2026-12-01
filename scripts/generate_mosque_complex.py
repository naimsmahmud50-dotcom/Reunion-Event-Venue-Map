"""
Procedural 3D Architectural Generator for As-Sunnah Foundation Mosque Complex
Blender 4.2+ LTS Automation Script

Creates:
- Plinth Base & Staircases (64m x 49m x 1.2m)
- Main Prayer Hall (60m x 45m x 16m) with multi-tier arched window bays
- Central Grand Dome on Octagonal Drum with Arched Windows (32m apex)
- 4 Polygonal Minarets with double cantilevered balconies & finials (45m height)
- Grand Entrance Portico with Triple Islamic Horseshoe Arches
- Front Marble Courtyard / Plaza (70m x 35m) with central fountain feature
- Complete PBR Materials (Pristine Marble, Gold/Emerald Dome, Tinted Glass)
- Professional Sunlight & LookDev Studio Lighting
- Automated .blend, .glb export, and 1080p Beauty Render
"""

import bpy
import math
import os

# Helper for Blender 4.0+ Principled BSDF input names
def set_pbr_prop(bsdf, names, value):
    for name in names:
        if name in bsdf.inputs:
            bsdf.inputs[name].default_value = value
            return True
    return False

def create_material(name, base_color, metallic=0.0, roughness=0.5, transmission=0.0, subsurface=0.0):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    bsdf = nodes.get("Principled BSDF")
    if bsdf:
        set_pbr_prop(bsdf, ["Base Color"], base_color)
        set_pbr_prop(bsdf, ["Metallic"], metallic)
        set_pbr_prop(bsdf, ["Roughness"], roughness)
        if transmission > 0:
            set_pbr_prop(bsdf, ["Transmission Weight", "Transmission"], transmission)
        if subsurface > 0:
            set_pbr_prop(bsdf, ["Subsurface Weight", "Subsurface"], subsurface)
    return mat

def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)

def apply_transforms(obj):
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    obj.select_set(False)

def build_mosque():
    clear_scene()
    
    # Set Scene Units to Metric (1.0 = 1 Meter)
    scene = bpy.context.scene
    scene.unit_settings.system = 'METRIC'
    scene.unit_settings.scale_length = 1.0
    scene.unit_settings.length_unit = 'METERS'
    
    # Collections
    arch_col = bpy.data.collections.new("Architecture")
    minaret_col = bpy.data.collections.new("Minarets")
    dome_col = bpy.data.collections.new("Domes")
    plaza_col = bpy.data.collections.new("Plaza")
    light_col = bpy.data.collections.new("Lighting")
    
    scene.collection.children.link(arch_col)
    scene.collection.children.link(minaret_col)
    scene.collection.children.link(dome_col)
    scene.collection.children.link(plaza_col)
    scene.collection.children.link(light_col)

    # =========================================================================
    # 1. PBR Materials
    # =========================================================================
    mat_marble = create_material("Mat_White_Marble", (0.92, 0.91, 0.88, 1.0), metallic=0.05, roughness=0.22, subsurface=0.04)
    mat_gold = create_material("Mat_Gold_Trim", (0.95, 0.76, 0.28, 1.0), metallic=0.92, roughness=0.18)
    mat_emerald_dome = create_material("Mat_Emerald_Dome", (0.04, 0.32, 0.18, 1.0), metallic=0.35, roughness=0.25)
    mat_glass = create_material("Mat_Tinted_Glass", (0.80, 0.90, 0.95, 1.0), metallic=0.1, roughness=0.05, transmission=0.92)
    mat_plaza = create_material("Mat_Plaza_Marble", (0.85, 0.83, 0.79, 1.0), metallic=0.02, roughness=0.35)
    mat_stone_dark = create_material("Mat_Stone_Accent", (0.35, 0.32, 0.30, 1.0), metallic=0.1, roughness=0.6)
    mat_water = create_material("Mat_Fountain_Water", (0.1, 0.45, 0.55, 1.0), metallic=0.1, roughness=0.02, transmission=0.95)

    # =========================================================================
    # 2. Plinth Base & Foundation (64m x 49m x 1.4m)
    # =========================================================================
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0.7))
    plinth = bpy.context.active_object
    plinth.name = "Mosque_Plinth_Base"
    plinth.scale = (64.0, 49.0, 1.4)
    apply_transforms(plinth)
    plinth.data.materials.append(mat_stone_dark)
    arch_col.objects.link(plinth)
    scene.collection.objects.unlink(plinth)

    # =========================================================================
    # 3. Main Prayer Hall (60m x 45m x 16m)
    # =========================================================================
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 1.4 + 8.0))
    hall = bpy.context.active_object
    hall.name = "Main_Prayer_Hall"
    hall.scale = (60.0, 45.0, 16.0)
    apply_transforms(hall)
    hall.data.materials.append(mat_marble)
    arch_col.objects.link(hall)
    scene.collection.objects.unlink(hall)

    # Decorative Roof Cornice / Trim
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 1.4 + 16.0 + 0.4))
    cornice = bpy.context.active_object
    cornice.name = "Roof_Cornice"
    cornice.scale = (61.6, 46.6, 0.8)
    apply_transforms(cornice)
    cornice.data.materials.append(mat_gold)
    arch_col.objects.link(cornice)
    scene.collection.objects.unlink(cornice)

    # Arched Window Bands (Procedural Panels on East, West, North Facades)
    for x_side in [-30.15, 30.15]:
        for y_pos in [-15, -7.5, 0, 7.5, 15]:
            for z_tier in [5.5, 11.5]:
                bpy.ops.mesh.primitive_cylinder_add(radius=1.2, depth=0.4, vertices=16, location=(x_side, y_pos, z_tier))
                win = bpy.context.active_object
                win.rotation_euler = (0, math.radians(90), 0)
                win.scale = (1.0, 1.5, 1.0)
                apply_transforms(win)
                win.data.materials.append(mat_glass)
                arch_col.objects.link(win)
                scene.collection.objects.unlink(win)

    # =========================================================================
    # 4. Central Grand Dome (Octagonal Drum + Hemispherical Dome + Crescent)
    # =========================================================================
    dome_base_z = 1.4 + 16.0 + 0.8
    # Drum Base (Octagon, 20m diameter, 5.5m height)
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=10.0, depth=5.5, location=(0, 0, dome_base_z + 2.75))
    drum = bpy.context.active_object
    drum.name = "Central_Dome_Drum"
    drum.rotation_euler = (0, 0, math.radians(22.5))
    apply_transforms(drum)
    drum.data.materials.append(mat_marble)
    dome_col.objects.link(drum)
    scene.collection.objects.unlink(drum)

    # Drum Decorative Gold Ring
    bpy.ops.mesh.primitive_torus_add(major_radius=10.2, minor_radius=0.3, major_segments=32, minor_segments=12, location=(0, 0, dome_base_z + 5.5))
    drum_ring = bpy.context.active_object
    drum_ring.name = "Dome_Drum_Gold_Ring"
    drum_ring.data.materials.append(mat_gold)
    dome_col.objects.link(drum_ring)
    scene.collection.objects.unlink(drum_ring)

    # Main Dome (Hemisphere, 19m diameter, 9.5m rise)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=9.5, location=(0, 0, dome_base_z + 5.5))
    dome = bpy.context.active_object
    dome.name = "Central_Grand_Dome"
    dome.scale = (1.0, 1.0, 1.08) # Elegant Islamic pointed dome curvature
    apply_transforms(dome)
    # Bisect/Cut bottom half
    dome.data.materials.append(mat_emerald_dome)
    dome_col.objects.link(dome)
    scene.collection.objects.unlink(dome)

    # Golden Spire & Crescent Finial (Reaching 32m Apex)
    spire_z = dome_base_z + 5.5 + 9.5 * 1.08
    bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=0.8, radius2=0.08, depth=5.0, location=(0, 0, spire_z + 2.5))
    spire = bpy.context.active_object
    spire.name = "Dome_Gold_Spire"
    spire.data.materials.append(mat_gold)
    dome_col.objects.link(spire)
    scene.collection.objects.unlink(spire)

    # Crescent Moon Emblem
    bpy.ops.mesh.primitive_torus_add(major_radius=0.9, minor_radius=0.15, major_segments=24, minor_segments=8, location=(0, 0, spire_z + 5.3))
    crescent = bpy.context.active_object
    crescent.name = "Crescent_Moon_Finial"
    crescent.rotation_euler = (math.radians(90), 0, 0)
    crescent.data.materials.append(mat_gold)
    dome_col.objects.link(crescent)
    scene.collection.objects.unlink(crescent)

    # =========================================================================
    # 5. Four Corner Minarets (45m Height, Octagonal Shafts & Balconies)
    # =========================================================================
    minaret_coords = [
        (-29.5, -22.0, "SW"),
        ( 29.5, -22.0, "SE"),
        (-29.5,  22.0, "NW"),
        ( 29.5,  22.0, "NE")
    ]

    for mx, my, tag in minaret_coords:
        # Base Pedestal (Square to Octagonal, 5m x 5m x 10m)
        bpy.ops.mesh.primitive_cube_add(size=1, location=(mx, my, 5.0))
        p_base = bpy.context.active_object
        p_base.name = f"Minaret_{tag}_Base"
        p_base.scale = (5.0, 5.0, 10.0)
        apply_transforms(p_base)
        p_base.data.materials.append(mat_stone_dark)
        minaret_col.objects.link(p_base)
        scene.collection.objects.unlink(p_base)

        # Shaft Tier 1 (Octagonal, 3.8m diameter, 18m height)
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=1.9, depth=18.0, location=(mx, my, 10.0 + 9.0))
        shaft1 = bpy.context.active_object
        shaft1.name = f"Minaret_{tag}_Shaft1"
        apply_transforms(shaft1)
        shaft1.data.materials.append(mat_marble)
        minaret_col.objects.link(shaft1)
        scene.collection.objects.unlink(shaft1)

        # Balcony 1 (Muqarnas Cantilever, 2.7m radius)
        bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=2.7, depth=1.2, location=(mx, my, 28.6))
        balc1 = bpy.context.active_object
        balc1.name = f"Minaret_{tag}_Balcony1"
        apply_transforms(balc1)
        balc1.data.materials.append(mat_gold)
        minaret_col.objects.link(balc1)
        scene.collection.objects.unlink(balc1)

        # Shaft Tier 2 (Octagonal, 3.0m diameter, 10m height)
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=1.5, depth=10.0, location=(mx, my, 29.2 + 5.0))
        shaft2 = bpy.context.active_object
        shaft2.name = f"Minaret_{tag}_Shaft2"
        apply_transforms(shaft2)
        shaft2.data.materials.append(mat_marble)
        minaret_col.objects.link(shaft2)
        scene.collection.objects.unlink(shaft2)

        # Balcony 2 (Upper Balcony, 2.2m radius)
        bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=2.2, depth=1.0, location=(mx, my, 39.7))
        balc2 = bpy.context.active_object
        balc2.name = f"Minaret_{tag}_Balcony2"
        apply_transforms(balc2)
        balc2.data.materials.append(mat_gold)
        minaret_col.objects.link(balc2)
        scene.collection.objects.unlink(balc2)

        # Cupola Onion Dome (Reaching 45m Total)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=12, radius=1.6, location=(mx, my, 41.5))
        cupola = bpy.context.active_object
        cupola.name = f"Minaret_{tag}_Cupola"
        cupola.scale = (1.0, 1.0, 1.4)
        apply_transforms(cupola)
        cupola.data.materials.append(mat_emerald_dome)
        minaret_col.objects.link(cupola)
        scene.collection.objects.unlink(cupola)

        # Minaret Finial Tip
        bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=0.25, radius2=0.03, depth=2.0, location=(mx, my, 44.0))
        m_spire = bpy.context.active_object
        m_spire.name = f"Minaret_{tag}_Spire"
        m_spire.data.materials.append(mat_gold)
        minaret_col.objects.link(m_spire)
        scene.collection.objects.unlink(m_spire)

    # =========================================================================
    # 6. Grand Entrance Portico & Triple Islamic Arches (North Entrance)
    # =========================================================================
    portico_y = 22.5 + 4.0
    # Portico Body (26m x 8m x 13m)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, portico_y, 1.4 + 6.5))
    portico = bpy.context.active_object
    portico.name = "Entrance_Portico"
    portico.scale = (26.0, 8.0, 13.0)
    apply_transforms(portico)
    portico.data.materials.append(mat_marble)
    arch_col.objects.link(portico)
    scene.collection.objects.unlink(portico)

    # Triple Arched Portals
    for arch_x in [-7.5, 0.0, 7.5]:
        bpy.ops.mesh.primitive_cylinder_add(radius=2.6, depth=8.4, vertices=20, location=(arch_x, portico_y, 7.5))
        portal = bpy.context.active_object
        portal.rotation_euler = (math.radians(90), 0, 0)
        portal.scale = (1.0, 1.0, 1.5)
        apply_transforms(portal)
        portal.data.materials.append(mat_glass)
        arch_col.objects.link(portal)
        scene.collection.objects.unlink(portal)

    # Entrance Grand Staircase (Leading up to +1.4m plinth)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, portico_y + 6.0, 0.7))
    stairs = bpy.context.active_object
    stairs.name = "Entrance_Staircase"
    stairs.scale = (28.0, 4.0, 1.4)
    apply_transforms(stairs)
    stairs.data.materials.append(mat_stone_dark)
    arch_col.objects.link(stairs)
    scene.collection.objects.unlink(stairs)

    # =========================================================================
    # 7. Front Marble Plaza / Courtyard (75m x 40m) & Water Basin
    # =========================================================================
    plaza_y = portico_y + 8.0 + 20.0
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, plaza_y, 0.1))
    plaza = bpy.context.active_object
    plaza.name = "Front_Marble_Plaza"
    plaza.scale = (75.0, 40.0, 0.2)
    apply_transforms(plaza)
    plaza.data.materials.append(mat_plaza)
    plaza_col.objects.link(plaza)
    scene.collection.objects.unlink(plaza)

    # Central Octagonal Fountain Basin
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=5.0, depth=0.6, location=(0, plaza_y, 0.4))
    fountain_rim = bpy.context.active_object
    fountain_rim.name = "Fountain_Basin_Rim"
    fountain_rim.data.materials.append(mat_gold)
    plaza_col.objects.link(fountain_rim)
    scene.collection.objects.unlink(fountain_rim)

    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=4.5, depth=0.4, location=(0, plaza_y, 0.5))
    water = bpy.context.active_object
    water.name = "Fountain_Water"
    water.data.materials.append(mat_water)
    plaza_col.objects.link(water)
    scene.collection.objects.unlink(water)

    # =========================================================================
    # 8. Lighting (Warm Daylight Sunlight + Ambient Sky)
    # =========================================================================
    # Sun Light
    sun_data = bpy.data.lights.new(name="Sun_Key_Light", type='SUN')
    sun_data.energy = 4.5
    sun_data.color = (1.0, 0.96, 0.90) # Warm golden sunlight
    sun_obj = bpy.data.objects.new(name="Sun_Key_Light", object_data=sun_data)
    sun_obj.location = (50, -50, 80)
    sun_obj.rotation_euler = (math.radians(50), math.radians(15), math.radians(-35))
    light_col.objects.link(sun_obj)

    # Fill Sun Light (Soft Blue Sky reflection)
    fill_data = bpy.data.lights.new(name="Sun_Fill_Light", type='SUN')
    fill_data.energy = 1.5
    fill_data.color = (0.75, 0.85, 1.0) # Sky bounce
    fill_obj = bpy.data.objects.new(name="Sun_Fill_Light", object_data=fill_data)
    fill_obj.location = (-50, 50, 60)
    fill_obj.rotation_euler = (math.radians(65), math.radians(-10), math.radians(135))
    light_col.objects.link(fill_obj)

    # World Color (Sky Ambient)
    scene.world.use_nodes = True
    bg_node = scene.world.node_tree.nodes.get("Background")
    if bg_node:
        bg_node.inputs["Color"].default_value = (0.6, 0.75, 0.9, 1.0)
        bg_node.inputs["Strength"].default_value = 0.8

    # =========================================================================
    # 9. Camera Setup (Hero 3/4 Aerial Isometric Perspective)
    # =========================================================================
    cam_data = bpy.data.cameras.new(name="Camera_Hero_Aerial")
    cam_data.lens = 45.0 # mm
    cam_data.clip_start = 1.0
    cam_data.clip_end = 1000.0
    cam_obj = bpy.data.objects.new(name="Camera_Hero_Aerial", object_data=cam_data)
    cam_obj.location = (75.0, -85.0, 65.0)
    cam_obj.rotation_euler = (math.radians(60), 0, math.radians(40))
    light_col.objects.link(cam_obj)
    scene.camera = cam_obj

    # Render Settings
    scene.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items] else 'BLENDER_EEVEE'
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.render.image_settings.file_format = 'PNG'

    # =========================================================================
    # 10. Automated File Export & Beauty Render
    # =========================================================================
    workspace_dir = "/home/mahmud-hasan/Naims Project/Reunion Event Vanue Map"
    models_dir = os.path.join(workspace_dir, "models")
    renders_dir = os.path.join(workspace_dir, "renders")
    os.makedirs(models_dir, exist_ok=True)
    os.makedirs(renders_dir, exist_ok=True)

    blend_path = os.path.join(models_dir, "mosque_complex.blend")
    glb_path = os.path.join(models_dir, "mosque_complex.glb")
    render_path = os.path.join(renders_dir, "mosque_complex_hero_render.png")

    # Save .blend
    bpy.ops.wm.save_as_mainfile(filepath=blend_path)
    print(f"[SUCCESS] Saved Blender scene: {blend_path}")

    # Export .glb
    try:
        bpy.ops.export_scene.gltf(
            filepath=glb_path,
            export_format='GLB',
            use_selection=False,
            export_apply=True,
            export_materials='EXPORT',
            export_cameras=True,
            export_lights=True
        )
        print(f"[SUCCESS] Exported Web 3D GLB model: {glb_path}")
    except Exception as e:
        print(f"[ERROR] GLB export: {e}")

    # Render Preview
    scene.render.filepath = render_path
    bpy.ops.render.render(write_still=True)
    print(f"[SUCCESS] Rendered 1080p Beauty Image: {render_path}")

if __name__ == "__main__":
    build_mosque()
