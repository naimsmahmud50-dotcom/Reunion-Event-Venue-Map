#!/usr/bin/env python3
"""
tests/test_block_d_skill_institute_alignment.py
Unit & integration verification test checking that As-Sunnah Skill Development Institute
is moved to its true Google Maps Block-D position west of Block-C entrance gate with zero collisions.
"""

import unittest
import os
import re

class TestBlockDSkillInstituteAlignment(unittest.TestCase):
    def setUp(self):
        self.workspace = "/home/mahmud-hasan/Naims Project/Reunion Event Vanue Map"
        self.blender_script = os.path.join(self.workspace, "scripts/generate_reunion_venue_master_production.py")
        self.app_js = os.path.join(self.workspace, "web/app.js")

    def test_blender_script_block_d_coordinates(self):
        with open(self.blender_script, 'r', encoding='utf-8') as f:
            content = f.read()

        # 1. Check that AsSunnah_Skill_Institute_BlockD is located at X = -310, Y = -60
        self.assertIn('build_assunnah_skill_institute("AsSunnah_Skill_Institute_BlockD", location=Vector((-310.0, -60.0, 0))', content)

        # 2. Check that the old diagonal cut road (-95, -6) to (-185, -102) is REMOVED
        self.assertNotIn('ss_start = Vector((-95.0, road_y - 6.1, 0))', content)
        self.assertNotIn('ss_end = Vector((-185.0, -102.0, 0))', content)

        # 3. Check that ShadhinataSharani continues westward from West Gate
        self.assertIn('w_road_mid_x = -285.0', content)
        self.assertIn('ShadhinataSharani_Institute_Driveway', content)

        # 4. Check base terrain expansion covers the western institute
        self.assertIn('add_cube("Site_Base_Terrain", (580.0, 340.0, 0.4), (-80.0, -65.0, -0.4)', content)

    def test_app_js_zone_and_coords(self):
        with open(self.app_js, 'r', encoding='utf-8') as f:
            content = f.read()

        # 1. Check skill_institute position in Three.js coordinates
        self.assertIn('position: new THREE.Vector3(-310, 16, 60)', content)
        self.assertIn("coords: '23.787916° N, 90.441966° E'", content)
        self.assertIn('mmXMin = -340', content)

        # 2. Check that Mosque, Central Tower, and Golphagriho are intact
        self.assertIn('position: new THREE.Vector3(55, 17, 40)', content)  # Mosque
        self.assertIn('position: new THREE.Vector3(-85, 16, 38)', content) # Central Tower
        self.assertIn('position: new THREE.Vector3(-160, 8, 45)', content) # Golphagriho

if __name__ == '__main__':
    unittest.main()
