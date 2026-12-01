#!/usr/bin/env python3
"""
Apply Phase 29 Real-World Google Maps Satellite Alignment:
1. Move As-Sunnah Mosjid Complex to Tier 1 North (m_plinth_x=25.0, m_plinth_y=28.0)
   with grand entrance, banner board, and red carpet facing South towards Central Avenue.
2. Add build_assunnah_east_campus function and instantiate at X=+85m, Y=+28m (Tier 1 East).
3. Relocate Central Angled Tower to Tier 2 (X=+5m, Y=-35m, rot=-28 deg) facing Central Ave.
4. Relocate GOLPHAGRIHO to Tier 2 (X=-65m, Y=-32m) fronting Central Ave.
5. Position Prime Tower in Tier 3 (X=-120m, Y=-85m).
6. Update Cameras 2, 3, 8, 9 for high-res Cycles showcase.
"""

import sys
import re

TARGET_FILE = "scripts/generate_reunion_venue_master_production.py"

with open(TARGET_FILE, "r", encoding="utf-8") as f:
    code = f.read()

# 1. Add build_assunnah_east_campus right before build_central_angled_tower
east_campus_builder = '''def build_assunnah_east_campus(name, location, collection=None, mats=None):
    """
    As-Sunnah Eastern Campus Wing & Courtyard Compound.
    Directly East of Mosque Complex at X = +85.0m, Y = +28.0m.
    2-story compound around open central courtyard matching Google Maps satellite footprint.
    """
    base_x, base_y, base_z = location
    p_w, p_d = 38.0, 30.0
    add_cube(f"{name}_Plinth", (p_w, p_d, 0.6), (base_x, base_y, base_z), material=mats['concrete_slab'], collection=collection)

    # North Wing
    add_cube(f"{name}_NorthWing", (38.0, 7.5, 6.8), (base_x, base_y + 11.25, base_z + 0.6), material=mats['facade'], collection=collection)
    # South Wing (with entrance gateway)
    add_cube(f"{name}_SouthWing_L", (14.0, 7.5, 6.8), (base_x - 12.0, base_y - 11.25, base_z + 0.6), material=mats['facade'], collection=collection)
    add_cube(f"{name}_SouthWing_R", (14.0, 7.5, 6.8), (base_x + 12.0, base_y - 11.25, base_z + 0.6), material=mats['facade'], collection=collection)
    add_cube(f"{name}_SouthGate_Header", (10.0, 7.8, 1.8), (base_x, base_y - 11.25, base_z + 5.6), material=mats['frame'], collection=collection)
    # East Wing
    add_cube(f"{name}_EastWing", (7.5, 30.0, 6.8), (base_x + 15.25, base_y, base_z + 0.6), material=mats['facade'], collection=collection)
    # West Wing
    add_cube(f"{name}_WestWing", (7.5, 30.0, 6.8), (base_x - 15.25, base_y, base_z + 0.6), material=mats['facade'], collection=collection)

    # Flat roof with parapet
    add_cube(f"{name}_Roof_Parapet", (38.4, 30.4, 0.8), (base_x, base_y, base_z + 7.4), material=mats['concrete_slab'], collection=collection)

    # Inner Courtyard
    add_cube(f"{name}_Courtyard", (23.0, 15.0, 0.08), (base_x, base_y, base_z + 0.62), material=mats['paving'], collection=collection)

    # Windows
    for wx in [-12.0, -4.0, 4.0, 12.0]:
        for fz in [2.2, 5.2]:
            add_cube(f"{name}_Win_N_{wx}_{fz}", (3.0, 0.25, 1.8), (base_x + wx, base_y + 15.0, base_z + fz), material=mats['glass'], collection=collection)
            add_cube(f"{name}_Win_S_{wx}_{fz}", (3.0, 0.25, 1.8), (base_x + wx, base_y - 15.0, base_z + fz), material=mats['glass'], collection=collection)


def build_central_angled_tower'''

if "def build_assunnah_east_campus" not in code:
    code = code.replace("def build_central_angled_tower", east_campus_builder, 1)
    print("1. Added build_assunnah_east_campus definition.")
