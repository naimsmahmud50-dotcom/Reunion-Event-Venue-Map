#!/usr/bin/env python3
"""
Apply Phase 29 Web Application Updates:
1. Update ZONES in web/app.js for Mosque, Central Tower, Golphagriho, Prime Tower, and East Campus.
2. Update setupDroneTour() waypoints.
3. Update updateMiniMap() in web/app.js to render authentic 4-tier satellite ground truth.
4. Bump cache busters in web/index.html and web/sw.js to v=36.
"""

import re

# 1. Update web/app.js
with open("web/app.js", "r", encoding="utf-8") as f:
    code = f.read()

# Backup
with open("web/app.js.pre_phase29_bak", "w", encoding="utf-8") as f:
    f.write(code)

# 1.1 Replace ZONES.mosque position and plot
old_mosque_zone = '''  mosque: {
    id: 'mosque',
    category: 'mosque',
    nameBn: 'আস-সুন্নাহ মসজিদ কমপ্লেক্স (নামাজের স্থান)',
    nameEn: 'Mosjid Complex (Prayer Place)',
    icon: '🕌',
    typeBadge: 'মসজিদ কমপ্লেক্স (Mosjid Complex)',
    status: '৪-৫ তলা আরসিসি ফ্রেম ও লাল ইটের মসজিদ কমপ্লেক্স (নামাজ ও মূল সমাবেশ)',
    desc: 'ভিডিওতে নির্দেশিত চতুর্থ রিইউনিয়নের প্রধান "নামাজের স্থান" ও সেন্ট্রাল প্রোগ্রাম ভেন্যু। ৩২ কাঠার ওপর নির্মীয়মান ৪-৫ তলা বিশিষ্ট আস-সুন্নাহ মসজিদ কমপ্লেক্স (Mosjid Complex), যেখানে সমবেত সালাত, জুমার খুতবা ও রিইউনিয়নের মূল মঞ্চ আলোচনা ও সেমিনার অনুষ্ঠিত হবে।',
    plot: 'প্লট-৩, সেন্ট্রাল এভিনিউ দক্ষিণ ব্লক-সি (৩২ কাঠা)',
    distance: 'সেন্ট্রাল এভিনিউয়ের দক্ষিণ-পূর্বে (রোড ৩/বি ক্রসিংয়ের মুখোমুখি)',
    coords: '23.790513° N, 90.460636° E',
    road: '৪০ ফুট সেন্ট্রাল এভিনিউ ও সাউথ স্পোর্টস করিডোর',
    position: new THREE.Vector3(15, 17, 28),
    camTarget: new THREE.Vector3(15, 8, 28),
    camPos: new THREE.Vector3(15, 34, -18)
  },'''

new_mosque_zone = '''  mosque: {
    id: 'mosque',
    category: 'mosque',
    nameBn: 'আস-সুন্নাহ মসজিদ কমপ্লেক্স (নামাজের স্থান)',
    nameEn: 'Mosjid Complex (Prayer Place)',
    icon: '🕌',
    typeBadge: 'মসজিদ কমপ্লেক্স (Mosjid Complex)',
    status: '৪-৫ তলা আরসিসি ফ্রেম ও লাল ইটের মসজিদ কমপ্লেক্স (নামাজ ও মূল সমাবেশ)',
    desc: 'গুগল ম্যাপস ও ভিডিওতে নির্দেশিত চতুর্থ রিইউনিয়নের প্রধান "নামাজের স্থান" ও সেন্ট্রাল প্রোগ্রাম ভেন্যু। মাদরাসাতুস সুন্নাহর ঠিক পূর্বে ৪০-ফুট সেন্ট্রাল এভিনিউয়ের উত্তর পাশে ৩২ কাঠার ওপর নির্মীয়মান ৪-৫ তলা বিশিষ্ট আস-সুন্নাহ মসজিদ কমপ্লেক্স (Mosjid Complex), যেখানে সমবেত সালাত, জুমার খুতবা ও রিইউনিয়নের মূল অনুষ্ঠান অনুষ্ঠিত হবে।',
    plot: 'প্লট-১/৩, সেন্ট্রাল এভিনিউ উত্তর ব্লক-সি (৩২ কাঠা)',
    distance: 'মাদরাসাতুস সুন্নাহ ক্যাম্পাসের ঠিক পূর্বে, ৪০ ফুট সেন্ট্রাল এভিনিউয়ের উত্তর পাশে',
    coords: '23.790513° N, 90.460636° E',
    road: '৪০ ফুট সেন্ট্রাল এভিনিউ ও রোড ৩/বি করিডোর',
    position: new THREE.Vector3(25, 17, -28),
    camTarget: new THREE.Vector3(25, 8, -28),
    camPos: new THREE.Vector3(25, 34, 18)
  },
  east_campus: {
    id: 'east_campus',
    category: 'mosque',
    nameBn: 'আস-সুন্নাহ পূর্ব ক্যাম্পাস ও মিলনায়তন',
    nameEn: 'As-Sunnah Eastern Campus Wing',
    icon: '🏢',
    typeBadge: 'আস-সুন্নাহ পূর্ব ক্যাম্পাস',
    status: '২-তলা প্রাঙ্গণ ভবন ও উন্মুক্ত চত্বর প্রস্তুত',
    desc: 'গুগল ম্যাপস স্যাটেলাইটে দৃশ্যমান মসজিদ কমপ্লেক্সের পূর্ব পার্শ্বস্থ ২-তলা বিশিষ্ট আস-সুন্নাহ ক্যাম্পাস ও মিলনায়তন ভবন। উন্মুক্ত অভ্যন্তরীণ চত্বর ও সাউথ গেট সংবলিত শিক্ষা ও লজিস্টিক প্রাঙ্গণ।',
    plot: 'প্লট-১, সেন্ট্রাল এভিনিউ উত্তর-পূর্ব',
    distance: 'মসজিদ কমপ্লেক্সের ঠিক পূর্ব সংলগ্ন (~৫৫ মি.)',
    coords: '23.790600° N, 90.461200° E',
    road: '৪০ ফুট সেন্ট্রাল এভিনিউ',
    position: new THREE.Vector3(85, 8, -28),
    camTarget: new THREE.Vector3(85, 4, -28),
    camPos: new THREE.Vector3(85, 28, 15)
  },'''

