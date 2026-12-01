import re
"""
Phase 28 Web Integration Script
Updates web/app.js and web/index.html to include all new real-world satellite architectural landmarks:
- Central Angled High-Rise Tower (সেন্ট্রাল অ্যাঙ্গেলড টাওয়ার)
- GOLPHAGRIHO Pavilion (গল্ফগৃহ)
- Prime Tower Residential (প্রাইম টাওয়ার)
- As-Sunnah Central Kitchen (আস-সুন্নাহ কিচেন)
- Rehana Pravin Plot (রেহানা পারভীন প্লট)
- South Avenue and West Connector Road Grid
- 2D Canvas Minimap rendering of all roads and landmarks
- Interactive Filter Pills & Search Autocomplete
"""

def update_web_app():
    with open('web/app.js') as f:
        content = f.read()

    # 1. Add new zones to ZONES dictionary
    old_zones_end = """    position: new THREE.Vector3(165, 8, 25),
    camTarget: new THREE.Vector3(165, 2, 25),
    camPos: new THREE.Vector3(135, 28, -15)
  }
};"""

    new_zones = """    position: new THREE.Vector3(165, 8, 25),
    camTarget: new THREE.Vector3(165, 2, 25),
    camPos: new THREE.Vector3(135, 28, -15)
  },
  central_tower: {
    id: 'central_tower',
    category: 'tower',
    nameBn: 'সেন্ট্রাল অ্যাঙ্গেলড বহুতল টাওয়ার',
    nameEn: 'Central Angled High-Rise Tower',
    icon: '🏢',
    typeBadge: 'সেন্ট্রাল বহুতল টাওয়ার',
    status: '৭-তলা অ্যাঙ্গেলড কংক্রিট টাওয়ার ও টেরেস (নির্মীয়মান)',
    desc: 'গুগল ম্যাপস স্যাটেলাইট ইমেজে দৃশ্যমান মিডল ব্লকের আইকনিক অ্যাঙ্গেলড (২৮° কোণে স্থাপিত) বহুতল ভবন। আধুনিক আরসিসি ফ্রেমওয়ার্ক, স্টেপড রুফটপ টেরেস, কাঁচের কার্টেন ওয়াল এবং সেন্ট্রাল এভিনিউয়ের দিকে বিস্তৃত ড্রাইভওয়ে বিশিষ্ট প্রিমিয়াম রেসিডেন্সিয়াল ও কমার্শিয়াল টাওয়ার।',
    plot: 'প্লট-৫/এ, ব্লক-সি (সেন্ট্রাল এভিনিউ দক্ষিণ)',
    distance: 'মসজিদ কমপ্লেক্সের দক্ষিণ-পশ্চিমে (~৭০ মি.)',
    coords: '23.790150° N, 90.460120° E',
    road: '৪০ ফুট সেন্ট্রাল এভিনিউ ও ওয়েস্ট কানেক্টর রোড',
    position: new THREE.Vector3(-10, 16, 58),
    camTarget: new THREE.Vector3(-10, 12, 58),
    camPos: new THREE.Vector3(-10, 42, 110)
  },
  golphagriho: {
    id: 'golphagriho',
    category: 'golphagriho',
    nameBn: 'গল্ফগৃহ (GOLPHAGRIHO)',
    nameEn: 'Golphagriho Pavilion & Putting Green',
    icon: '⛳',
    typeBadge: 'গল্ফ ও বিনোদন প্যাভিলিয়ন',
    status: 'ম্যানিকিউরড পাটিং গ্রিন ও আধুনিক উডেন প্যাভিলিয়ন প্রস্তুত',
    desc: 'গুগল ম্যাপসে চিহ্নিত "GOLPHAGRIHO" ভেন্যু। সেন্ট্রাল টাওয়ারের পশ্চিমে অবস্থিত সবুজ ঘাসের পাটিং গ্রিন, ক্লাবহাউজ প্যাভিলিয়ন, কাঠ-পারগোলা শেড ও সুসজ্জিত বাগান সংবলিত রিইউনিয়ন বিনোদন জোন।',
    plot: 'প্লট-৮, ব্লক-সি (মিডল স্পাইন)',
    distance: 'সেন্ট্রাল টাওয়ারের পশ্চিমে (~৫৫ মি.)',
    coords: '23.790100° N, 90.459550° E',
    road: 'সেন্ট্রাল এভিনিউ ও ওয়েস্ট কানেক্টর করিডোর',
    position: new THREE.Vector3(-65, 8, 58),
    camTarget: new THREE.Vector3(-65, 4, 58),
    camPos: new THREE.Vector3(-65, 30, 95)
  },
  prime_tower: {
    id: 'prime_tower',
    category: 'prime_tower',
    nameBn: 'প্রাইম টাওয়ার (Prime Tower)',
    nameEn: 'Prime Tower Residential',
    icon: '🏗️',
    typeBadge: '৬-তলা রেসিডেন্সিয়াল কনস্ট্রাকশন',
    status: 'আরসিসি কলাম ফ্রেম ও লাল ইটের গাঁথুনি চলমান',
    desc: 'গুগল ম্যাপস স্যাটেলাইটে চিহ্নিত "Prime Tower"। সানভ্যালি ব্লক-সি এর পশ্চিম অংশে নির্মীয়মান ৬-তলা বিশিষ্ট আবাসিক ভবন। সুদৃঢ় আরসিসি ফ্রেম, বাঁশের স্ক্যাফোল্ডিং এবং সাইট বাউন্ডারি বিশিষ্ট স্থাপত্যিক ল্যান্ডমার্ক।',
    plot: 'প্লট-১১, ব্লক-সি পশ্চিম',
    distance: 'গল্ফগৃহের পশ্চিমে (~৫৫ মি.)',
    coords: '23.790050° N, 90.459020° E',
    road: 'ওয়েস্ট কানেক্টর রোড',
    position: new THREE.Vector3(-120, 14, 58),
    camTarget: new THREE.Vector3(-120, 8, 58),
    camPos: new THREE.Vector3(-120, 38, 102)
  },
  as_sunnah_kitchen: {
    id: 'as_sunnah_kitchen',
    category: 'kitchen',
    nameBn: 'আস-সুন্নাহ কেন্দ্রীয় কিচেন ও ক্যাটারিং',
    nameEn: 'As-Sunnah Foundation Central Kitchen',
    icon: '🍳',
    typeBadge: 'কেন্দ্রীয় কিচেন ও ক্যাটারিং কমপ্লেক্স',
    status: 'বাণিজ্যিক রান্নাঘর, কোল্ড স্টোরেজ ও ডেলিভারি ভ্যান প্রস্তুত',
    desc: 'গুগল ম্যাপস স্যাটেলাইটে চিহ্নিত "As Sunnah Kitchen"। চাইনিজ স্পোর্টস ক্লাবের ঠিক পশ্চিমে সাউথ এভিনিউতে অবস্থিত আস-সুন্নাহ ফাউন্ডেশনের কেন্দ্রীয় রান্না ও ক্যাটারিং কমপ্লেক্স। চতুর্দিক প্রাচীর ঘেরা এ প্রাঙ্গণে রয়েছে তিনটি ইন্ডাস্ট্রিয়াল এক্সহস্ট ডাক্ট, ডেলিভারি শাটার বে, উচ্চ ধারণক্ষমতার ওয়াটার ট্যাংক ও রিইউনিয়নের খাবার সরবরাহের লজিস্টিক সাপোর্ট।',
    plot: 'প্লট-১৬/বি, সাউথ এভিনিউ',
    distance: 'চাইনিজ স্পোর্টস ক্লাবের পশ্চিমে (~৭০ মি.)',
    coords: '23.789250° N, 90.459650° E',
    road: 'সাউথ এভিনিউ (চাইনিজ ক্লাবের সম্মুখ সড়ক)',
    position: new THREE.Vector3(-55, 9, 155),
    camTarget: new THREE.Vector3(-55, 4, 155),
    camPos: new THREE.Vector3(-55, 34, 195)
  },
  pravin_plot: {
    id: 'pravin_plot',
    category: 'pravin_plot',
    nameBn: 'রেহানা পারভীন প্লট (Rehana Pravin Plot)',
    nameEn: 'Rehana Pravin Plot',
    icon: '📍',
    typeBadge: 'চিহ্নিত সীমানা প্লট (ব্লক-সি)',
    status: 'চার কোণায় সাদা পিলারিং ও সবুজ হেজ বাউন্ডারি',
    desc: 'গুগল ম্যাপস স্যাটেলাইটে স্পষ্টভাবে চিহ্নিত দক্ষিণ-পশ্চিম কোণের "Rehana Pravin Plot"। সানভ্যালি ব্লক-সি এর অফিসিয়াল লেআউট অনুযায়ী চারটি কংক্রিট সীমানা পিলার ও পরিপাটি লন সম্বলিত নির্ধারিত প্লট।',
    plot: 'প্লট-৭, ব্লক-সি দক্ষিণ-পশ্চিম',
    distance: 'আস-সুন্নাহ কিচেনের পশ্চিমে (~৬০ মি.)',
    coords: '23.789200° N, 90.459080° E',
    road: 'সাউথ এভিনিউ পশ্চিম সংযোগ',
    position: new THREE.Vector3(-115, 6, 155),
    camTarget: new THREE.Vector3(-115, 2, 155),
    camPos: new THREE.Vector3(-115, 28, 192)
  }
};"""
    assert old_zones_end in content, "old_zones_end anchor not found"
    content = content.replace(old_zones_end, new_zones, 1)

    # 2. Add South Avenue & West Connector + new landmarks to updateMiniMap
    old_minimap_roads = """    // 1.5 South Connector Road (connecting Central Ave Z=0 straight South to China Field Z=117.5 along X=+15)
    const scX = toCanvasX(15);
    const scY_start = toCanvasY(0);
    const scY_end = toCanvasY(117.5);
    const scW = (8 / (this.mmXMax - this.mmXMin)) * w;
    ctx.fillRect(scX - scW / 2, scY_start, scW, scY_end - scY_start);
    ctx.fillStyle = '#64748b';
    ctx.font = '6.5px sans-serif';
    ctx.fillText('সাউথ রোড', scX + 6, (scY_start + scY_end) / 2);"""

    new_minimap_roads = """    // 1.5 South Connector Road (connecting Central Ave Z=0 straight South to China Field Z=117.5 along X=+15)
    const scX = toCanvasX(15);
    const scY_start = toCanvasY(0);
    const scY_end = toCanvasY(117.5);
    const scW = (8 / (this.mmXMax - this.mmXMin)) * w;
    ctx.fillRect(scX - scW / 2, scY_start, scW, scY_end - scY_start);
    ctx.fillStyle = '#64748b';
    ctx.font = '6.5px sans-serif';
    ctx.fillText('সাউথ রোড', scX + 6, (scY_start + scY_end) / 2);

    // 1.6 South Avenue (East-West Road running at Z = 120 in front of Chinese Sports Club & Kitchen)
    const saY = toCanvasY(120);
    const saX_start = toCanvasX(-170);
    const saX_end = toCanvasX(65);
    const saH = (8.0 / (this.mmZMax - this.mmZMin)) * h;
    ctx.fillStyle = '#334155';
    ctx.fillRect(saX_start, saY - saH / 2, saX_end - saX_start, saH);
    ctx.fillStyle = '#94a3b8';
    ctx.font = '6.5px sans-serif';
    ctx.fillText('সাউথ এভিনিউ', saX_start + 4, saY + 2);

    // 1.7 West Connector Sector Road (North-South at X = -95 connecting Z=0 to Z=120)
    const wcX = toCanvasX(-95);
    const wcY_start = toCanvasY(0);
    const wcY_end = toCanvasY(120);
    const wcW = (7.5 / (this.mmXMax - this.mmXMin)) * w;
    ctx.fillRect(wcX - wcW / 2, wcY_start, wcW, wcY_end - wcY_start);
    ctx.fillStyle = '#64748b';
    ctx.font = '6px sans-serif';
    ctx.fillText('কানেক্টর রোড', wcX + 5, (wcY_start + wcY_end) / 2);"""
    assert old_minimap_roads in content, "old_minimap_roads anchor not found"
    content = content.replace(old_minimap_roads, new_minimap_roads, 1)

    # 3. Add Landmark graphics to updateMiniMap
    old_minimap_shed = """    // 4b. Indoor Games Ground / Sunvalley Sports Shed (East Wing: X = +51, Z = +155)
    const inX = toCanvasX(51);
    const inY = toCanvasY(155);
    const inW = (32 / (this.mmXMax - this.mmXMin)) * w;
    const inH = (26 / (this.mmZMax - this.mmZMin)) * h;
    ctx.fillStyle = 'rgba(13, 148, 136, 0.65)';
    ctx.strokeStyle = '#14b8a6';
    ctx.fillRect(inX - inW / 2, inY - inH / 2, inW, inH);
    ctx.strokeRect(inX - inW / 2, inY - inH / 2, inW, inH);
    ctx.fillStyle = '#5eead4';
    ctx.font = '5.5px sans-serif';
    ctx.fillText('🏓 ইনডোর শেড', inX - 16, inY + 2);"""

    new_minimap_landmarks = """    // 4b. Indoor Games Ground / Sunvalley Sports Shed (East Wing: X = +51, Z = +155)
    const inX = toCanvasX(51);
    const inY = toCanvasY(155);
    const inW = (32 / (this.mmXMax - this.mmXMin)) * w;
    const inH = (26 / (this.mmZMax - this.mmZMin)) * h;
    ctx.fillStyle = 'rgba(13, 148, 136, 0.65)';
    ctx.strokeStyle = '#14b8a6';
    ctx.fillRect(inX - inW / 2, inY - inH / 2, inW, inH);
    ctx.strokeRect(inX - inW / 2, inY - inH / 2, inW, inH);
    ctx.fillStyle = '#5eead4';
    ctx.font = '5.5px sans-serif';
    ctx.fillText('🏓 ইনডোর শেড', inX - 16, inY + 2);

    // 4c. As-Sunnah Central Kitchen (South Tier: X = -55, Z = +155)
    const ktX = toCanvasX(-55);
    const ktY = toCanvasY(155);
    const ktW = (48 / (this.mmXMax - this.mmXMin)) * w;
    const ktH = (36 / (this.mmZMax - this.mmZMin)) * h;
    ctx.fillStyle = 'rgba(168, 85, 247, 0.45)';
    ctx.strokeStyle = '#c084fc';
    ctx.lineWidth = 1;
    ctx.fillRect(ktX - ktW / 2, ktY - ktH / 2, ktW, ktH);
    ctx.strokeRect(ktX - ktW / 2, ktY - ktH / 2, ktW, ktH);
    ctx.fillStyle = '#f3e8ff';
    ctx.font = '6px sans-serif';
    ctx.fillText('🍳 আস-সুন্নাহ কিচেন', ktX - 22, ktY + 2);

    // 4d. Rehana Pravin Plot (South-West Corner: X = -115, Z = +155)
    const pvX = toCanvasX(-115);
    const pvY = toCanvasY(155);
    const pvW = (38 / (this.mmXMax - this.mmXMin)) * w;
    const pvH = (30 / (this.mmZMax - this.mmZMin)) * h;
    ctx.fillStyle = 'rgba(59, 130, 246, 0.35)';
    ctx.strokeStyle = '#60a5fa';
    ctx.lineWidth = 1;
    ctx.fillRect(pvX - pvW / 2, pvY - pvH / 2, pvW, pvH);
    ctx.strokeRect(pvX - pvW / 2, pvY - pvH / 2, pvW, pvH);
    ctx.fillStyle = '#dbeafe';
    ctx.font = '5.5px sans-serif';
    ctx.fillText('📍 পারভীন প্লট', pvX - 16, pvY + 2);

    // 2.1 Central Angled High-Rise Tower (Middle Tier: X = -10, Z = +58, Rotated -28 deg)
    const ctX = toCanvasX(-10);
    const ctY = toCanvasY(58);
    const ctW = (34 / (this.mmXMax - this.mmXMin)) * w;
    const ctH = (24 / (this.mmZMax - this.mmZMin)) * h;
    ctx.save();
    ctx.translate(ctX, ctY);
    ctx.rotate(-28 * Math.PI / 180);
    ctx.fillStyle = 'rgba(30, 58, 138, 0.75)';
    ctx.strokeStyle = '#60a5fa';
    ctx.lineWidth = 1.2;
    ctx.fillRect(-ctW / 2, -ctH / 2, ctW, ctH);
    ctx.strokeRect(-ctW / 2, -ctH / 2, ctW, ctH);
    ctx.restore();
    ctx.fillStyle = '#93c5fd';
    ctx.font = '6.5px sans-serif';
    ctx.fillText('🏢 সেন্ট্রাল টাওয়ার', ctX - 22, ctY + 2);

    // 2.2 GOLPHAGRIHO Pavilion (Middle Tier: X = -65, Z = +58)
    const gpX = toCanvasX(-65);
    const gpY = toCanvasY(58);
    const gpW = (38 / (this.mmXMax - this.mmXMin)) * w;
    const gpH = (30 / (this.mmZMax - this.mmZMin)) * h;
    ctx.fillStyle = 'rgba(34, 197, 94, 0.45)';
    ctx.strokeStyle = '#4ade80';
    ctx.lineWidth = 1;
    ctx.fillRect(gpX - gpW / 2, gpY - gpH / 2, gpW, gpH);
    ctx.strokeRect(gpX - gpW / 2, gpY - gpH / 2, gpW, gpH);
    ctx.fillStyle = '#bbf7d0';
    ctx.font = '6.5px sans-serif';
    ctx.fillText('⛳ গল্ফগৃহ', gpX - 15, gpY + 2);

    // 2.3 Prime Tower Residential Construction (Middle Tier: X = -120, Z = +58)
    const ptX = toCanvasX(-120);
    const ptY = toCanvasY(58);
    const ptW = (34 / (this.mmXMax - this.mmXMin)) * w;
    const ptH = (26 / (this.mmZMax - this.mmZMin)) * h;
    ctx.fillStyle = 'rgba(234, 88, 12, 0.55)';
    ctx.strokeStyle = '#fb923c';
    ctx.lineWidth = 1;
    ctx.fillRect(ptX - ptW / 2, ptY - ptH / 2, ptW, ptH);
    ctx.strokeRect(ptX - ptW / 2, ptY - ptH / 2, ptW, ptH);
    ctx.fillStyle = '#fed7aa';
    ctx.font = '6px sans-serif';
    ctx.fillText('🏗️ প্রাইম টাওয়ার', ptX - 20, ptY + 2);"""
    assert old_minimap_shed in content, "old_minimap_shed anchor not found"
    content = content.replace(old_minimap_shed, new_minimap_landmarks, 1)

    # 4. Add drone tour waypoints
    old_drone_end = """      {
        name: 'শুভ্র কাশফুল চত্বর ও পূর্ব লেকফ্রন্ট',
        pos: new THREE.Vector3(120, 32, -40),
        target: new THREE.Vector3(150, 4, 25)
      }
    ];"""
    new_drone_end = """      {
        name: 'স্বাধীনতা সরণি ও আস-সুন্নাহ স্কিল ডেভেলপমেন্ট ইনস্টিটিউট',
        pos: new THREE.Vector3(-145, 42, 75),
        target: new THREE.Vector3(-185, 8, 135)
      },
      {
        name: 'সেন্ট্রাল অ্যাঙ্গেলড বহুতল টাওয়ার ও গল্ফগৃহ প্যাভিলিয়ন',
        pos: new THREE.Vector3(-35, 48, 115),
        target: new THREE.Vector3(-38, 12, 58)
      },
      {
        name: 'সাউথ এভিনিউ, আস-সুন্নাহ কেন্দ্রীয় কিচেন ও চাইনিজ স্পোর্টস ক্লাব',
        pos: new THREE.Vector3(-30, 45, 205),
        target: new THREE.Vector3(-20, 8, 155)
      }
    ];"""
    assert old_drone_end in content, "old_drone_end anchor not found"
    content = content.replace(old_drone_end, new_drone_end, 1)

    with open('web/app.js', 'w') as f:
        f.write(content)
    print("web/app.js updated successfully!")