else:
    print("1. build_assunnah_east_campus already present.")

# 2. Replace Part 2 Mosque Complex coordinates and South-facing orientation
old_mosque_block = '''    # =========================================================================
    # PART 2: MOSJID COMPLEX / AS-SUNNAH MOSQUE COMPLEX (SOUTH-EAST QUADRANT)
    # Real 4th Reunion Drone Video Ground Truth (নামাজের স্থান - frame_015.png):
    # - 4-5 story massive reinforced concrete & brick structure under active construction
    # - Concrete floor slabs, structural RCC columns with protruding rebar starter rods on roof
    # - Authentic Bangladeshi red clay brick masonry infill walls with open window voids
    # - Perimeter bamboo scaffolding and staging platforms
    # - North grand entrance steps facing Central Avenue with festive green banner & red carpet
    # - Monumental elevator/minaret tower core
    # Exact Coordinates: X = +15.0m, Y = -28.0m | 32-Katha Grand Complex
    # =========================================================================
    print("2. Mosjid Complex (Under Active Construction - Video Ground Truth: X=+15m, Y=-28m)...")
    m_plinth_x, m_plinth_y = 15.0, -28.0
    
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
    add_cube("Mosque_Red_Carpet_Runner", (3.6, 22.0, 0.04), (m_plinth_x, m_plinth_y + 14.0 + 11.0, 0.16), material=mat_red_carpet, collection=c_mosque)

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
        px = -10.0 + i * 9.5
        build_palm_tree(f"Mosque_Avenue_Palm_{i}", (px, road_y - 8.5, 0.12), scale=1.05, collection=c_infra, trunk_mat=mat_palm_trunk, frond_mat=mat_palm_frond)'''