assert old_mosque_zone in code, "old_mosque_zone not found!"
code = code.replace(old_mosque_zone, new_mosque_zone, 1)
print("1. Updated ZONES.mosque and added ZONES.east_campus.")

# 1.2 Replace central_tower, golphagriho, prime_tower
old_sat_zones = '''  central_tower: {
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
  },'''

new_sat_zones = '''  central_tower: {
    id: 'central_tower',
    category: 'tower',
    nameBn: 'সেন্ট্রাল অ্যাঙ্গেলড বহুতল টাওয়ার',
    nameEn: 'Central Angled High-Rise Tower',
    icon: '🏢',
    typeBadge: 'সেন্ট্রাল বহুতল টাওয়ার',
    status: '৭-তলা অ্যাঙ্গেলড কংক্রিট টাওয়ার ও টেরেস (নির্মীয়মান)',
    desc: 'গুগল ম্যাপস স্যাটেলাইট ইমেজে দৃশ্যমান মিডল ব্লকের আইকনিক অ্যাঙ্গেলড (২৮° কোণে স্থাপিত) বহুতল ভবন। আধুনিক আরসিসি ফ্রেমওয়ার্ক, স্টেপড রুফটপ টেরেস, কাঁচের কার্টেন ওয়াল এবং সেন্ট্রাল এভিনিউয়ের দিকে বিস্তৃত ড্রাইভওয়ে বিশিষ্ট প্রিমিয়াম রেসিডেন্সিয়াল ও কমার্শিয়াল টাওয়ার।',
    plot: 'প্লট-৫/এ, ব্লক-সি মিডল (সেন্ট্রাল এভিনিউ দক্ষিণ)',
    distance: 'মসজিদ কমপ্লেক্সের সরাসরি বিপরীতে সেন্ট্রাল এভিনিউয়ের দক্ষিণে (~৪৫ মি.)',
    coords: '23.790150° N, 90.460120° E',
    road: '৪০ ফুট সেন্ট্রাল এভিনিউ ও ওয়েস্ট কানেক্টর রোড',
    position: new THREE.Vector3(5, 16, 35),
    camTarget: new THREE.Vector3(5, 12, 35),
    camPos: new THREE.Vector3(5, 42, -15)
  },
  golphagriho: {
    id: 'golphagriho',
    category: 'golphagriho',
    nameBn: 'গল্ফগৃহ (GOLPHAGRIHO)',
    nameEn: 'Golphagriho Pavilion & Putting Green',
    icon: '⛳',
    typeBadge: 'গল্ফ ও বিনোদন প্যাভিলিয়ন',
    status: 'ম্যানিকিউরড পাটিং গ্রিন ও আধুনিক উডেন প্যাভিলিয়ন প্রস্তুত',
    desc: 'গুগল ম্যাপসে চিহ্নিত "GOLPHAGRIHO" ভেন্যু। সেন্ট্রাল টাওয়ারের পশ্চিমে ও সেন্ট্রাল এভিনিউয়ের সরাসরি দক্ষিণে অবস্থিত সবুজ ঘাসের পাটিং গ্রিন, ক্লাবহাউজ প্যাভিলিয়ন, কাঠ-পারগোলা শেড ও সুসজ্জিত বাগান সংবলিত রিইউনিয়ন বিনোদন জোন।',
    plot: 'প্লট-৮, ব্লক-সি মিডল (সেন্ট্রাল এভিনিউ দক্ষিণ)',
    distance: 'স্বদেশ ঈদগাহ ও খেলার মাঠের সরাসরি বিপরীতে দক্ষিণে (~৪৫ মি.)',
    coords: '23.790100° N, 90.459550° E',
    road: 'সেন্ট্রাল এভিনিউ ও ওয়েস্ট কানেক্টর করিডোর',
    position: new THREE.Vector3(-65, 8, 32),
    camTarget: new THREE.Vector3(-65, 4, 32),
    camPos: new THREE.Vector3(-65, 30, -10)
  },
  prime_tower: {
    id: 'prime_tower',
    category: 'prime_tower',
    nameBn: 'প্রাইম টাওয়ার (Prime Tower)',
    nameEn: 'Prime Tower Residential',
    icon: '🏗️',
    typeBadge: '৬-তলা রেসিডেন্সিয়াল কনস্ট্রাকশন',
    status: 'আরসিসি কলাম ফ্রেম ও লাল ইটের গাঁথুনি চলমান',
    desc: 'গুগল ম্যাপস স্যাটেলাইটে চিহ্নিত "Prime Tower"। সানভ্যালি ব্লক-সি এর ৩য় টিয়ার পশ্চিম অংশে নির্মীয়মান ৬-তলা বিশিষ্ট আবাসিক ভবন। সুদৃঢ় আরসিসি ফ্রেম, বাঁশের স্ক্যাফোল্ডিং এবং সাইট বাউন্ডারি বিশিষ্ট স্থাপত্যিক ল্যান্ডমার্ক।',
    plot: 'প্লট-১১, ব্লক-সি ৩য় টিয়ার পশ্চিম',
    distance: 'গল্ফগৃহের দক্ষিণ-পশ্চিমে (~৫৫ মি.)',
    coords: '23.790050° N, 90.459020° E',
    road: 'ওয়েস্ট কানেক্টর রোড',
    position: new THREE.Vector3(-120, 14, 85),
    camTarget: new THREE.Vector3(-120, 8, 85),
    camPos: new THREE.Vector3(-120, 38, 45)
  },'''

