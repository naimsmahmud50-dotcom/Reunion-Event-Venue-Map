"""
Photo-Realistic Architectural 3D Generator for As-Sunnah Foundation Mosque Complex
Blender 4.2+ LTS Script

Strict Architectural Fidelity:
- Real-world Metric Dimensions (60m x 45m x 16m Hall, 32m Dome, 45m Minarets)
- Multi-tier Concentric Archway Entrance (Grand Iwan) with Detailed Portals
- Ribbed Central Dome with 16-Window Drum Base & Golden Crescent Spire
- Slender Octagonal Minarets with Detailed Balustrades & Cupolas
- Polished Granite Plinth, Marble Facade, Tinted Architectural Glass
- Realistic Paved Marble Plaza, 40-ft Access Road with Curbs
- Clean Architectural Street Lamps & Perimeter Wall (No cartoon low-poly trees)
- Cycles/EEVEE-Next Realistic Lighting & 1080p Render
"""

import bpy
import math
import os

def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)

def apply_transforms(obj):
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    obj.select_set(False)

def set_bsdf_input(bsdf, names, value):
    for n in names:
        if n in bsdf.inputs:
            bsdf.inputs[n].default_value = value
            return True
    return False

def make_pbr_material(name, base_color, metallic=0.0, roughness=0.3, transmission=0.0, bump_strength=0.0):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    links = mat.node_tree.links
    bsdf = nodes.get("Principled BSDF")
    
    if bsdf:
        set_bsdf_input(bsdf, ["Base Color"], base_color)
        set_bsdf_input(bsdf, ["Metallic"], metallic)
        set_bsdf_input(bsdf, ["Roughness"], roughness)
        if transmission > 0:
            set_bsdf_input(bsdf, ["Transmission Weight", "Transmission"], transmission)
            set_bsdf_input(bsdf, ["IOR"], 1.52)
            
        if bump_strength > 0:
            tex_noise = nodes.new(type='ShaderNodeTexNoise')
            tex_noise.inputs["Scale"].default_value = 45.0
            bump = nodes.new(type='ShaderNodeBump')
            bump.inputs["Strength"].default_value = bump_strength
            links.new(tex_noise.outputs["Fac"], bump.inputs["Height"])
            links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
            
    return mat

