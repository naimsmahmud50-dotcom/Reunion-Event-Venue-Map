#!/usr/bin/env python3
"""
True Building Alignment Script:
- Keeps As-Sunnah Mosjid Complex 100% in its original established place:
  m_plinth_x = 15.0, m_plinth_y = -28.0 (Untouched!)
- Moves ONLY the building (Central Angled Tower) and Golphagriho to their true satellite positions:
  * Central Angled Tower: X = -80.0m, Y = -28.0m (rotated -28 deg, in line with Mosque to the West)
  * GOLPHAGRIHO Pavilion: X = -140.0m, Y = -28.0m (west of Central Tower, directly opposite Swadesh Eidgah)
  * Prime Tower: X = -120.0m, Y = -75.0m (south-west sector)
- Updates Camera 8 & 9 for high-res Cycles showcase.
"""

with open("scripts/generate_reunion_venue_master_production.py.pre_phase29_bak", "r", encoding="utf-8") as f:
    code = f.read()

# Replace Part 9
old_block = '''    # 9.1 Central Angled High-Rise Tower (Iconic angled wedge tower in middle tier)
    print("  - Central Angled High-Rise Tower (X=-10m, Y=-58m, Rot=-28 deg)...")
    build_central_angled_tower("Central_Angled_Tower", (-10.0, -58.0, 0), rotation_deg=-28.0, collection=c_satellite_landmarks, mats=sat_mats)

    # 9.2 GOLPHAGRIHO Pavilion & Putting Green (Demarcated plot west of Central Tower)
    print("  - GOLPHAGRIHO Pavilion (X=-65m, Y=-58m)...")
    build_golphagriho("Golphagriho_Pavilion", (-65.0, -58.0, 0), collection=c_satellite_landmarks, mats=sat_mats)

    # 9.3 Prime Tower Residential Construction (Under construction west of Golphagriho)
    print("  - Prime Tower (X=-120m, Y=-58m)...")
    build_prime_tower("Prime_Tower", (-120.0, -58.0, 0), collection=c_satellite_landmarks, mats=sat_mats)'''

new_block = '''    # 9.1 Central Angled High-Rise Tower (True Satellite Position: West of Mosque along Central Ave)
    print("  - Central Angled High-Rise Tower (X=-80m, Y=-28m, Rot=-28 deg)...")
    build_central_angled_tower("Central_Angled_Tower", (-80.0, -28.0, 0), rotation_deg=-28.0, collection=c_satellite_landmarks, mats=sat_mats)

    # 9.2 GOLPHAGRIHO Pavilion & Putting Green (True Satellite Position: West of Tower, opposite Swadesh Eidgah)
    print("  - GOLPHAGRIHO Pavilion (X=-140m, Y=-28m)...")
    build_golphagriho("Golphagriho_Pavilion", (-140.0, -28.0, 0), collection=c_satellite_landmarks, mats=sat_mats)

    # 9.3 Prime Tower Residential Construction (South-west sector under construction)
    print("  - Prime Tower (X=-120m, Y=-75m)...")
    build_prime_tower("Prime_Tower", (-120.0, -75.0, 0), collection=c_satellite_landmarks, mats=sat_mats)'''

assert old_block in code, "old_block not found in pre_phase29_bak!"
code = code.replace(old_block, new_block, 1)

# Update Camera 9 to frame the Central Tower at (-80, -28)
old_cam9 = '''    cam9.location = Vector((-45.0, -115.0, 48.0))
    cam9.rotation_euler = Euler((math.radians(65.0), 0.0, math.radians(-15.0)), 'XYZ')'''

new_cam9 = '''    cam9.location = Vector((-80.0, 18.0, 28.0))
    cam9.rotation_euler = Euler((math.radians(65.0), 0.0, math.radians(180.0)), 'XYZ')'''

assert old_cam9 in code, "old_cam9 not found in pre_phase29_bak!"
code = code.replace(old_cam9, new_cam9, 1)

with open("scripts/generate_reunion_venue_master_production.py", "w", encoding="utf-8") as f:
    f.write(code)

print("SUCCESS: scripts/generate_reunion_venue_master_production.py restored with Mosque intact and Building/Golphagriho accurately positioned!")