new_mosque_block = '''    # =========================================================================
    # PART 2: MOSJID COMPLEX / AS-SUNNAH MOSQUE COMPLEX (TIER 1 NORTH-EAST)
    # Real Google Maps Satellite Ground Truth & 4th Reunion Drone Video:
    # - Located on the NORTH side of Central Avenue, directly EAST of Madrasatus Sunnah
    # - 4-5 story massive reinforced concrete & brick structure under active construction
    # - Concrete floor slabs, structural RCC columns with protruding rebar starter rods on roof
    # - Authentic Bangladeshi red clay brick masonry infill walls with open window voids
    # - Perimeter bamboo scaffolding and staging platforms on East flank
    # - South grand entrance steps facing Central Avenue with festive green banner & red carpet
    # - Monumental elevator/minaret tower core
    # Exact Coordinates: X = +25.0m, Y = +28.0m | 32-Katha Grand Complex
    # =========================================================================
    print("2. Mosjid Complex (Tier 1 North - Google Maps Satellite Ground Truth: X=+25m, Y=+28m)...")
    m_plinth_x, m_plinth_y = 25.0, 28.0
    
    # Grand Concrete Base Plinth (North of Central Avenue, south edge aligns at Y = +7.0m with North sidewalk)
    add_cube("Mosque_Plinth", (66.0, 42.0, 1.2), (m_plinth_x, m_plinth_y, 0), material=mat_concrete_slab, collection=c_mosque)
    # South Grand Entrance Steps descending directly toward Central Avenue
    add_cube("Mosque_Plinth_GrandSteps", (32.0, 4.5, 0.6), (m_plinth_x, m_plinth_y - 21.0 + 2.25, 0), material=mat_curb, collection=c_mosque)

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
        # North Facade (Standard brick infill with rectangular window voids)
        add_cube(f"Mosque_Brick_N_L1_L_{bay_i}", (2.0, 0.28, 3.4), (m_plinth_x + bx - 2.2, m_plinth_y + 14.0, 1.55), material=mat_red_brick, collection=c_mosque)
        add_cube(f"Mosque_Brick_N_L1_R_{bay_i}", (2.0, 0.28, 3.4), (m_plinth_x + bx + 2.2, m_plinth_y + 14.0, 1.55), material=mat_red_brick, collection=c_mosque)
        add_cube(f"Mosque_Brick_N_L1_B_{bay_i}", (2.4, 0.28, 1.0), (m_plinth_x + bx, m_plinth_y + 14.0, 1.55), material=mat_red_brick, collection=c_mosque)
        add_cube(f"Mosque_Brick_N_L2_{bay_i}", (6.4, 0.28, 3.4), (m_plinth_x + bx, m_plinth_y + 14.0, 5.4), material=mat_red_brick, collection=c_mosque)
        add_cube(f"Mosque_Brick_N_L3_{bay_i}", (6.4, 0.28, 1.2), (m_plinth_x + bx, m_plinth_y + 14.0, 9.2), material=mat_red_brick, collection=c_mosque)

        # South Facade (Facing Central Avenue: central bay_i == 3 left wide open for grand reception & red carpet)
        if bay_i != 3:
            add_cube(f"Mosque_Brick_S_L1_L_{bay_i}", (2.0, 0.28, 3.4), (m_plinth_x + bx - 2.2, m_plinth_y - 14.0, 1.55), material=mat_red_brick, collection=c_mosque)
            add_cube(f"Mosque_Brick_S_L1_R_{bay_i}", (2.0, 0.28, 3.4), (m_plinth_x + bx + 2.2, m_plinth_y - 14.0, 1.55), material=mat_red_brick, collection=c_mosque)
            add_cube(f"Mosque_Brick_S_L1_B_{bay_i}", (2.4, 0.28, 1.0), (m_plinth_x + bx, m_plinth_y - 14.0, 1.55), material=mat_red_brick, collection=c_mosque)
            add_cube(f"Mosque_Brick_S_L2_{bay_i}", (6.4, 0.28, 3.4), (m_plinth_x + bx, m_plinth_y - 14.0, 5.4), material=mat_red_brick, collection=c_mosque)
            add_cube(f"Mosque_Brick_S_L3_{bay_i}", (6.4, 0.28, 1.2), (m_plinth_x + bx, m_plinth_y - 14.0, 9.2), material=mat_red_brick, collection=c_mosque)

    # 4th Reunion Official Ground-Truth Entrance Portal, Banner & Red Carpet (South Facade, Facing Central Avenue)
    add_cube("Mosque_Complex_Banner_Board", (16.0, 0.35, 1.8), (m_plinth_x, m_plinth_y - 14.2, 5.6), material=mat_banner_green, collection=c_mosque)
    add_cube("Mosque_Complex_Banner_Gold_T", (16.4, 0.40, 0.12), (m_plinth_x, m_plinth_y - 14.2, 6.5), material=mat_gold_spire, collection=c_mosque)
    add_cube("Mosque_Complex_Banner_Gold_B", (16.4, 0.40, 0.12), (m_plinth_x, m_plinth_y - 14.2, 4.7), material=mat_gold_spire, collection=c_mosque)
    add_cube("Mosque_Red_Carpet_Runner", (3.6, 22.0, 0.04), (m_plinth_x, m_plinth_y - 14.0 - 11.0, 0.16), material=mat_red_carpet, collection=c_mosque)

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

    # Royal Palm Trees along Mosque Front Promenade on Central Avenue North Sidewalk
    for i in range(7):
        px = 0.0 + i * 9.5
        build_palm_tree(f"Mosque_Avenue_Palm_{i}", (px, road_y + 8.5, 0.12), scale=1.05, collection=c_infra, trunk_mat=mat_palm_trunk, frond_mat=mat_palm_frond)'''

assert old_mosque_block in code, "old_mosque_block not found in file!"
code = code.replace(old_mosque_block, new_mosque_block, 1)
print("2. Replaced Mosque Complex block to Tier 1 North (X=+25m, Y=+28m).")

# 3. Replace Part 9 Satellite Landmarks block
old_part9 = '''    # 9.1 Central Angled High-Rise Tower (Iconic angled wedge tower in middle tier)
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
    build_housing_plot_boundary("Plot_BlockC_East_1", origin=(65.0, -120.0), size=(32.0, 28.0), collection=c_satellite_landmarks, pillar_mat=mat_pillar_white, hedge_mat=mat_plot_hedge)'''