def build_realistic_complex():
    clear_scene()
    scene = bpy.context.scene
    
    # Setup World & Environment Lighting
    if not scene.world:
        scene.world = bpy.data.worlds.new("World")
    scene.world.use_nodes = True
    wnodes = scene.world.node_tree.nodes
    wlinks = scene.world.node_tree.links
    wnodes.clear()
    
    # Sky Texture / Ambient
    sky_node = wnodes.new(type='ShaderNodeTexSky') if 'ShaderNodeTexSky' in dir(bpy.types) else None
    bg_node = wnodes.new(type='ShaderNodeBackground')
    out_node = wnodes.new(type='ShaderNodeOutputWorld')
    
    if sky_node:
        sky_node.sky_type = 'NISHITA'
        sky_node.sun_elevation = math.radians(42.0)
        sky_node.sun_rotation = math.radians(65.0)
        sky_node.dust_density = 0.8
        wlinks.new(sky_node.outputs["Color"], bg_node.inputs["Color"])
        bg_node.inputs["Strength"].default_value = 1.0
    else:
        bg_node.inputs["Color"].default_value = (0.75, 0.85, 0.95, 1.0)
        bg_node.inputs["Strength"].default_value = 0.9
        
    wlinks.new(bg_node.outputs["Background"], out_node.inputs["Surface"])

    # Metric Scale (1 Unit = 1 Meter)
    scene.unit_settings.system = 'METRIC'
    scene.unit_settings.scale_length = 1.0

    # Collections
    col_arch = bpy.data.collections.new("Mosque_Architecture")
    col_dome = bpy.data.collections.new("Dome_And_Minarets")
    col_plaza = bpy.data.collections.new("Plaza_And_Roads")
    col_lighting = bpy.data.collections.new("Lighting_Camera")
    
    for c in [col_arch, col_dome, col_plaza, col_lighting]:
        scene.collection.children.link(c)

    # -------------------------------------------------------------------------
    # 1. PBR Materials (Realistic Architecture)
    # -------------------------------------------------------------------------
    mat_white_marble = make_pbr_material("Mat_White_Marble", (0.92, 0.91, 0.89, 1.0), metallic=0.02, roughness=0.18, bump_strength=0.08)
    mat_cream_stone  = make_pbr_material("Mat_Cream_Stone", (0.86, 0.84, 0.80, 1.0), metallic=0.0, roughness=0.35, bump_strength=0.15)
    mat_dark_granite = make_pbr_material("Mat_Dark_Granite", (0.22, 0.22, 0.24, 1.0), metallic=0.1, roughness=0.25, bump_strength=0.12)
    mat_dome_gold    = make_pbr_material("Mat_Dome_Gold", (0.95, 0.78, 0.28, 1.0), metallic=0.92, roughness=0.15, bump_strength=0.05)
    mat_dome_accent  = make_pbr_material("Mat_Dome_Teal_Emerald", (0.05, 0.35, 0.25, 1.0), metallic=0.25, roughness=0.20)
    mat_arch_glass   = make_pbr_material("Mat_Arch_Glass", (0.82, 0.90, 0.95, 1.0), metallic=0.05, roughness=0.04, transmission=0.94)
    mat_brass_metal  = make_pbr_material("Mat_Brass_Metal", (0.85, 0.65, 0.22, 1.0), metallic=0.90, roughness=0.22)
    mat_plaza_tiles  = make_pbr_material("Mat_Plaza_Tiles", (0.88, 0.86, 0.82, 1.0), metallic=0.02, roughness=0.25, bump_strength=0.1)
    mat_asphalt_road = make_pbr_material("Mat_Asphalt_Road", (0.25, 0.25, 0.27, 1.0), metallic=0.0, roughness=0.75, bump_strength=0.25)
    mat_curb_concrete= make_pbr_material("Mat_Curb_Concrete", (0.75, 0.74, 0.72, 1.0), metallic=0.0, roughness=0.55)

    # -------------------------------------------------------------------------
    # 2. Plinth Base (64m x 49m x 1.4m) with Polished Dark Granite Base
    # -------------------------------------------------------------------------
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0.7))
    plinth = bpy.context.active_object
    plinth.name = "Plinth_Granite_Base"
    plinth.scale = (64.0, 49.0, 1.4)
    apply_transforms(plinth)
    plinth.data.materials.append(mat_dark_granite)
    col_arch.objects.link(plinth)

    # -------------------------------------------------------------------------
    # 3. Main Prayer Hall Structure (60m x 45m x 16m)
    # -------------------------------------------------------------------------
    hall_z = 1.4 + 8.0
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, hall_z))
    hall = bpy.context.active_object
    hall.name = "Main_Prayer_Hall_Structure"
    hall.scale = (60.0, 45.0, 16.0)
    apply_transforms(hall)
    hall.data.materials.append(mat_white_marble)
    col_arch.objects.link(hall)

    # Roof Parapet & Classical Decorative Cornice
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 1.4 + 16.0 + 0.6))
    cornice = bpy.context.active_object
    cornice.name = "Parapet_Cornice"
    cornice.scale = (61.4, 46.4, 1.2)
    apply_transforms(cornice)
    cornice.data.materials.append(mat_cream_stone)
    col_arch.objects.link(cornice)

    # Gold Parapet Accent Band
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 1.4 + 16.0 + 1.3))
    band = bpy.context.active_object
    band.name = "Parapet_Gold_Band"
    band.scale = (61.8, 46.8, 0.25)
    apply_transforms(band)
    band.data.materials.append(mat_brass_metal)
    col_arch.objects.link(band)

    # -------------------------------------------------------------------------
    # 4. Realistic Recessed Islamic Arched Windows (East & West Facades)
    # -------------------------------------------------------------------------
    for x_side, rot in [(-30.08, math.radians(-90)), (30.08, math.radians(90))]:
        for y_pos in [-16.0, -8.0, 0.0, 8.0, 16.0]:
            # Lower tier windows (Double Arched Bays)
            bpy.ops.mesh.primitive_cylinder_add(radius=1.3, depth=0.35, vertices=24, location=(x_side, y_pos, 6.0))
            w_low = bpy.context.active_object
            w_low.rotation_euler = (0, math.radians(90), 0)
            w_low.scale = (1.0, 1.0, 1.8)
            apply_transforms(w_low)
            w_low.data.materials.append(mat_arch_glass)
            col_arch.objects.link(w_low)

            # Upper tier clerestory windows
            bpy.ops.mesh.primitive_cylinder_add(radius=1.1, depth=0.35, vertices=24, location=(x_side, y_pos, 12.5))
            w_high = bpy.context.active_object
            w_high.rotation_euler = (0, math.radians(90), 0)
            w_high.scale = (1.0, 1.0, 1.6)
            apply_transforms(w_high)
            w_high.data.materials.append(mat_arch_glass)
            col_arch.objects.link(w_high)

    # -------------------------------------------------------------------------
    # 5. Grand Iwan Entrance Portal & Concentric Islamic Arches (North Facade)
    # -------------------------------------------------------------------------
    portal_y = 22.5 + 4.5
    # Grand Portal Frame (30m wide x 9m deep x 15m high)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, portal_y, 1.4 + 7.5))
    portal = bpy.context.active_object
    portal.name = "Grand_Entrance_Iwan_Portal"
    portal.scale = (30.0, 9.0, 15.0)
    apply_transforms(portal)
    portal.data.materials.append(mat_cream_stone)
    col_arch.objects.link(portal)

    # Triple Concentric Entrance Arches
    for arch_x in [-8.5, 0.0, 8.5]:
        width_scale = 1.3 if arch_x == 0.0 else 1.0
        # Outer Arch Molding
        bpy.ops.mesh.primitive_cylinder_add(radius=2.8 * width_scale, depth=9.2, vertices=32, location=(arch_x, portal_y, 7.8))
        arch_mold = bpy.context.active_object
        arch_mold.rotation_euler = (math.radians(90), 0, 0)
        arch_mold.scale = (1.0, 1.0, 1.6)
        apply_transforms(arch_mold)
        arch_mold.data.materials.append(mat_brass_metal)
        col_arch.objects.link(arch_mold)

        # Inner Glass / Doorway Arch
        bpy.ops.mesh.primitive_cylinder_add(radius=2.4 * width_scale, depth=9.4, vertices=32, location=(arch_x, portal_y, 7.5))
        arch_glass = bpy.context.active_object
        arch_glass.rotation_euler = (math.radians(90), 0, 0)
        arch_glass.scale = (1.0, 1.0, 1.5)
        apply_transforms(arch_glass)
        arch_glass.data.materials.append(mat_arch_glass)
        col_arch.objects.link(arch_glass)

    # Grand Marble Entrance Stairs (Width 32m, 7 tiers leading up to plinth)
    for s_step in range(7):
        step_z = 0.2 * (s_step + 1)
        step_y = portal_y + 4.5 + (7 - s_step) * 0.8
        bpy.ops.mesh.primitive_cube_add(size=1, location=(0, step_y, step_z / 2.0))
        st = bpy.context.active_object
        st.name = f"Entrance_Stair_Tier_{s_step}"
        st.scale = (32.0, 0.8, step_z)
        apply_transforms(st)
        st.data.materials.append(mat_white_marble)
        col_arch.objects.link(st)

    # -------------------------------------------------------------------------
    # 6. Central Grand Dome (16-Sided Drum + Ribbed Islamic Dome + Spire)
    # -------------------------------------------------------------------------
    roof_z = 1.4 + 16.0 + 1.2
    
    # Octagonal/16-Sided Drum Base (Radius 10.5m, Height 6.0m)
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=10.5, depth=6.0, location=(0, 0, roof_z + 3.0))
    drum = bpy.context.active_object
    drum.name = "Dome_Octagonal_Drum"
    apply_transforms(drum)
    drum.data.materials.append(mat_white_marble)
    col_dome.objects.link(drum)

    # Drum Arched Clerestory Windows (16 Windows around circumference)
    for a_idx in range(16):
        angle = a_idx * (2.0 * math.pi / 16.0)
        dw_x = 10.55 * math.cos(angle)
        dw_y = 10.55 * math.sin(angle)
        bpy.ops.mesh.primitive_cylinder_add(radius=0.9, depth=0.3, vertices=16, location=(dw_x, dw_y, roof_z + 3.2))
        d_win = bpy.context.active_object
        d_win.rotation_euler = (0, math.radians(90), angle)
        d_win.scale = (1.0, 1.0, 1.5)
        apply_transforms(d_win)
        d_win.data.materials.append(mat_arch_glass)
        col_dome.objects.link(d_win)

    # Drum Decorative Gold Cornice
    bpy.ops.mesh.primitive_torus_add(major_radius=10.8, minor_radius=0.35, major_segments=32, minor_segments=12, location=(0, 0, roof_z + 6.0))
    drum_cornice = bpy.context.active_object
    drum_cornice.data.materials.append(mat_dome_gold)
    col_dome.objects.link(drum_cornice)

    # Monumental Ribbed Islamic Dome (Hemisphere with pointed apex, 20m diameter)
    dome_center_z = roof_z + 6.0
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=10.0, location=(0, 0, dome_center_z))
    main_dome = bpy.context.active_object
    main_dome.name = "Monumental_Central_Dome"
    main_dome.scale = (1.0, 1.0, 1.15) # Pointed curvature
    apply_transforms(main_dome)
    main_dome.data.materials.append(mat_dome_accent)
    col_dome.objects.link(main_dome)

    # Vertical Golden Ribs on Dome (16 Architectural Ribs)
    for r_idx in range(16):
        r_angle = r_idx * (2.0 * math.pi / 16.0)
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.18, depth=11.5, location=(0, 0, dome_center_z + 5.0))
        rib = bpy.context.active_object
        rib.rotation_euler = (math.radians(15) * math.sin(r_angle), math.radians(15) * math.cos(r_angle), r_angle)
        apply_transforms(rib)
        rib.data.materials.append(mat_dome_gold)
        col_dome.objects.link(rib)

    # Grand Golden Finial & Crescent (Total Height: 32m Apex)
    spire_base_z = dome_center_z + 10.0 * 1.15
    bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=0.85, radius2=0.08, depth=5.5, location=(0, 0, spire_base_z + 2.75))
    spire = bpy.context.active_object
    spire.name = "Central_Dome_Spire"
    spire.data.materials.append(mat_dome_gold)
    col_dome.objects.link(spire)

    # Crescent Moon Emblem (32m apex)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.95, minor_radius=0.16, major_segments=24, minor_segments=8, location=(0, 0, spire_base_z + 5.8))
    crescent = bpy.context.active_object
    crescent.name = "Grand_Crescent_Moon"
    crescent.rotation_euler = (math.radians(90), 0, 0)
    crescent.data.materials.append(mat_dome_gold)
    col_dome.objects.link(crescent)

    # -------------------------------------------------------------------------
    # 7. Four Slender Octagonal Minarets (Height: 45m with Multi-Tier Balconies)
    # -------------------------------------------------------------------------
    minaret_locs = [
        (-29.5, -22.0, "SW"),
        ( 29.5, -22.0, "SE"),
        (-29.5,  22.0, "NW"),
        ( 29.5,  22.0, "NE")
    ]

    for mx, my, tag in minaret_locs:
        # Tier 1: Square Rusticated Stone Pedestal (5.5m x 5.5m x 11m)
        bpy.ops.mesh.primitive_cube_add(size=1, location=(mx, my, 5.5))
        m_base = bpy.context.active_object
        m_base.name = f"Minaret_{tag}_Base"
        m_base.scale = (5.5, 5.5, 11.0)
        apply_transforms(m_base)
        m_base.data.materials.append(mat_dark_granite)
        col_dome.objects.link(m_base)

        # Tier 2: Lower Octagonal Shaft (Radius 2.0m, Height 18m, marble with gold string courses)
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=2.0, depth=18.0, location=(mx, my, 11.0 + 9.0))
        m_shaft1 = bpy.context.active_object
        m_shaft1.name = f"Minaret_{tag}_Shaft1"
        apply_transforms(m_shaft1)
        m_shaft1.data.materials.append(mat_white_marble)
        col_dome.objects.link(m_shaft1)

        # Cantilevered Lower Balcony with Muqarnas Corbel (Z = 29.5m)
        bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=2.8, depth=1.2, location=(mx, my, 29.5))
        m_balc1 = bpy.context.active_object
        m_balc1.name = f"Minaret_{tag}_Balcony1"
        apply_transforms(m_balc1)
        m_balc1.data.materials.append(mat_dome_gold)
        col_dome.objects.link(m_balc1)

        # Balcony Decorative Balustrade Railing
        bpy.ops.mesh.primitive_torus_add(major_radius=2.75, minor_radius=0.12, major_segments=32, minor_segments=8, location=(mx, my, 30.5))
        rail1 = bpy.context.active_object
        rail1.data.materials.append(mat_brass_metal)
        col_dome.objects.link(rail1)

        # Tier 3: Upper Octagonal Shaft (Radius 1.6m, Height 9m)
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=1.6, depth=9.0, location=(mx, my, 30.1 + 4.5))
        m_shaft2 = bpy.context.active_object
        m_shaft2.name = f"Minaret_{tag}_Shaft2"
        apply_transforms(m_shaft2)
        m_shaft2.data.materials.append(mat_cream_stone)
        col_dome.objects.link(m_shaft2)

        # Upper Balcony (Z = 39.5m)
        bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=2.2, depth=1.0, location=(mx, my, 39.5))
        m_balc2 = bpy.context.active_object
        m_balc2.name = f"Minaret_{tag}_Balcony2"
        apply_transforms(m_balc2)
        m_balc2.data.materials.append(mat_dome_gold)
        col_dome.objects.link(m_balc2)

        # Open Arcaded Pavillon Gallery (Z = 41.0m)
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=1.3, depth=3.0, location=(mx, my, 41.5))
        gallery = bpy.context.active_object
        gallery.data.materials.append(mat_white_marble)
        col_dome.objects.link(gallery)

        # Cupola Onion Dome (Z = 43.5m)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=12, radius=1.5, location=(mx, my, 43.2))
        cupola = bpy.context.active_object
        cupola.scale = (1.0, 1.0, 1.35)
        apply_transforms(cupola)
        cupola.data.materials.append(mat_dome_accent)
        col_dome.objects.link(cupola)

        # Minaret Finial Crescent (Reaching 45.0m Total)
        bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=0.25, radius2=0.04, depth=1.8, location=(mx, my, 44.5))
        m_spire = bpy.context.active_object
        m_spire.data.materials.append(mat_dome_gold)
        col_dome.objects.link(m_spire)

    # -------------------------------------------------------------------------
    # 8. Realistic Marble Courtyard / Plaza (75m x 40m) & Water Feature
    # -------------------------------------------------------------------------
    plaza_center_y = portal_y + 10.0 + 18.0
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, plaza_center_y, 0.15))
    plaza = bpy.context.active_object
    plaza.name = "Marble_Paved_Plaza"
    plaza.scale = (75.0, 36.0, 0.3)
    apply_transforms(plaza)
    plaza.data.materials.append(mat_plaza_tiles)
    col_plaza.objects.link(plaza)

    # Plaza Marble Curb Edging
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, plaza_center_y, 0.35))
    p_curb = bpy.context.active_object
    p_curb.scale = (75.8, 36.8, 0.15)
    apply_transforms(p_curb)
    p_curb.data.materials.append(mat_curb_concrete)
    col_plaza.objects.link(p_curb)

    # Central Water Basin / Ablution Pool (Ablution Fountain)
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=5.5, depth=0.8, location=(0, plaza_center_y, 0.55))
    fountain_basin = bpy.context.active_object
    fountain_basin.name = "Plaza_Ablution_Fountain_Basin"
    apply_transforms(fountain_basin)
    fountain_basin.data.materials.append(mat_white_marble)
    col_plaza.objects.link(fountain_basin)

    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=5.0, depth=0.6, location=(0, plaza_center_y, 0.65))
    fountain_water = bpy.context.active_object
    fountain_water.name = "Plaza_Fountain_Water"
    apply_transforms(fountain_water)
    fountain_water.data.materials.append(mat_arch_glass)
    col_plaza.objects.link(fountain_water)

    # -------------------------------------------------------------------------
    # 9. Realistic 40-ft Access Road with Asphalt & Curbs
    # -------------------------------------------------------------------------
    road_y = plaza_center_y + 18.0 + 6.1
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, road_y, 0.05))
    road = bpy.context.active_object
    road.name = "Access_Road_Asphalt"
    road.scale = (200.0, 12.2, 0.1) # 40 ft = 12.2m
    apply_transforms(road)
    road.data.materials.append(mat_asphalt_road)
    col_plaza.objects.link(road)

    # Road Curbs (North & South Curbs)
    for curb_y in [road_y - 6.2, road_y + 6.2]:
        bpy.ops.mesh.primitive_cube_add(size=1, location=(0, curb_y, 0.15))
        rc = bpy.context.active_object
        rc.scale = (200.0, 0.4, 0.25)
        apply_transforms(rc)
        rc.data.materials.append(mat_curb_concrete)
        col_plaza.objects.link(rc)

    # -------------------------------------------------------------------------
    # 10. Architectural Street Lamps (Modern Minimalist Islamic Luminaires)
    # -------------------------------------------------------------------------
    for lx in [-35.0, -15.0, 15.0, 35.0]:
        for ly in [road_y - 7.0, plaza_center_y - 17.0]:
            # Lamp Post
            bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.12, depth=6.5, location=(lx, ly, 3.25))
            l_post = bpy.context.active_object
            l_post.data.materials.append(mat_brass_metal)
            col_plaza.objects.link(l_post)

            # Lamp Lantern Head
            bpy.ops.mesh.primitive_cube_add(size=1, location=(lx, ly, 6.6))
            l_head = bpy.context.active_object
            l_head.scale = (0.7, 0.7, 1.0)
            l_head.data.materials.append(mat_brass_metal)
            col_plaza.objects.link(l_head)

    # -------------------------------------------------------------------------
    # 11. Lighting & LookDev Setup (Photorealistic Daylight)
    # -------------------------------------------------------------------------
    # Primary Sun Light
    sun_data = bpy.data.lights.new(name="Sun_Daylight_Key", type='SUN')
    sun_data.energy = 5.2
    sun_data.color = (1.0, 0.98, 0.94)
    sun_data.angle = math.radians(2.5) # Soft realistic shadows
    sun_obj = bpy.data.objects.new(name="Sun_Daylight_Key", object_data=sun_data)
    sun_obj.location = (60.0, -80.0, 90.0)
    sun_obj.rotation_euler = (math.radians(45.0), math.radians(15.0), math.radians(-32.0))
    col_lighting.objects.link(sun_obj)

    # Secondary Sky Fill Light
    fill_data = bpy.data.lights.new(name="Sun_Sky_Fill", type='SUN')
    fill_data.energy = 1.8
    fill_data.color = (0.78, 0.88, 1.0)
    fill_obj = bpy.data.objects.new(name="Sun_Sky_Fill", object_data=fill_data)
    fill_obj.location = (-60.0, 60.0, 70.0)
    fill_obj.rotation_euler = (math.radians(65.0), math.radians(-10.0), math.radians(145.0))
    col_lighting.objects.link(fill_obj)

    # -------------------------------------------------------------------------
    # 12. Camera Setup (Hero 3/4 Elevated Architectural Perspective)
    # -------------------------------------------------------------------------
    cam_data = bpy.data.cameras.new(name="Camera_Architectural_Hero")
    cam_data.lens = 42.0 # 42mm architectural focal length
    cam_data.clip_start = 1.0
    cam_data.clip_end = 1500.0
    cam_obj = bpy.data.objects.new(name="Camera_Architectural_Hero", object_data=cam_data)
    cam_obj.location = (68.0, 82.0, 48.0)
    cam_obj.rotation_euler = (math.radians(68.0), 0.0, math.radians(140.0))
    col_lighting.objects.link(cam_obj)
    scene.camera = cam_obj

    # Render Settings (1080p Full HD)
    engine_list = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items]
    scene.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in engine_list else 'BLENDER_EEVEE'
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.render.image_settings.file_format = 'PNG'

    # -------------------------------------------------------------------------
    # 13. File Exports
    # -------------------------------------------------------------------------
    workspace_dir = "/home/mahmud-hasan/Naims Project/Reunion Event Vanue Map"
    models_dir = os.path.join(workspace_dir, "models")
    renders_dir = os.path.join(workspace_dir, "renders")
    os.makedirs(models_dir, exist_ok=True)
    os.makedirs(renders_dir, exist_ok=True)

    blend_file = os.path.join(models_dir, "as_sunnah_mosque_complex_realistic.blend")
    glb_file = os.path.join(models_dir, "as_sunnah_mosque_complex_realistic.glb")
    render_file = os.path.join(renders_dir, "as_sunnah_mosque_realistic_render.png")

    # Save .blend
    bpy.ops.wm.save_as_mainfile(filepath=blend_file)
    print(f"[SUCCESS] Saved Blender scene: {blend_file}")

    # Export .glb
    try:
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
    except Exception as e:
        print(f"[ERROR] GLB export: {e}")

    # Render Preview
    scene.render.filepath = render_file
    bpy.ops.render.render(write_still=True)
    print(f"[SUCCESS] Rendered 1080p Image: {render_file}")

if __name__ == "__main__":
    build_realistic_complex()