assert old_sat_zones in code, "old_sat_zones not found!"
code = code.replace(old_sat_zones, new_sat_zones, 1)
print("2. Updated ZONES for central_tower, golphagriho, and prime_tower.")

# 1.3 Replace drone waypoints
old_drone = '''      {
        name: 'আস-সুন্নাহ কেন্দ্রীয় মসজিদ (নামাজের স্থান ও মূল সমাবেশ)',
        pos: new THREE.Vector3(15, 36, -18),
        target: new THREE.Vector3(15, 8, 28)
      },'''

new_drone = '''      {
        name: 'আস-সুন্নাহ কেন্দ্রীয় মসজিদ (নামাজের স্থান ও মূল সমাবেশ)',
        pos: new THREE.Vector3(25, 36, 18),
        target: new THREE.Vector3(25, 8, -28)
      },'''

assert old_drone in code, "old_drone not found!"
code = code.replace(old_drone, new_drone, 1)

old_drone_tow = '''      {
        name: 'সেন্ট্রাল অ্যাঙ্গেলড বহুতল টাওয়ার ও গল্ফগৃহ প্যাভিলিয়ন',
        pos: new THREE.Vector3(-35, 48, 115),
        target: new THREE.Vector3(-38, 12, 58)
      },'''

new_drone_tow = '''      {
        name: 'সেন্ট্রাল অ্যাঙ্গেলড বহুতল টাওয়ার ও গল্ফগৃহ প্যাভিলিয়ন',
        pos: new THREE.Vector3(-30, 48, -15),
        target: new THREE.Vector3(-30, 10, 34)
      },'''

assert old_drone_tow in code, "old_drone_tow not found!"
code = code.replace(old_drone_tow, new_drone_tow, 1)
print("3. Updated Drone Tour waypoints.")

# 1.4 Replace updateMiniMap() landmarks
old_minimap_part = '''    // 2. Mosjid Complex Plinth (South-East Quadrant: X = +15, Z = +28)
    const mX = toCanvasX(15);
    const mY = toCanvasY(28);
    const mW = (66 / (this.mmXMax - this.mmXMin)) * w;
    const mH = (42 / (this.mmZMax - this.mmZMin)) * h;
    ctx.fillStyle = '#1e293b';
    ctx.strokeStyle = '#22c55e';
    ctx.lineWidth = 1.2;
    ctx.fillRect(mX - mW / 2, mY - mH / 2, mW, mH);
    ctx.strokeRect(mX - mW / 2, mY - mH / 2, mW, mH);
    ctx.fillStyle = '#f8fafc';
    ctx.font = '7.5px sans-serif';
    ctx.fillText('🕌 মসজিদ কমপ্লেক্স', mX - 25, mY + 3);'''