new_part9 = '''    # 9.1 Central Angled High-Rise Tower (Tier 2 directly south of Central Avenue, rotated -28 deg facing Mosque/Madrasa)
    print("  - Central Angled High-Rise Tower (X=+5m, Y=-35m, Rot=-28 deg)...")
    build_central_angled_tower("Central_Angled_Tower", (5.0, -35.0, 0), rotation_deg=-28.0, collection=c_satellite_landmarks, mats=sat_mats)

    # 9.2 GOLPHAGRIHO Pavilion & Putting Green (Tier 2 directly south of Central Avenue opposite Swadesh field)
    print("  - GOLPHAGRIHO Pavilion (X=-65m, Y=-32m)...")
    build_golphagriho("Golphagriho_Pavilion", (-65.0, -32.0, 0), collection=c_satellite_landmarks, mats=sat_mats)

    # 9.3 Prime Tower Residential Construction (Tier 3 west side under active construction)
    print("  - Prime Tower (X=-120m, Y=-85m)...")
    build_prime_tower("Prime_Tower", (-120.0, -85.0, 0), collection=c_satellite_landmarks, mats=sat_mats)

    # 9.4 As-Sunnah Eastern Campus Wing & Courtyard Compound (Tier 1 east of Mosque)
    print("  - As-Sunnah Eastern Campus Wing (X=+85m, Y=+28m)...")
    build_assunnah_east_campus("AsSunnah_East_Campus", (85.0, 28.0, 0), collection=c_satellite_landmarks, mats=sat_mats)

    # 9.5 South Avenue Road Grid & West Connector Sector Road
    print("  - South Avenue Grid (Y=-120m) & West Connector (X=-95m)...")
    build_south_avenue_grid("South_Avenue", collection=c_satellite_landmarks, mats=sat_mats)

    # 9.6 As-Sunnah Central Kitchen & Catering Compound (South tier west of Chinese Sports Club)
    print("  - As-Sunnah Kitchen (X=-55m, Y=-155m)...")
    build_as_sunnah_kitchen("As_Sunnah_Kitchen", (-55.0, -155.0, 0), collection=c_satellite_landmarks, mats=sat_mats)

    # 9.7 Rehana Pravin Plot (South-west demarcated plot)
    print("  - Rehana Pravin Plot (X=-115m, Y=-155m)...")
    build_rehana_pravin_plot("Rehana_Pravin_Plot", (-115.0, -155.0, 0), collection=c_satellite_landmarks, mats=sat_mats)

    # 9.8 Additional Demarcated Housing Plots matching Satellite Grid
    build_housing_plot_boundary("Plot_BlockC_Mid_1", origin=(-40.0, -85.0), size=(22.0, 28.0), collection=c_satellite_landmarks, pillar_mat=mat_pillar_white, hedge_mat=mat_plot_hedge)
    build_housing_plot_boundary("Plot_BlockC_Mid_2", origin=(18.0, -85.0), size=(24.0, 28.0), collection=c_satellite_landmarks, pillar_mat=mat_pillar_white, hedge_mat=mat_plot_hedge)
    build_housing_plot_boundary("Plot_BlockC_East_1", origin=(65.0, -120.0), size=(32.0, 28.0), collection=c_satellite_landmarks, pillar_mat=mat_pillar_white, hedge_mat=mat_plot_hedge)'''

assert old_part9 in code, "old_part9 not found in file!"
code = code.replace(old_part9, new_part9, 1)
print("3. Replaced Part 9 Satellite Landmarks block.")

