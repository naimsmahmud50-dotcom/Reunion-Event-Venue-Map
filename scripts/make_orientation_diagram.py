import os
from PIL import Image, ImageDraw, ImageFont

def make_diagram():
    # Load Google Maps screenshot
    gmaps_img_path = 'real_gmaps_china_field_directions_hd.png'
    if not os.path.exists(gmaps_img_path):
        return

    im_map = Image.open(gmaps_img_path)
    
    # Crop relevant map center where the directions route is drawn
    # Total size 1600x1000
    map_crop = im_map.crop((380, 80, 1580, 920)) # 1200x840
    
    # Create high-res infographic canvas
    canvas_w = 1200
    canvas_h = 1100
    canvas = Image.new('RGB', (canvas_w, canvas_h), (15, 23, 42)) # Slate dark theme
    
    # Paste map crop
    canvas.paste(map_crop, (0, 260))
    
    draw = ImageDraw.Draw(canvas)
    
    # Header Banner
    draw.rectangle([0, 0, canvas_w, 260], fill=(30, 41, 59))
    draw.rectangle([0, 255, canvas_w, 260], fill=(56, 189, 248))
    
    # Title & Text
    # Use default font or PIL basic font with larger scaling
    header_title = "GOOGLE MAPS GROUND TRUTH: AS-SUNNAH MOSQUE & CHINA FIELD"
    sub_title = "ORIENTATION & DISTANCE VERIFICATION REPORT"
    
    draw.text((30, 25), header_title, fill=(56, 189, 248))
    draw.text((30, 55), sub_title, fill=(255, 255, 255))
    
    line1 = "1. Distance: Exactly 120 meters (2-minute walk) via Central Avenue connector."
    line2 = "2. Direction FROM China Field TO Mosque: Directly NORTH (North-North-East, 10.5 deg)."
    line3 = "3. Direction FROM Mosque TO China Field: Directly SOUTH (South-South-West, 190.5 deg)."
    line4 = "4. Ground Truth Coordinates: Mosque (23.790513 N, 90.460636 E) | China Field (23.789458 N, 90.460421 E)"
    line5 = "5. Action Needed: Realign China Field from East (X=+105, Y=+18) to SOUTH (Y=-120) across Central Ave."

    y_pos = 95
    for l in [line1, line2, line3, line4, line5]:
        draw.text((35, y_pos), l, fill=(226, 232, 240))
        y_pos += 28

    out_path = 'china_field_vs_mosque_orientation_explained.png'
    canvas.save(out_path)
    print("Saved:", out_path)

    brain_dir = '/home/mahmud-hasan/.gemini/antigravity/brain/e308c8ac-3042-471b-bfce-47e67225c6c9'
    if os.path.isdir(brain_dir):
        import shutil
        shutil.copy(out_path, os.path.join(brain_dir, out_path))
        print("Copied to brain artifacts")

if __name__ == '__main__':
    make_diagram()
