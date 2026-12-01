#!/usr/bin/env python3
"""
apply_phase21_web.py
Updates web/app.js for Phase 21:
1. Adds west_gate and sunvalley_lake to ZONES
2. Updates GLB loader URL to models/reunion_event_venue_master.glb?v=23
3. Updates MiniMap bounds (mmXMin=-115, mmXMax=195, mmZMin=-85, mmZMax=165)
4. Adds Road 4, West Grand Portal, and Sunvalley Eastern Lake to updateMiniMap
"""

with open('web/app.js', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Add west_gate and sunvalley_lake to ZONES
old_stage = '''  stage: {
    id: 'stage',
    category: 'stage',
    nameBn: 'গ্র্যান্ড রিইউনিয়ন মূল মঞ্চ',
    nameEn: 'Grand Reunion Main Stage & LED',
    icon: '🎤',
    typeBadge: 'কালচারাল ও কনসার্ট মঞ্চ',
    status: 'প্রধান অতিথি ও অ্যালামনাই স্মৃতিচারণ',
    desc: 'আধুনিক অ্যালুমিনিয়াম ট্রাস মঞ্চ, মেগা এলইডি ব্যাকড্রপ স্ক্রিন এবং সুউচ্চ সাউন্ড সিস্টেম। সাংস্কৃতিক পরিবেশনা, পুরস্কার বিতরণী ও র‍্যাফেল ড্র।',
    plot: 'দক্ষিণ-পূর্ব মঞ্চ এলাকা',
    distance: '১৪৫ মিটার',
    coords: '23.790900° N, 90.442650° E',
    road: 'মেইন স্টেজ প্রাঙ্গণ',
    position: new THREE.Vector3(105, 14, -26),
    camTarget: new THREE.Vector3(105, 4, -26),
    camPos: new THREE.Vector3(105, 30, -58)
  }
};'''

new_stage_and_zones = '''  stage: {
    id: 'stage',
    category: 'stage',
    nameBn: 'গ্র্যান্ড রিইউনিয়ন মূল মঞ্চ',
    nameEn: 'Grand Reunion Main Stage & LED',
    icon: '🎤',
    typeBadge: 'কালচারাল ও কনসার্ট মঞ্চ',
    status: 'প্রধান অতিথি ও অ্যালামনাই স্মৃতিচারণ',
    desc: 'আধুনিক অ্যালুমিনিয়াম ট্রাস মঞ্চ, মেগা এলইডি ব্যাকড্রপ স্ক্রিন এবং সুউচ্চ সাউন্ড সিস্টেম। সাংস্কৃতিক পরিবেশনা, পুরস্কার বিতরণী ও র‍্যাফেল ড্র।',
    plot: 'দক্ষিণ-পূর্ব মঞ্চ এলাকা',
    distance: '১৪৫ মিটার',
    coords: '23.790900° N, 90.442650° E',
    road: 'মেইন স্টেজ প্রাঙ্গণ',
    position: new THREE.Vector3(105, 14, -26),
    camTarget: new THREE.Vector3(105, 4, -26),
    camPos: new THREE.Vector3(105, 30, -58)
  },
  west_gate: {
    id: 'west_gate',
    category: 'parking',
    nameBn: 'পশ্চিম প্রধান তোরণ ও সিকিউরিটি চেকপোস্ট',
    nameEn: 'West Grand Entrance Portal & Security Checkpost',
    icon: '🚪',
    typeBadge: 'প্রধান প্রবেশদ্বার',
    status: 'স্বদেশ সানভ্যালি ব্লক-সি প্রধান তোরণ ও সিকিউরিটি গেট সচল',
    desc: 'সাতারকুল মেইন রোড থেকে সেন্ট্রাল এভিনিউতে প্রবেশের সুদৃশ্য প্রধান তোরণ (স্বদেশ সানভ্যালি ব্লক-সি)। নিরাপত্তা গার্ড পোস্ট, স্বয়ংক্রিয় ব্যারিয়ার গেট ও ওয়েলকাম সাইনবোর্ড সংবলিত প্রধান ভেন্যু প্রবেশপথ।',
    plot: 'সেন্ট্রাল এভিনিউ পশ্চিম তোরণ',
    distance: '৯৫ মিটার (পশ্চিম প্রান্ত)',
    coords: '23.790120° N, 90.458920° E',
    road: '৪০ ফুট সেন্ট্রাল এভিনিউ ওয়েস্ট গেট',
    position: new THREE.Vector3(-95, 10, 35),
    camTarget: new THREE.Vector3(-95, 2, 35),
    camPos: new THREE.Vector3(-125, 22, 58)
  },
  sunvalley_lake: {
    id: 'sunvalley_lake',
    category: 'kash',
    nameBn: 'সানভ্যালি পূর্ব জলাশয় ও লেকফ্রন্ট বোর্ডওয়াক',
    nameEn: 'Sunvalley Eastern Lake & Waterfront Promenade',
    icon: '🌊',
    typeBadge: 'প্রাকৃতিক জলাশয় ও লেকফ্রন্ট',
    status: 'বোর্ডওয়াক ওয়াকওয়ে ও লেকভিউ উন্মুক্ত',
    desc: 'সানভ্যালি আবাসন প্রকল্পের পূর্ব সীমানা সংলগ্ন মনোরম প্রাকৃতিক জলাশয়। পাথুরে রিপ-র‌্যাপ বাঁধ, কাঠের বোর্ডওয়াক ডেক, নিরাপত্তা রেলিং এবং সৌরচালিত বোলার্ড লাইটিং সমৃদ্ধ চমৎকার সান্ধ্যকালীন হাঁটার পথ।',
    plot: 'পূর্ব জলাশয় জোন',
    distance: '১৬০ মিটার (প্রমোনাডের পূর্ব প্রান্তে)',
    coords: '23.790450° N, 90.462800° E',
    road: 'লেকফ্রন্ট বোর্ডওয়াক প্রমোনাড',
    position: new THREE.Vector3(155, 8, 20),
    camTarget: new THREE.Vector3(165, 2, 20),
    camPos: new THREE.Vector3(135, 28, -20)
  }
};'''

content = content.replace(old_stage, new_stage_and_zones)

# 2. Update GLB loader URL
content = content.replace("'models/reunion_event_venue_master.glb?v=21'", "'models/reunion_event_venue_master.glb?v=23'")

# 3. Update MiniMap bounds
old_mm_bounds = '''    this.mmXMin = -105;
    this.mmXMax = 165;
    this.mmZMin = -80;
    this.mmZMax = 165;'''

new_mm_bounds = '''    this.mmXMin = -115;
    this.mmXMax = 195;
    this.mmZMin = -85;
    this.mmZMax = 165;'''

content = content.replace(old_mm_bounds, new_mm_bounds)

# 4. Update updateMiniMap to render Road 4, West Grand Portal, and Sunvalley Lake
old_r3b_map = '''    // 1.1 Road 3/B Sector Road (connecting Central Ave Z=35 to Madrasatus Sunnah Z=-20)
    const r3bX = toCanvasX(-44.5);
    const r3bY_start = toCanvasY(35);
    const r3bY_end = toCanvasY(-30);
    const r3bW = (8 / (this.mmXMax - this.mmXMin)) * w;
    ctx.fillRect(r3bX - r3bW / 2, r3bY_end, r3bW, r3bY_start - r3bY_end);
    ctx.fillStyle = '#64748b';
    ctx.font = '7px sans-serif';
    ctx.fillText('রোড ৩/বি', r3bX - 14, (r3bY_start + r3bY_end) / 2);'''

new_r3b_map = '''    // 1.1 Road 3/B Sector Road (connecting Central Ave Z=35 to Road 4 at Z=-58)
    const r3bX = toCanvasX(-44.5);
    const r3bY_start = toCanvasY(35);
    const r3bY_end = toCanvasY(-58);
    const r3bW = (8 / (this.mmXMax - this.mmXMin)) * w;
    ctx.fillRect(r3bX - r3bW / 2, r3bY_end, r3bW, r3bY_start - r3bY_end);
    ctx.fillStyle = '#64748b';
    ctx.font = '7px sans-serif';
    ctx.fillText('রোড ৩/বি', r3bX - 14, (r3bY_start + r3bY_end) / 2);

    // 1.2 Road 4 (North Boundary Road running East-West at Z = -58)
    const r4Y = toCanvasY(-58);
    const r4X_start = toCanvasX(-85);
    const r4X_end = toCanvasX(65);
    const r4H = (7.5 / (this.mmZMax - this.mmZMin)) * h;
    ctx.fillRect(r4X_start, r4Y - r4H/2, r4X_end - r4X_start, r4H);
    ctx.fillStyle = '#94a3b8';
    ctx.font = '7px sans-serif';
    ctx.fillText('রোড ৪', r4X_start + 4, r4Y - 5);

    // 1.3 West Grand Portal & Security Checkpost at X = -95, Z = 35
    const wpX = toCanvasX(-95);
    const wpY = toCanvasY(35);
    ctx.fillStyle = '#f59e0b';
    ctx.font = '7.5px sans-serif';
    ctx.fillText('🚪 প্রধান তোরণ', wpX - 14, wpY - 6);

    // 1.4 Sunvalley Eastern Lake Waterfront (X in [155, 192], Z in [-48, 82])
    const lkX1 = toCanvasX(155);
    const lkX2 = toCanvasX(192);
    const lkY1 = toCanvasY(-48);
    const lkY2 = toCanvasY(82);
    ctx.fillStyle = 'rgba(6, 182, 212, 0.45)';
    ctx.strokeStyle = '#06b6d4';
    ctx.fillRect(lkX1, lkY1, lkX2 - lkX1, lkY2 - lkY1);
    ctx.strokeRect(lkX1, lkY1, lkX2 - lkX1, lkY2 - lkY1);
    ctx.fillStyle = '#67e8f9';
    ctx.font = '7.5px sans-serif';
    ctx.fillText('🌊 সানভ্যালি লেক', lkX1 + 4, (lkY1 + lkY2) / 2);'''

content = content.replace(old_r3b_map, new_r3b_map)

with open('web/app.js', 'w', encoding='utf-8') as f:
    f.write(content)

print(">>> Successfully applied Phase 21 updates to web/app.js! <<<")