# 4. Replace Cameras 2, 3, 8, 9 in Part 10
old_cams = '''    # Camera 2: As-Sunnah Mosque Complex Architectural Shot (Grand North Facade)
    cam_data2 = bpy.data.cameras.new("Cam_Mosque_Arch_Data")
    cam_data2.lens = 32.0
    cam_data2.clip_start = 0.5
    cam_data2.clip_end = 800.0
    cam2 = bpy.data.objects.new("Cam_Mosque_Arch", cam_data2)
    c_lighting.objects.link(cam2)
    cam2.location = Vector((15.0, 25.0, 18.0))
    cam2.rotation_euler = Euler((math.radians(72.0), 0.0, math.radians(180.0)), 'XYZ')

    # Camera 3: Madrasatus Sunnah & Western Eidgah Field Showcase
    cam_data3 = bpy.data.cameras.new("Cam_Road3B_Corridor_Data")
    cam_data3.lens = 28.0
    cam_data3.clip_start = 0.5
    cam_data3.clip_end = 800.0
    cam3 = bpy.data.objects.new("Cam_Road3B_Corridor", cam_data3)
    c_lighting.objects.link(cam3)
    cam3.location = Vector((-65.0, -42.0, 28.0))
    cam3.rotation_euler = Euler((math.radians(68.0), 0.0, math.radians(-25.0)), 'XYZ')'''

new_cams = '''    # Camera 2: Mosque Grand Entrance (Looking North from Central Avenue towards South Facade)
    cam_data2 = bpy.data.cameras.new("Cam_Mosque_Arch_Data")
    cam_data2.lens = 32.0
    cam_data2.clip_start = 0.5
    cam_data2.clip_end = 800.0
    cam2 = bpy.data.objects.new("Cam_Mosque_Arch", cam_data2)
    c_lighting.objects.link(cam2)
    cam2.location = Vector((25.0, -15.0, 16.0))
    cam2.rotation_euler = Euler((math.radians(65.0), 0.0, 0.0), 'XYZ')

    # Camera 3: Road 3/B North Corridor between Madrasa and Mosque
    cam_data3 = bpy.data.cameras.new("Cam_Road3B_Corridor_Data")
    cam_data3.lens = 28.0
    cam_data3.clip_start = 0.5
    cam_data3.clip_end = 800.0
    cam3 = bpy.data.objects.new("Cam_Road3B_Corridor", cam_data3)
    c_lighting.objects.link(cam3)
    cam3.location = Vector((-15.0, -20.0, 22.0))
    cam3.rotation_euler = Euler((math.radians(68.0), 0.0, math.radians(-10.0)), 'XYZ')'''

assert old_cams in code, "old_cams not found in file!"
code = code.replace(old_cams, new_cams, 1)
print("4. Replaced Cameras 2 & 3.")

old_nadir = '''    # Camera 8: Satellite Top-Down Ground Truth Alignment Verification (Orthographic / Nadir)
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
    cam9.rotation_euler = Euler((math.radians(65.0), 0.0, math.radians(-15.0)), 'XYZ')'''

new_nadir = '''    # Camera 8: Satellite Top-Down Ground Truth Alignment Verification (Orthographic / Nadir)
    cam_data8 = bpy.data.cameras.new("Cam_Satellite_Nadir_Data")
    cam_data8.lens = 24.0
    cam_data8.clip_start = 0.5
    cam_data8.clip_end = 1200.0
    cam8 = bpy.data.objects.new("Cam_Satellite_Nadir", cam_data8)
    c_lighting.objects.link(cam8)
    cam8.location = Vector((-15.0, -45.0, 260.0))
    cam8.rotation_euler = Euler((0.0, 0.0, 0.0), 'XYZ')

    # Camera 9: Central Angled Tower & Middle Tier Close-Up
    cam_data9 = bpy.data.cameras.new("Cam_Central_Tower_Data")
    cam_data9.lens = 28.0
    cam_data9.clip_start = 0.5
    cam_data9.clip_end = 900.0
    cam9 = bpy.data.objects.new("Cam_Central_Tower", cam_data9)
    c_lighting.objects.link(cam9)
    cam9.location = Vector((-20.0, -85.0, 42.0))
    cam9.rotation_euler = Euler((math.radians(65.0), 0.0, math.radians(-20.0)), 'XYZ')'''

assert old_nadir in code, "old_nadir not found in file!"
code = code.replace(old_nadir, new_nadir, 1)
print("5. Replaced Cameras 8 & 9.")

with open(TARGET_FILE, "w", encoding="utf-8") as f:
    f.write(code)

print("SUCCESS: Phase 29 updates applied to generate_reunion_venue_master_production.py!")