new_minimap_part = '''    // 2. Mosjid Complex Plinth (Tier 1 North: X = +25, Z = -28)
    const mX = toCanvasX(25);
    const mY = toCanvasY(-28);
    const mW = (66 / (this.mmXMax - this.mmXMin)) * w;
    const mH = (42 / (this.mmZMax - this.mmZMin)) * h;
    ctx.fillStyle = '#1e293b';
    ctx.strokeStyle = '#22c55e';
    ctx.lineWidth = 1.2;
    ctx.fillRect(mX - mW / 2, mY - mH / 2, mW, mH);
    ctx.strokeRect(mX - mW / 2, mY - mH / 2, mW, mH);
    ctx.fillStyle = '#f8fafc';
    ctx.font = '7.5px sans-serif';
    ctx.fillText('🕌 মসজিদ কমপ্লেক্স', mX - 25, mY + 3);

    // 2.0 As-Sunnah Eastern Campus Wing (Tier 1 East: X = +85, Z = -28)
    const ecX = toCanvasX(85);
    const ecY = toCanvasY(-28);
    const ecW = (38 / (this.mmXMax - this.mmXMin)) * w;
    const ecH = (30 / (this.mmZMax - this.mmZMin)) * h;
    ctx.fillStyle = 'rgba(30, 41, 59, 0.85)';
    ctx.strokeStyle = '#38bdf8';
    ctx.lineWidth = 1;
    ctx.fillRect(ecX - ecW / 2, ecY - ecH / 2, ecW, ecH);
    ctx.strokeRect(ecX - ecW / 2, ecY - ecH / 2, ecW, ecH);
    ctx.fillStyle = '#bae6fd';
    ctx.font = '6.5px sans-serif';
    ctx.fillText('পূর্ব ক্যাম্পাস', ecX - 16, ecY + 2);'''

assert old_minimap_part in code, "old_minimap_part not found!"
code = code.replace(old_minimap_part, new_minimap_part, 1)

old_minimap_sat = '''    // 2.1 Central Angled High-Rise Tower (Middle Tier: X = -10, Z = +58, Rotated -28 deg)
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
    ctx.strokeRect(ptX - ptW / 2, ptY - ptH / 2, ptW, ptH);'''

new_minimap_sat = '''    // 2.1 Central Angled High-Rise Tower (Tier 2 South: X = +5, Z = +35, Rotated -28 deg)
    const ctX = toCanvasX(5);
    const ctY = toCanvasY(35);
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

    // 2.2 GOLPHAGRIHO Pavilion (Tier 2 South: X = -65, Z = +32)
    const gpX = toCanvasX(-65);
    const gpY = toCanvasY(32);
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

    // 2.3 Prime Tower Residential Construction (Tier 3: X = -120, Z = +85)
    const ptX = toCanvasX(-120);
    const ptY = toCanvasY(85);
    const ptW = (34 / (this.mmXMax - this.mmXMin)) * w;
    const ptH = (26 / (this.mmZMax - this.mmZMin)) * h;
    ctx.fillStyle = 'rgba(234, 88, 12, 0.55)';
    ctx.strokeStyle = '#fb923c';
    ctx.lineWidth = 1;
    ctx.fillRect(ptX - ptW / 2, ptY - ptH / 2, ptW, ptH);
    ctx.strokeRect(ptX - ptW / 2, ptY - ptH / 2, ptW, ptH);'''

assert old_minimap_sat in code, "old_minimap_sat not found!"
code = code.replace(old_minimap_sat, new_minimap_sat, 1)
print("4. Updated updateMiniMap() landmarks.")

with open("web/app.js", "w", encoding="utf-8") as f:
    f.write(code)
print("SUCCESS: web/app.js updated.")

# 2. Update web/index.html cache busters to v=36
with open("web/index.html", "r", encoding="utf-8") as f:
    html = f.read()
html = re.sub(r'v=35', 'v=36', html)
with open("web/index.html", "w", encoding="utf-8") as f:
    f.write(html)
print("SUCCESS: web/index.html cache bumped to v=36.")

# 3. Update web/sw.js cache buster to v36
with open("web/sw.js", "r", encoding="utf-8") as f:
    sw = f.read()
sw = re.sub(r'v35', 'v36', sw)
with open("web/sw.js", "w", encoding="utf-8") as f:
    f.write(sw)
print("SUCCESS: web/sw.js cache bumped to v36.")