def update_web_index():
    with open('web/index.html') as f:
        content = f.read()

    # 1. Add filter pills
    old_pills = """        <button class="filter-pill" data-category="gate">🚪 প্রধান তোরণ</button>
        <button class="filter-pill" data-category="lake">🌊 সানভ্যালি লেক</button>
      </div>"""

    new_pills = """        <button class="filter-pill" data-category="gate">🚪 প্রধান তোরণ</button>
        <button class="filter-pill" data-category="lake">🌊 সানভ্যালি লেক</button>
        <button class="filter-pill" data-category="tower">🏢 সেন্ট্রাল টাওয়ার</button>
        <button class="filter-pill" data-category="golphagriho">⛳ গল্ফগৃহ</button>
        <button class="filter-pill" data-category="prime_tower">🏗️ প্রাইম টাওয়ার</button>
        <button class="filter-pill" data-category="kitchen">🍳 আস-সুন্নাহ কিচেন</button>
        <button class="filter-pill" data-category="pravin_plot">📍 পারভীন প্লট</button>
      </div>"""
    assert old_pills in content, "old_pills anchor not found"
    content = content.replace(old_pills, new_pills, 1)

    # 2. Update search placeholder
    old_search = 'placeholder="ভেন্যু সার্চ (যেমন: মসজিদ কমপ্লেক্স, ক্রিকেট, ফুটবল, কাচ্চি)..."'
    new_search = 'placeholder="ভেন্যু সার্চ (যেমন: মসজিদ কমপ্লেক্স, সেন্ট্রাল টাওয়ার, গল্ফগৃহ, কিচেন, ক্রিকেট)..."'
    content = content.replace(old_search, new_search, 1)

    # 3. Bump version query
    content = re.sub(r'app\.js\?v=\d+', 'app.js?v=35', content)

    with open('web/index.html', 'w') as f:
        f.write(content)
    print("web/index.html updated successfully!")

def update_sw():
    with open('web/sw.js') as f:
        content = f.read()
    content = re.sub(r'const CACHE_NAME = [\'"][^\'"]+[\'"];', "const CACHE_NAME = 'reunion-venue-v35';", content)
    with open('web/sw.js', 'w') as f:
        f.write(content)
    print("web/sw.js cache version bumped to v35!")

if __name__ == '__main__':
    update_web_app()
    update_web_index()
    update_sw()
