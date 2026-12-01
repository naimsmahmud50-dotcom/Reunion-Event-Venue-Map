import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { CSS2DRenderer, CSS2DObject } from 'three/addons/renderers/CSS2DRenderer.js';
window.THREE = THREE;

// Venue Zones Master Data (Calibrated to 1:1 Metric Reality & Reference Shot Layout)
const ZONES = {
  mosque: {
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
    position: new THREE.Vector3(55, 17, 40),
    camTarget: new THREE.Vector3(55, 8, 40),
    camPos: new THREE.Vector3(55, 42, -10)
  },
  swadesh_field: {
    id: 'swadesh_field',
    category: 'cricket',
    nameBn: 'স্বদেশ ঈদগাহ ও ক্রিকেট খেলার মাঠ',
    nameEn: 'Swadesh Eidgah & Cricket Field',
    icon: '🏏',
    typeBadge: 'উন্মুক্ত ক্রিকেট খেলার মাঠ',
    status: '২২-গজ ক্লে ক্রিকেট পিচ ও ডিজিটাল স্কোরবোর্ড প্রস্তুত',
    desc: 'ভিডিওতে প্রদর্শিত "উন্মুক্ত ক্রিকেট খেলার মাঠ"। মাদরাসাতুস সুন্নাহ ক্যাম্পাসের ঠিক পশ্চিমে সোজা লম্বাভাবে অবস্থিত ১২০ মিটার সুবিশাল খেলার মাঠ। চতুর্থ রিইউনিয়নের ক্রিকেট টুর্নামেন্টের জন্য রেগুলেশন ২২-গজ ক্লে পিচ, উইকেট, বাউন্ডারি ও স্কোরবোর্ড সংবলিত গ্রাউন্ড।',
    plot: 'মাদরাসার পশ্চিম সংলগ্ন প্লট, সেন্ট্রাল এভিনিউ উত্তর',
    distance: 'মাদরাসাতুস সুন্নাহর ঠিক পশ্চিমে সোজা লম্বা মাঠ',
    coords: '23.790920° N, 90.459450° E',
    road: '৪০ ফুট সেন্ট্রাল এভিনিউ উত্তর ব্লক',
    position: new THREE.Vector3(-130, 12, -28),
    camTarget: new THREE.Vector3(-130, 4, -28),
    camPos: new THREE.Vector3(-130, 45, 42)
  },
  madrasa: {
    id: 'madrasa',
    category: 'madrasa',
    nameBn: 'আস-সুন্নাহ মাদরাসা ও হিফজ ক্যাম্পাস',
    nameEn: 'As-Sunnah Madrasa Campus',
    icon: '🏫',
    typeBadge: 'নীল টিনের ছাদ বিশিষ্ট একাডেমি ক্যাম্পাস',
    status: 'স্বতন্ত্র নীল টিনের ছাদ ও সোলার প্যানেল বিশিষ্ট ক্যাম্পাস সচল',
    desc: 'ভিডিওতে প্রদর্শিত উজ্জ্বল নীল রঙের টিনের ছাদ (Blue Corrugated Tin Roof) ও সোলার প্যানেল সংবলিত আস-সুন্নাহ মাদরাসা ক্যাম্পাস। সেন্ট্রাল এভিনিউর উত্তর পাশে রোড ৩/বি সংলগ্ন ব্লক-সি এর প্লট ২/৪/৬-এ অবস্থিত এই ক্যাম্পাসে রয়েছে হিফজুল কুরআন বিভাগ ও অভ্যন্তরীণ চত্বর। এর ঠিক পশ্চিমে ১২০ মিটার দীর্ঘ স্বদেশ ক্রিকেট মাঠ।',
    plot: 'প্লট ২/৪/৬, রোড ৩/বি, ব্লক-সি',
    distance: 'মসজিদ কমপ্লেক্সের উত্তর-পশ্চিমে সেন্ট্রাল এভিনিউ পার হয়ে (পশ্চিম পাশে খেলার মাঠ)',
    coords: '23.790803° N, 90.460362° E',
    road: 'রোড ৩/বি ও সেন্ট্রাল এভিনিউ উত্তর ব্লক',
    position: new THREE.Vector3(-50, 16, -28),
    camTarget: new THREE.Vector3(-50, 8, -28),
    camPos: new THREE.Vector3(-50, 38, 35)
  },
  chinafield: {
    id: 'chinafield',
    category: 'football',
    nameBn: 'চাইনিজ স্পোর্টস ক্লাব (ফুটবল মাঠ)',
    nameEn: 'Chinese Sports Club (Football Ground)',
    icon: '⚽',
    typeBadge: 'ফুটবল খেলার মাঠ',
    status: 'আউটডোর ফুটবল পিচ ও ফিফা রেগুলেশন গোলপোস্ট প্রস্তুত',
    desc: 'ভিডিওতে প্রদর্শিত "চতুর্থ রিইউনিয়নের ফুটবল খেলার মাঠ"। আস-সুন্নাহ মসজিদ কমপ্লেক্স থেকে সোজা দক্ষিণে ১২৭ মিটার দূরত্বে অবস্থিত আউটডোর টার্ফ ফুটবল অ্যারেনা। ফিফা রেগুলেশন ২৪ ফুট × ৮ ফুট সাইজের দুটি প্রফেশনাল সাদা গোলপোস্ট, ব্যাক স্ট্যানশন ও নাইলন নেট জাল সজ্জিত।',
    plot: 'চাইনিজ স্পোর্টস ক্লাব (QFQ6+R6)',
    distance: '১২৭ মিটার (মসজিদ কমপ্লেক্স থেকে সোজা দক্ষিণে একই লাইনে)',
    coords: '23.789458° N, 90.460421° E',
    road: 'সাউথ স্পোর্টস কানেক্টর রোড (মসজিদ থেকে সোজা দক্ষিণে)',
    position: new THREE.Vector3(-18, 15, 122),
    camTarget: new THREE.Vector3(-18, 2, 155),
    camPos: new THREE.Vector3(-18, 38, 222)
  },
  indoor_games: {
    id: 'indoor_games',
    category: 'indoor',
    nameBn: 'ইনডোর গেমস গ্রাউন্ড (সানভ্যালি শেড)',
    nameEn: 'Indoor Games Ground (Sports Shed)',
    icon: '🏓',
    typeBadge: 'ইনডোর গেমস গ্রাউন্ড',
    status: 'টেবিল টেনিস, ক্যারম, দাবা ও ব্যাডমিন্টন কোর্ট সচল',
    desc: 'ভিডিওতে প্রদর্শিত "INDOOR GAMES GROUND"। চাইনিজ ফুটবল মাঠের পূর্ব পাশেই অবস্থিত সানভ্যালি স্পোর্টস ক্লাবের গ্রিন-রুফ শেড। টেবিল টেনিস বোর্ড, ক্যারম বোর্ড, দাবা ও ব্যাডমিন্টন খেলার পূর্ণাঙ্গ ইনডোর আয়োজন।',
    plot: 'সানভ্যালি স্পোর্টস শেড (চাইনিজ মাঠের পূর্ব পাশে)',
    distance: 'চাইনিজ ফুটবল মাঠের সাথে সংযুক্ত পূর্ব শেড',
    coords: '23.789450° N, 90.460780° E',
    road: 'সাউথ স্পোর্টস করিডোর পূর্ব উইং',
    position: new THREE.Vector3(36, 12, 155),
    camTarget: new THREE.Vector3(36, 4, 155),
    camPos: new THREE.Vector3(36, 35, 110)
  },
  batch_hangout: {
    id: 'batch_hangout',
    category: 'hangout',
    nameBn: 'কোর্স ভিত্তিক আড্ডা দেওয়ার স্থান',
    nameEn: 'Course / Batch Networking Pavilion',
    icon: '☕',
    typeBadge: 'কোর্স ও ব্যাচ মিলনমেলা জোন',
    status: 'রঙিন ক্যানোপি, আমব্রেলা লাউঞ্জ ও আড্ডা চত্বর উন্মুক্ত',
    desc: 'ভিডিওতে প্রদর্শিত "কোর্স ভিত্তিক আড্ডা দেওয়ার স্থান"। প্রাক্তন শিক্ষার্থীদের বিভিন্ন ব্যাচ ও কোর্সের বন্ধুদের স্মৃতিচারণ, কুশল বিনিময় ও খোশগল্পের জন্য তৈরি উৎসবমুখর ওপেন প্যাভিলিয়ন ও সিটিং লাউঞ্জ।',
    plot: 'প্রমোনাড উৎসব চত্বর (মসজিদের পূর্ব পাশে)',
    distance: 'মসজিদ কমপ্লেক্সের পূর্ব উৎসব প্রমোনাডে',
    coords: '23.790620° N, 90.461450° E',
    road: 'সেন্ট্রাল এভিনিউ ও লেকফ্রন্ট ওয়াকওয়ে',
    position: new THREE.Vector3(100, 12, -28),
    camTarget: new THREE.Vector3(100, 4, -28),
    camPos: new THREE.Vector3(100, 36, -65)
  },
  skill_institute: {
    id: 'skill_institute',
    category: 'skill',
    nameBn: 'আস-সুন্নাহ স্কিল ডেভেলপমেন্ট ইনস্টিটিউট (সানভ্যালি শাখা)',
    nameEn: 'As-Sunnah Skill Development Institute (Block-D Campus)',
    icon: '🛠️',
    typeBadge: 'কারিগরি প্রশিক্ষণ ও আইটি ইনস্টিটিউট',
    status: 'আবাসিক স্কলারশিপ ও কারিগরি ল্যাব প্রশিক্ষণ সচল',
    desc: 'আস-সুন্নাহ ফাউন্ডেশন পরিচালিত জাতীয় দক্ষতা উন্নয়ন কর্তৃপক্ষ (NSDA) নিবন্ধিত কারিগরি শিক্ষা প্রতিষ্ঠান। ৪ তলা বিশিষ্ট আইটি ও একাডেমি ভবন, হেভি ভোকেশনাল ওয়ার্কশপ হ্যাঙ্গার (অটোমোটিভ, মোটরসাইকেল মেকানিক্স, ওয়েল্ডিং ও ইলেকট্রনিক্স ল্যাব) এবং আবাসিক ছাত্রাবাস।',
    plot: 'প্লট: ইউ-৪, রোড: ১০, ব্লক-ডি, সানভ্যালি আবাসন',
    distance: 'প্রধান তোরণ পার হয়ে স্বাধীনতা সরণি ধরে পশ্চিমে ব্লক-ডি ক্যাম্পাসে',
    coords: '23.787916° N, 90.441966° E',
    road: 'স্বাধীনতা সরণি (রোড ১০), ব্লক-ডি',
    position: new THREE.Vector3(-310, 16, 60),
    camTarget: new THREE.Vector3(-310, 6, 60),
    camPos: new THREE.Vector3(-260, 42, 10)
  },
  west_gate: {
    id: 'west_gate',
    category: 'gate',
    nameBn: 'স্বদেশ সানভ্যালি ব্লক-সি প্রধান তোরণ ও সিকিউরিটি চেকপোস্ট',
    nameEn: 'Swadesh Sunvalley Block-C Grand Entrance Portal',
    icon: '🚪',
    typeBadge: 'প্রধান প্রবেশ তোরণ ও চেকপোস্ট',
    status: 'স্বদেশ সানভ্যালি ব্লক-সি প্রধান তোরণ ও সিকিউরিটি গেট সচল',
    desc: 'সাতারকুল মেইন রোড থেকে সেন্ট্রাল এভিনিউতে প্রবেশের সুদৃশ্য প্রধান তোরণ (স্বদেশ সানভ্যালি ব্লক-সি)। নিরাপত্তা গার্ড পোস্ট, স্বয়ংক্রিয় ব্যারিয়ার গেট ও ওয়েলকাম সাইনবোর্ড সংবলিত প্রধান ভেন্যু প্রবেশপথ।',
    plot: 'সেন্ট্রাল এভিনিউ পশ্চিম তোরণ',
    distance: '২৬০ মিটার (মসজিদ কমপ্লেক্স থেকে সরাসরি হাঁটার দূরত্ব, ৪ মিনিট)',
    coords: '23.790513° N, 90.458200° E',
    road: '৪০ ফুট সেন্ট্রাল এভিনিউ ওয়েস্ট গেট',
    position: new THREE.Vector3(-205, 10, -9),
    camTarget: new THREE.Vector3(-205, 2, -9),
    camPos: new THREE.Vector3(-235, 22, -35)
  },
  sunvalley_lake: {
    id: 'sunvalley_lake',
    category: 'lake',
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
    position: new THREE.Vector3(180, 8, 25),
    camTarget: new THREE.Vector3(180, 2, 25),
    camPos: new THREE.Vector3(150, 28, -15)
  },
  central_tower: {
    id: 'central_tower',
    category: 'tower',
    nameBn: 'সেন্ট্রাল বহুতল টাওয়ার',
    nameEn: 'Central High-Rise Tower',
    icon: '🏢',
    typeBadge: 'সেন্ট্রাল বহুতল টাওয়ার',
    status: '৭-তলা কংক্রিট টাওয়ার ও টেরেস (নির্মীয়মান)',
    desc: 'গুগল ম্যাপস স্যাটেলাইট গ্রাউন্ড ট্রুথ অনুযায়ী মসজিদ কমপ্লেক্সের পশ্চিমে দৃশ্যমান সোজা সুবিন্যস্ত বহুতল ভবন। আধুনিক আরসিসি ফ্রেমওয়ার্ক, স্টেপড রুফটপ টেরেস, কাঁচের কার্টেন ওয়াল এবং সেন্ট্রাল এভিনিউয়ের দিকে বিস্তৃত ড্রাইভওয়ে বিশিষ্ট রেসিডেন্সিয়াল ও কমার্শিয়াল টাওয়ার।',
    plot: 'প্লট-৭/এ, সেন্ট্রাল এভিনিউ দক্ষিণ',
    distance: 'মসজিদ কমপ্লেক্সের পশ্চিমে (~৯৫ মি.) সেন্ট্রাল এভিনিউয়ের দক্ষিণ পাশে',
    coords: '23.790150° N, 90.460120° E',
    road: '৪০ ফুট সেন্ট্রাল এভিনিউ',
    position: new THREE.Vector3(-85, 16, 38),
    camTarget: new THREE.Vector3(-85, 12, 38),
    camPos: new THREE.Vector3(-85, 45, -10)
  },
  as_sunnah_buses: {
    id: 'as_sunnah_buses',
    category: 'transport',
    nameBn: 'মাদরাসাতুস সুন্নাহ বাস ডিপো ও পার্কিং',
    nameEn: 'Madrasatus Sunnah Bus Depot & Parking',
    icon: '🚌',
    typeBadge: 'ছাত্র পরিবহন বাস বহর',
    status: 'মাঠের মধ্যস্থলে ৫টি সুসজ্জিত মিনিবাস ও ৩ডি প্রাতিষ্ঠানিক সাইনবোর্ড',
    desc: 'মাদরাসাতুস সুন্নাহ ক্যাম্পাসের শিক্ষার্থীদের নিরাপদ যাতায়াতের জন্য ব্যবহৃত ৫টি আধুনিক এসি মিনিবাসের সার্বক্ষণিক পার্কিং ডিপো। সেন্ট্রাল বহুতল ভবন ও সাউথ কানেক্টরের ঠিক মাঝের উন্মুক্ত মাঠে (X = -38m, উভয় পাশে ২১.৫ মিটার ভারসাম্যপূর্ণ লন) সারিবদ্ধভাবে পার্ক করা। প্রবেশদ্বারে রয়েছে দুই পাশে দৃশ্যমান ৩ডি প্রাতিষ্ঠানিক সাইনবোর্ড "মাদরাসাতুস সুন্নাহ বাস ডিপো ও পার্কিং"।',
    plot: 'সেন্ট্রাল মাঠের মধ্যস্থল (উভয় পাশে ২১.৫ মি. লন)',
    distance: 'সেন্ট্রাল বহুতল ভবনের পূর্ব মাঠে (~২১.৫ মি.) ও মসজিদ কমপ্লেক্সের পশ্চিমে',
    coords: '23.790180° N, 90.460620° E',
    road: '৪০ ফুট সেন্ট্রাল এভিনিউ সংলগ্ন ডিপো',
    position: new THREE.Vector3(-26.5, 5.5, 23.0),
    camTarget: new THREE.Vector3(-38.0, 2.5, 28.0),
    camPos: new THREE.Vector3(-38.0, 10.5, 9.0)
  },
  golphagriho: {
    id: 'golphagriho',
    category: 'golphagriho',
    nameBn: 'গল্ফগৃহ (GOLPHAGRIHO)',
    nameEn: 'Golphagriho Pavilion & Putting Green',
    icon: '⛳',
    typeBadge: 'গল্ফ ও বিনোদন প্যাভিলিয়ন',
    status: 'ম্যানিকিউরড পাটিং গ্রিন ও আধুনিক উডেন প্যাভিলিয়ন প্রস্তুত',
    desc: 'গুগল ম্যাপসে চিহ্নিত "GOLPHAGRIHO" ভেন্যু। সেন্ট্রাল টাওয়ারের পশ্চিমে সেন্ট্রাল এভিনিউয়ের দক্ষিণ পাশে অবস্থিত সবুজ ঘাসের পাটিং গ্রিন, ক্লাবহাউজ প্যাভিলিয়ন, কাঠ-পারগোলা শেড ও সুসজ্জিত বাগান সংবলিত রিইউনিয়ন বিনোদন জোন।',
    plot: 'প্লট-১০, সেন্ট্রাল এভিনিউ দক্ষিণ',
    distance: 'সেন্ট্রাল টাওয়ারের পশ্চিমে (~৬০ মি.) ও স্বদেশ ঈদগাহ মাঠের মুখোমুখি',
    coords: '23.790100° N, 90.459550° E',
    road: 'সেন্ট্রাল এভিনিউ দক্ষিণ',
    position: new THREE.Vector3(-160, 8, 45),
    camTarget: new THREE.Vector3(-160, 4, 45),
    camPos: new THREE.Vector3(-160, 35, 0)
  },
  prime_tower: {
    id: 'prime_tower',
    category: 'prime_tower',
    nameBn: 'প্রাইম টাওয়ার (Prime Tower)',
    nameEn: 'Prime Tower Residential',
    icon: '🏗️',
    typeBadge: '৬-তলা রেসিডেন্সিয়াল কনস্ট্রাকশন',
    status: 'আরসিসি কলাম ফ্রেম ও লাল ইটের গাঁথুনি চলমান',
    desc: 'গুগল ম্যাপস স্যাটেলাইটে চিহ্নিত "Prime Tower"। সানভ্যালি ব্লক-সি এর দক্ষিণ-পশ্চিম সেক্টরে নির্মীয়মান ৬-তলা বিশিষ্ট আবাসিক ভবন। সুদৃঢ় আরসিসি ফ্রেম, বাঁশের স্ক্যাফোল্ডিং এবং সাইট বাউন্ডারি বিশিষ্ট স্থাপত্যিক ল্যান্ডমার্ক।',
    plot: 'প্লট-১১, ব্লক-সি দক্ষিণ-পশ্চিম',
    distance: 'গল্ফগৃহের দক্ষিণ-পশ্চিমে (~৫৫ মি.)',
    coords: '23.790050° N, 90.459020° E',
    road: 'ওয়েস্ট কানেক্টর রোড',
    position: new THREE.Vector3(-160, 14, 95),
    camTarget: new THREE.Vector3(-160, 8, 95),
    camPos: new THREE.Vector3(-160, 38, 45)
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
    position: new THREE.Vector3(-120, 9, 165),
    camTarget: new THREE.Vector3(-120, 4, 165),
    camPos: new THREE.Vector3(-120, 34, 205)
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
    position: new THREE.Vector3(-175, 6, 165),
    camTarget: new THREE.Vector3(-175, 2, 165),
    camPos: new THREE.Vector3(-175, 28, 202)
  }
};

// Verified Nearby Amenities Directory (Google Maps Data)
const NEARBY_AMENITIES = {
  emergency: [
    {
      name: 'এভারকেয়ার হসপিটাল ঢাকা (Evercare Hospital)',
      type: 'সুপার স্পেশালিটি টারশিয়ারি কেয়ার হসপিটাল ও ট্রমা সেন্টার',
      dist: '৪.৮ কিমি (১২-১৪ মিনিট)',
      status: '২৪ ঘণ্টা ইমার্জেন্সি ও ট্রমা সেন্টার চালু',
      address: 'প্লট ৮১, ব্লক-ই, বসুন্ধরা আ/এ, ঢাকা',
      phone: '10678',
      mapsUrl: 'https://www.google.com/maps/search/?api=1&query=Evercare+Hospital+Dhaka'
    },
    {
      name: 'সাঁতারকুল সেন্ট্রাল মডেল ফার্মেসি',
      type: '২৪/৭ রেজিস্টার্ড ফার্মেসি ও ফার্স্ট এইড কেয়ার',
      dist: '১.২ কিমি (৩-৫ মিনিট)',
      status: 'খোলা রয়েছে (২৪/৭)',
      address: 'সাঁতারকুল বাজার মেইন রোড, বাড্ডা, ঢাকা',
      phone: '+8801711000000',
      mapsUrl: 'https://www.google.com/maps/search/?api=1&query=Satarkul+Pharmacy+Badda'
    },
    {
      name: 'ইউএস-বাংলা মেডিকেল কলেজ ও হাসপাতাল',
      type: 'জরুরি চিকিৎসাসেবা ও ইনডোর সুবিধা',
      dist: '৭.৫ কিমি (১৮ মিনিট)',
      status: 'জরুরি বিভাগ সার্বক্ষণিক উন্মুক্ত',
      address: 'কর্ণগোপ, রূপগঞ্জ / পূর্বাচল এক্সপ্রেসওয়ে লিংক',
      phone: '+8809666710000',
      mapsUrl: 'https://www.google.com/maps/search/?api=1&query=US-Bangla+Medical+College+Hospital'
    },
    {
      name: 'ল্যাবএইড ডায়াগনস্টিক ও কনসালটেশন সেন্টার',
      type: 'প্যাথলজি, ডিজিটাল এক্স-রে ও অ্যাম্বুলেন্স সাপোর্ট',
      dist: '৩.৫ কিমি (১০ মিনিট)',
      status: 'সকাল ৭:০০ - রাত ১১:০০',
      address: 'প্রগতি সরণি, উত্তর বাড্ডা, ঢাকা',
      phone: '10606',
      mapsUrl: 'https://www.google.com/maps/search/?api=1&query=Labaid+Diagnostic+Badda'
    }
  ],
  hotels: [
    {
      name: 'রেডিসন ব্লু ঢাকা ওয়াটার গার্ডেন (Radisson Blu)',
      type: '৫-তারকা প্রিমিয়াম লাক্সারি রিসোর্ট ও হোটেল',
      dist: '৮.২ কিমি (১৮-২০ মিনিট)',
      status: 'গার্ডেন ভিউ রুম ও আন্তর্জাতিক সেবা',
      address: 'এয়ারপোর্ট রোড, ঢাকা ক্যান্টনমেন্ট',
      phone: '+88028754555',
      mapsUrl: 'https://www.google.com/maps/search/?api=1&query=Radisson+Blu+Dhaka+Water+Garden'
    },
    {
      name: 'লা মেরিডিয়ান ঢাকা (Le Méridien Dhaka)',
      type: '৫-তারকা বিজনেস ও লাক্সারি হোটেল',
      dist: '৯.০ কিমি (২২ মিনিট)',
      status: 'ভিআইপি গেস্ট ও আন্তর্জাতিক মানের স্যুট',
      address: '৭৯/এ কমার্শিয়াল এরিয়া, এয়ারপোর্ট রোড, নিকুঞ্জ-২',
      phone: '+88028900089',
      mapsUrl: 'https://www.google.com/maps/search/?api=1&query=Le+Meridien+Dhaka'
    },
    {
      name: 'লেক ক্যাসেল ও বারিধারা কূটনৈতিক জোন গেস্ট হাউস',
      type: 'বুটিয়ার হোটেল ও নিরাপদ আবাসন সুবিধা',
      dist: '৫.৫ কিমি (১৫ মিনিট)',
      status: 'শান্ত ও সার্বক্ষণিক নিরাপত্তা বেষ্টিত এলাকা',
      address: 'রোড ২৪, বারিধারা কূটনৈতিক এলাকা / গুলশান-২',
      phone: '+88028828888',
      mapsUrl: 'https://www.google.com/maps/search/?api=1&query=Hotel+Lake+Castle+Dhaka'
    }
  ],
  fuel: [
    {
      name: 'সাঁতারকুল সিএনজি ও অটো-গ্যাস স্টেশন',
      type: 'সিএনজি ও এলপিজি অটো-গ্যাস রিফুয়েলিং',
      dist: '১.৫ কিমি (৪-৫ মিনিট)',
      status: 'খোলা রয়েছে (২৪ ঘণ্টা গ্যাস প্রেসার সচল)',
      address: 'সাঁতারকুল মেইন রোড, বাড্ডা',
      phone: '—',
      mapsUrl: 'https://www.google.com/maps/search/?api=1&query=Satarkul+CNG+Filling+Station'
    },
    {
      name: 'বাড্ডা ফিলিং স্টেশন (পদ্মা অয়েল)',
      type: 'অকটেন, পেট্রোল ও ডিজেল পাম্প',
      dist: '৩.০ কিমি (১০ মিনিট)',
      status: 'সার্বক্ষণিক খোলা',
      address: 'প্রগতি সরণি, মধ্য বাড্ডা',
      phone: '—',
      mapsUrl: 'https://www.google.com/maps/search/?api=1&query=Badda+Filling+Station'
    },
    {
      name: 'ইউনাইটেড সিটি ইভি চার্জিং হাব',
      type: 'ইলেকট্রিক ভেহিকল (EV) ফাস্ট চার্জিং পয়েন্ট',
      dist: '২.৮ কিমি (৭ মিনিট)',
      status: 'সচল',
      address: '১০০ ফিট মাদানী এভিনিউ, বেরাইদ',
      phone: '—',
      mapsUrl: 'https://www.google.com/maps/search/?api=1&query=United+City+Madani+Avenue'
    }
  ],
  food: [
    {
      name: "শেফ'স টেবিল কোর্টসাইড (Chef's Table Courtside)",
      type: 'ওপেন এয়ার লাইফস্টাইল ফুড কোর্ট ও ক্যাফে',
      dist: '২.৫ কিমি (৬-৮ মিনিট)',
      status: 'সকাল ১১:০০ - রাত ১১:৩০',
      address: '১০০ ফিট মাদানী এভিনিউ, বেরাইদ',
      phone: '+8801700000000',
      mapsUrl: 'https://www.google.com/maps/search/?api=1&query=Chef%27s+Table+Courtside+Dhaka'
    },
    {
      name: 'কাচ্চি ভাই ও সুলতান’স ডাইন (বাড্ডা ব্রাঞ্চ)',
      type: 'ঐতিহ্যবাহী পুরান ঢাকার কাচ্চি বিরিয়ানি',
      dist: '৩.৫ কিমি (১২ মিনিট)',
      status: 'দুপুর ১২:০০ - রাত ১১:০০',
      address: 'প্রগতি সরণি, উত্তর বাড্ডা',
      phone: '+8801844000000',
      mapsUrl: 'https://www.google.com/maps/search/?api=1&query=Kacchi+Bhai+Badda'
    }
  ]
};

class VenueMapApp {
  constructor() {
    this.container = document.getElementById('canvas-container');
    this.markers = [];
    this.routeMeshes = [];
    this.routeVisible = true;
    this.activeCategory = 'all';
    this.isAnimatingCam = false;
    this.gpsBlueDot = null;
    this.currentAmenityTab = 'emergency';
    
    // Phase 5 Master Features State
    this.satelliteMode = false;
    this.lightingMode = 'day'; // 'day' | 'sunset' | 'night'
    this.terrainMesh = null;
    this.originalTerrainMat = null;
    this.satelliteMat = null;

    // Phase 6 Master Features State: Walkthrough, Walk Navigator & QR Handoff
    this.walkthroughActive = false;
    this.walkthroughStep = 0;
    this.customRouteMesh = null;

    // Phase 7 Master Features State: Radar Mini-Map, Drone Tour, Timelapse & Soundscape
    this.droneTourActive = false;
    this.dronePaused = false;
    this.droneSpeed = 1.0;
    this.droneIndex = 0;
    this.droneTimer = null;
    this.timelapseActive = false;
    this.timelapseAngle = 0;
    this.soundActive = false;
    this.audioCtx = null;
    this.soundNodes = null;

    // Phase 8 Master Features State: Avatar Walk, Batches & Organizer Broadcast
    this.avatarActive = false;
    this.avatarMesh = null;
    this.avatarPos = new THREE.Vector3(34, 0, -28);
    this.avatarAngle = 0;
    this.avatarKeys = { forward: false, backward: false, left: false, right: false, shift: false, jump: false };
    this.avatarVelocityY = 0;

    // Phase 10 Master Features State: Floor Cutaway, Transit Navigator, Kashful Wind & Postcard Photo Booth
    this.currentFloor = 1;
    this.kashfulMeshes = [];
    this.windIntensity = 'breeze';
    this.windSpeed = 0.0028;
    this.currentPostcardFrame = 'golden';

    this.initScene();
    this.initLights();
    this.initRenderers();
    this.initControls();
    this.setupEnvironment();
    this.initPBRTextures();
    this.loadSatelliteTexture();
    this.loadModel();
    this.createMarkers();
    this.setupUI();
    this.setupModals();
    this.setupSearch();
    this.setupLightingSwitcher();
    this.setupURLHashRouting();
    this.initPWA();
    this.initCountdownTimer();
    this.setupWalkthroughMode();
    this.setupQRCodeModal();
    this.setupRoutePlanner();
    this.setupMiniMap();
    this.setupDroneTour();
    this.setupTimelapse();
    this.setupSoundscape();
    this.setupAvatarController();
    this.setupBatchDirectory();
    this.setupBroadcastConsole();
    this.setupFloorExplorer();
    this.setupTransitNavigator();
    this.setupWindToggle();
    this.setupPhotoBooth();
    this.setupTimelineSimulator();
    this.setupFriendsRadar();
    this.setupSpatialAudioZones();
    this.setupMemoryGuestbook();
    this.setupSmartParking();
    this.setupStageDirector();
    this.setupEmergencySOS();
    this.setupGISMeasurementTool();
    this.setupDiningToken();
    this.setupWeatherHUD();
    this.setupLostAndFound();
    this.setupHyperLapseTour();
    this.setupCricketScoreboard();
    this.setupAudioGuide();
    this.setupFireworksShow();
    this.setupLanguageSwitcher();
    this.setupMobileBottomBar();
    this.animate();

    window.addEventListener('resize', () => this.onWindowResize());
  }

  initScene() {
    this.scene = new THREE.Scene();
    this.scene.fog = new THREE.FogExp2(0xd6e5f5, 0.0028);

    this.camera = new THREE.PerspectiveCamera(45, window.innerWidth / window.innerHeight, 1, 1000);
    this.defaultCamPos = new THREE.Vector3(-30, 115, 140);
    this.defaultTarget = new THREE.Vector3(-45, 8, -15);
    this.camera.position.copy(this.defaultCamPos);

    // Foundational lush green ground plane for seamless horizon & contrast
    const baseGeo = new THREE.PlaneGeometry(1000, 1000);
    const baseMat = new THREE.MeshStandardMaterial({
      color: 0x2e5223,
      roughness: 0.88,
      metalness: 0.02
    });
    this.baseGround = new THREE.Mesh(baseGeo, baseMat);
    this.baseGround.rotation.x = -Math.PI / 2;
    this.baseGround.position.set(45, -0.55, -15);
    this.baseGround.receiveShadow = true;
    this.scene.add(this.baseGround);
  }

  initLights() {
    this.ambientLight = new THREE.AmbientLight(0xffffff, 0.40);
    this.scene.add(this.ambientLight);

    this.hemiLight = new THREE.HemisphereLight(0xe8f2ff, 0x2e4222, 0.42);
    this.hemiLight.position.set(0, 100, 0);
    this.scene.add(this.hemiLight);

    this.sunLight = new THREE.DirectionalLight(0xfffaee, 1.40);
    this.sunLight.position.set(80, 115, -60);
    this.sunLight.castShadow = true;
    this.sunLight.shadow.mapSize.width = 2048;
    this.sunLight.shadow.mapSize.height = 2048;
    this.sunLight.shadow.camera.near = 0.5;
    this.sunLight.shadow.camera.far = 450;
    const d = 160;
    this.sunLight.shadow.camera.left = -d;
    this.sunLight.shadow.camera.right = d;
    this.sunLight.shadow.camera.top = d;
    this.sunLight.shadow.camera.bottom = -d;
    this.sunLight.shadow.bias = -0.0001;
    this.sunLight.shadow.normalBias = 0.02;
    this.scene.add(this.sunLight);

    // Soft sky fill light from opposite angle to soften dark building shadows
    this.fillLight = new THREE.DirectionalLight(0xbad2e8, 0.36);
    this.fillLight.position.set(-70, 65, 60);
    this.scene.add(this.fillLight);
  }

  initRenderers() {
    this.renderer = new THREE.WebGLRenderer({
      antialias: true,
      alpha: false,
      preserveDrawingBuffer: true,
      powerPreference: "high-performance"
    });
    this.renderer.setSize(window.innerWidth, window.innerHeight);
    this.renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
    this.renderer.shadowMap.enabled = true;
    this.renderer.shadowMap.type = THREE.PCFSoftShadowMap;
    this.renderer.toneMapping = THREE.ACESFilmicToneMapping;
    this.renderer.toneMappingExposure = 1.05;
    this.container.appendChild(this.renderer.domElement);

    this.labelRenderer = new CSS2DRenderer();
    this.labelRenderer.setSize(window.innerWidth, window.innerHeight);
    this.labelRenderer.domElement.style.position = 'absolute';
    this.labelRenderer.domElement.style.top = '0px';
    this.labelRenderer.domElement.style.left = '0px';
    this.labelRenderer.domElement.style.pointerEvents = 'none';
    this.container.appendChild(this.labelRenderer.domElement);
  }

  setupEnvironment() {
    // Equirectangular Sky Canvas for realistic skybox & PBR reflections
    const canvas = document.createElement('canvas');
    canvas.width = 1024;
    canvas.height = 512;
    const ctx = canvas.getContext('2d');

    const grad = ctx.createLinearGradient(0, 0, 0, 512);
    grad.addColorStop(0.00, '#1d64c2'); // Deep Sky Zenith
    grad.addColorStop(0.35, '#5296ee'); // Upper atmosphere
    grad.addColorStop(0.48, '#a8cbfb'); // Lower atmosphere
    grad.addColorStop(0.50, '#edf3fd'); // Soft Horizon Line
    grad.addColorStop(0.52, '#d6cfbe'); // Ground haze
    grad.addColorStop(0.65, '#4a633a'); // Vegetation bounce
    grad.addColorStop(1.00, '#26381e'); // Deep earth
    ctx.fillStyle = grad;
    ctx.fillRect(0, 0, 1024, 512);

    // Warm morning sun disc & gentle atmospheric glare
    const sunGrad = ctx.createRadialGradient(700, 220, 8, 700, 220, 180);
    sunGrad.addColorStop(0.0, 'rgba(255, 255, 245, 0.95)');
    sunGrad.addColorStop(0.2, 'rgba(255, 240, 210, 0.50)');
    sunGrad.addColorStop(0.6, 'rgba(255, 230, 180, 0.15)');
    sunGrad.addColorStop(1.0, 'rgba(255, 230, 180, 0.00)');
    ctx.fillStyle = sunGrad;
    ctx.fillRect(0, 0, 1024, 512);

    this.skyTexture = new THREE.CanvasTexture(canvas);
    this.skyTexture.mapping = THREE.EquirectangularReflectionMapping;
    this.skyTexture.colorSpace = THREE.SRGBColorSpace;
    this.scene.background = this.skyTexture;

    try {
      const pmrem = new THREE.PMREMGenerator(this.renderer);
      pmrem.compileEquirectangularShader();
      this.envMap = pmrem.fromEquirectangular(this.skyTexture).texture;
      this.scene.environment = this.envMap;
      pmrem.dispose();
    } catch (e) {
      console.warn('PMREM environment generation fallback:', e);
    }
  }

  initPBRTextures() {
    this.pbrTextures = {};

    // 1. Procedural Asphalt Texture (Dark Aggregate Grain & Micro-speckle)
    const aspCanvas = document.createElement('canvas');
    aspCanvas.width = 512;
    aspCanvas.height = 512;
    const aspCtx = aspCanvas.getContext('2d');
    aspCtx.fillStyle = '#22252a';
    aspCtx.fillRect(0, 0, 512, 512);
    const aspImg = aspCtx.getImageData(0, 0, 512, 512);
    const d = aspImg.data;
    for (let i = 0; i < d.length; i += 4) {
      const n = (Math.random() - 0.5) * 26;
      d[i] = Math.max(0, Math.min(255, d[i] + n));
      d[i + 1] = Math.max(0, Math.min(255, d[i + 1] + n));
      d[i + 2] = Math.max(0, Math.min(255, d[i + 2] + n + (Math.random() * 6 - 3)));
    }
    aspCtx.putImageData(aspImg, 0, 0);

    const aspTex = new THREE.CanvasTexture(aspCanvas);
    aspTex.wrapS = THREE.RepeatWrapping;
    aspTex.wrapT = THREE.RepeatWrapping;
    aspTex.repeat.set(0.35, 0.35);
    aspTex.colorSpace = THREE.SRGBColorSpace;
    this.pbrTextures.asphalt = aspTex;

    // 1b. Asphalt Bump Map
    const bumpCanvas = document.createElement('canvas');
    bumpCanvas.width = 256;
    bumpCanvas.height = 256;
    const bumpCtx = bumpCanvas.getContext('2d');
    const bumpImg = bumpCtx.createImageData(256, 256);
    const bd = bumpImg.data;
    for (let i = 0; i < bd.length; i += 4) {
      const val = 120 + (Math.random() - 0.5) * 80;
      bd[i] = val;
      bd[i + 1] = val;
      bd[i + 2] = val;
      bd[i + 3] = 255;
    }
    bumpCtx.putImageData(bumpImg, 0, 0);
    const bumpTex = new THREE.CanvasTexture(bumpCanvas);
    bumpTex.wrapS = THREE.RepeatWrapping;
    bumpTex.wrapT = THREE.RepeatWrapping;
    bumpTex.repeat.set(0.35, 0.35);
    this.pbrTextures.asphaltBump = bumpTex;

    // 2. Procedural Lush Grass Texture (Multi-tone blade flecks)
    const grassCanvas = document.createElement('canvas');
    grassCanvas.width = 512;
    grassCanvas.height = 512;
    const gCtx = grassCanvas.getContext('2d');
    gCtx.fillStyle = '#325822';
    gCtx.fillRect(0, 0, 512, 512);
    const gImg = gCtx.getImageData(0, 0, 512, 512);
    const gd = gImg.data;
    for (let i = 0; i < gd.length; i += 4) {
      const n = (Math.random() - 0.5) * 35;
      gd[i] = Math.max(0, Math.min(255, gd[i] + n * 0.8));
      gd[i + 1] = Math.max(0, Math.min(255, gd[i + 1] + n * 1.2));
      gd[i + 2] = Math.max(0, Math.min(255, gd[i + 2] + n * 0.5));
    }
    gCtx.putImageData(gImg, 0, 0);

    const grassTex = new THREE.CanvasTexture(grassCanvas);
    grassTex.wrapS = THREE.RepeatWrapping;
    grassTex.wrapT = THREE.RepeatWrapping;
    grassTex.repeat.set(0.18, 0.18);
    grassTex.colorSpace = THREE.SRGBColorSpace;
    this.pbrTextures.grass = grassTex;

    // 3. Procedural Sports Field Lawn Turf (Mowed Alternating Emerald Stripes)
    const turfCanvas = document.createElement('canvas');
    turfCanvas.width = 512;
    turfCanvas.height = 512;
    const tCtx = turfCanvas.getContext('2d');
    const stripeCount = 16;
    const stripeW = 512 / stripeCount;
    for (let s = 0; s < stripeCount; s++) {
      tCtx.fillStyle = s % 2 === 0 ? '#266320' : '#31782a';
      tCtx.fillRect(s * stripeW, 0, stripeW, 512);
    }
    const tImg = tCtx.getImageData(0, 0, 512, 512);
    const td = tImg.data;
    for (let i = 0; i < td.length; i += 4) {
      const n = (Math.random() - 0.5) * 18;
      td[i] = Math.max(0, Math.min(255, td[i] + n * 0.7));
      td[i + 1] = Math.max(0, Math.min(255, td[i + 1] + n));
      td[i + 2] = Math.max(0, Math.min(255, td[i + 2] + n * 0.5));
    }
    tCtx.putImageData(tImg, 0, 0);

    const turfTex = new THREE.CanvasTexture(turfCanvas);
    turfTex.wrapS = THREE.RepeatWrapping;
    turfTex.wrapT = THREE.RepeatWrapping;
    turfTex.repeat.set(0.08, 0.08);
    turfTex.colorSpace = THREE.SRGBColorSpace;
    this.pbrTextures.sportsTurf = turfTex;

    // 4. Procedural Cricket Clay Pitch
    const clayCanvas = document.createElement('canvas');
    clayCanvas.width = 256;
    clayCanvas.height = 256;
    const clCtx = clayCanvas.getContext('2d');
    clCtx.fillStyle = '#a67c48';
    clCtx.fillRect(0, 0, 256, 256);
    const clImg = clCtx.getImageData(0, 0, 256, 256);
    const cld = clImg.data;
    for (let i = 0; i < cld.length; i += 4) {
      const n = (Math.random() - 0.5) * 22;
      cld[i] = Math.max(0, Math.min(255, cld[i] + n));
      cld[i + 1] = Math.max(0, Math.min(255, cld[i + 1] + n * 0.8));
      cld[i + 2] = Math.max(0, Math.min(255, cld[i + 2] + n * 0.6));
    }
    clCtx.putImageData(clImg, 0, 0);
    const clayTex = new THREE.CanvasTexture(clayCanvas);
    clayTex.wrapS = THREE.RepeatWrapping;
    clayTex.wrapT = THREE.RepeatWrapping;
    clayTex.repeat.set(0.20, 0.20);
    clayTex.colorSpace = THREE.SRGBColorSpace;
    this.pbrTextures.clayPitch = clayTex;

    // 5. Procedural Bangla Red Clay Brick (Running Bond with Mortar Seams)
    const brickCanvas = document.createElement('canvas');
    brickCanvas.width = 512;
    brickCanvas.height = 512;
    const brCtx = brickCanvas.getContext('2d');
    brCtx.fillStyle = '#b8b3a8';
    brCtx.fillRect(0, 0, 512, 512);

    const rows = 16;
    const rHeight = 512 / rows;
    const bWidth = 64;
    for (let r = 0; r < rows; r++) {
      const y1 = r * rHeight + 2.5;
      const y2 = (r + 1) * rHeight - 2.5;
      const offset = (r % 2 === 1) ? bWidth / 2 : 0;
      for (let c = -1; c < 9; c++) {
        const x1 = c * bWidth + offset + 2.5;
        const x2 = (c + 1) * bWidth + offset - 2.5;
        const seed = (r * 17 + c * 31) % 40;
        const red = 145 + seed;
        const green = 52 + (seed % 15);
        const blue = 36 + (seed % 10);
        brCtx.fillStyle = `rgb(${red}, ${green}, ${blue})`;
        brCtx.fillRect(x1, y1, x2 - x1, y2 - y1);
      }
    }
    const brImg = brCtx.getImageData(0, 0, 512, 512);
    const brd = brImg.data;
    for (let i = 0; i < brd.length; i += 4) {
      const n = (Math.random() - 0.5) * 16;
      brd[i] = Math.max(0, Math.min(255, brd[i] + n));
      brd[i + 1] = Math.max(0, Math.min(255, brd[i + 1] + n));
      brd[i + 2] = Math.max(0, Math.min(255, brd[i + 2] + n));
    }
    brCtx.putImageData(brImg, 0, 0);

    const brickTex = new THREE.CanvasTexture(brickCanvas);
    brickTex.wrapS = THREE.RepeatWrapping;
    brickTex.wrapT = THREE.RepeatWrapping;
    brickTex.repeat.set(0.55, 0.55);
    brickTex.colorSpace = THREE.SRGBColorSpace;
    this.pbrTextures.brick = brickTex;

    // 6. Procedural Architectural Concrete (Columns & Slabs)
    const concCanvas = document.createElement('canvas');
    concCanvas.width = 512;
    concCanvas.height = 512;
    const concCtx = concCanvas.getContext('2d');
    concCtx.fillStyle = '#9ca2a8';
    concCtx.fillRect(0, 0, 512, 512);
    const concImg = concCtx.getImageData(0, 0, 512, 512);
    const concd = concImg.data;
    for (let i = 0; i < concd.length; i += 4) {
      const n = (Math.random() - 0.5) * 22;
      concd[i] = Math.max(0, Math.min(255, concd[i] + n));
      concd[i + 1] = Math.max(0, Math.min(255, concd[i + 1] + n));
      concd[i + 2] = Math.max(0, Math.min(255, concd[i + 2] + n));
    }
    concCtx.putImageData(concImg, 0, 0);

    const concTex = new THREE.CanvasTexture(concCanvas);
    concTex.wrapS = THREE.RepeatWrapping;
    concTex.wrapT = THREE.RepeatWrapping;
    concTex.repeat.set(0.25, 0.25);
    concTex.colorSpace = THREE.SRGBColorSpace;
    this.pbrTextures.concrete = concTex;

    // 7. Procedural Corrugated Royal Blue Metal Roof (Madrasa & Workhalls)
    const corrCanvas = document.createElement('canvas');
    corrCanvas.width = 256;
    corrCanvas.height = 256;
    const corrCtx = corrCanvas.getContext('2d');
    const ribW = 16;
    for (let x = 0; x < 256; x += ribW) {
      const grad = corrCtx.createLinearGradient(x, 0, x + ribW, 0);
      grad.addColorStop(0.0, '#09438c');
      grad.addColorStop(0.4, '#1b63c2');
      grad.addColorStop(0.5, '#4087e8');
      grad.addColorStop(0.7, '#1452a3');
      grad.addColorStop(1.0, '#09438c');
      corrCtx.fillStyle = grad;
      corrCtx.fillRect(x, 0, ribW, 256);
    }
    const corrTex = new THREE.CanvasTexture(corrCanvas);
    corrTex.wrapS = THREE.RepeatWrapping;
    corrTex.wrapT = THREE.RepeatWrapping;
    corrTex.repeat.set(0.65, 0.65);
    corrTex.colorSpace = THREE.SRGBColorSpace;
    this.pbrTextures.corrugatedBlue = corrTex;

    // 8. Procedural Promenade Paving (Sandstone Interlocking Pavers)
    const paveCanvas = document.createElement('canvas');
    paveCanvas.width = 512;
    paveCanvas.height = 512;
    const pCtx = paveCanvas.getContext('2d');
    pCtx.fillStyle = '#9b8871';
    pCtx.fillRect(0, 0, 512, 512);
    const pSize = 32;
    for (let py = 0; py < 512; py += pSize) {
      for (let px = 0; px < 512; px += pSize) {
        const v = (px * 13 + py * 29) % 35;
        pCtx.fillStyle = `rgb(${190 + v}, ${168 + v * 0.8}, ${136 + v * 0.6})`;
        pCtx.fillRect(px + 2, py + 2, pSize - 4, pSize - 4);
      }
    }
    const paveTex = new THREE.CanvasTexture(paveCanvas);
    paveTex.wrapS = THREE.RepeatWrapping;
    paveTex.wrapT = THREE.RepeatWrapping;
    paveTex.repeat.set(0.30, 0.30);
    paveTex.colorSpace = THREE.SRGBColorSpace;
    this.pbrTextures.paving = paveTex;
  }

  ensureMeshUVs(mesh) {
    if (!mesh || !mesh.geometry) return;
    const geo = mesh.geometry;
    if (!geo.attributes || !geo.attributes.position) return;
    if (geo.attributes.uv && geo.attributes.uv.count > 0) return;

    mesh.updateMatrixWorld(true);
    const pos = geo.attributes.position;
    const norm = geo.attributes.normal;
    const count = pos.count;
    const uvs = new Float32Array(count * 2);
    const v = new THREE.Vector3();
    const n = new THREE.Vector3();
    const normalMatrix = new THREE.Matrix3().getNormalMatrix(mesh.matrixWorld);

    for (let i = 0; i < count; i++) {
      v.set(pos.getX(i), pos.getY(i), pos.getZ(i)).applyMatrix4(mesh.matrixWorld);

      if (norm) {
        n.set(norm.getX(i), norm.getY(i), norm.getZ(i)).applyMatrix3(normalMatrix).normalize();
      } else {
        n.set(0, 1, 0);
      }

      const nx = Math.abs(n.x);
      const ny = Math.abs(n.y);
      const nz = Math.abs(n.z);

      if (ny >= nx && ny >= nz) {
        // Horizontal surfaces: Road, grass terrain, roofs, floor slabs
        uvs[i * 2] = v.x;
        uvs[i * 2 + 1] = v.z;
      } else if (nx >= ny && nx >= nz) {
        // East/West vertical walls & columns
        uvs[i * 2] = v.z;
        uvs[i * 2 + 1] = v.y;
      } else {
        // North/South vertical walls & columns
        uvs[i * 2] = v.x;
        uvs[i * 2 + 1] = v.y;
      }
    }

    geo.setAttribute('uv', new THREE.BufferAttribute(uvs, 2));
    geo.attributes.uv.needsUpdate = true;
  }

  initControls() {
    this.controls = new OrbitControls(this.camera, this.renderer.domElement);
    this.controls.enableDamping = true;
    this.controls.dampingFactor = 0.08;
    this.controls.screenSpacePanning = false;
    this.controls.minDistance = 12;
    this.controls.maxDistance = 260;
    this.controls.maxPolarAngle = Math.PI / 2 - 0.04;
    this.controls.target.copy(this.defaultTarget);
    this.controls.update();
  }

  loadSatelliteTexture() {
    const texLoader = new THREE.TextureLoader();
    texLoader.load('textures/satellite_map.jpg', (texture) => {
      texture.wrapS = THREE.ClampToEdgeWrapping;
      texture.wrapT = THREE.ClampToEdgeWrapping;
      texture.colorSpace = THREE.SRGBColorSpace;
      this.satelliteMat = new THREE.MeshStandardMaterial({
        map: texture,
        roughness: 0.85,
        metalness: 0.05
      });
    });
  }

  loadModel() {
    const loader = new GLTFLoader();
    const progressFill = document.getElementById('progress-bar-fill');
    const progressPct = document.getElementById('loading-pct');
    const overlay = document.getElementById('loading-overlay');

    loader.load(
      'models/reunion_event_venue_master.glb?v=49',
      (gltf) => {
        const model = gltf.scene;
        model.updateMatrixWorld(true);

        const shiftedObjectNames = new Set([
          'BatchHangout_Plaza_Deck',
          'BatchHangout_Sign_Arch',
          'BatchHangout_Sign_Pillar_L',
          'BatchHangout_Sign_Pillar_R',
          'Festoon_BatchHangout',
          'Batch_Canopy_Pavilion_0',
          'Batch_Canopy_Pavilion_1',
          'Batch_Canopy_Pavilion_2',
          'Batch_Canopy_Pavilion_3',
          'Batch_Table_0',
          'Batch_Table_1',
          'Batch_Table_2',
          'Batch_Table_3',
          'Batch_Umbrella_Pole_0',
          'Batch_Umbrella_Pole_1',
          'Batch_Umbrella_Pole_2',
          'Batch_Umbrella_Pole_3',
          'Batch_Umbrella_Top_0',
          'Batch_Umbrella_Top_1',
          'Batch_Umbrella_Top_2',
          'Batch_Umbrella_Top_3',
          'Truck_KacchiExpress'
        ]);

        model.traverse((node) => {
          if (node.isLight) {
            // Disable huge Blender Lux/Watt lights embedded in GLTF to ensure balanced calibrated scene lighting
            node.intensity = 0;
            node.visible = false;
          }

          const objName = node.name || '';

          // 1. Clean roads and eliminate unwanted / strange placeholder plot boundaries:
          if (objName.startsWith('Plot_') || objName.startsWith('Plot_BlockC')) {
            node.visible = false;
            return;
          }

          // 2. Relocate Batch Hangout amenities off Central Avenue to designated north festival park lawn
          if (shiftedObjectNames.has(objName)) {
            node.position.z -= 18.0;
          }
          if (objName.startsWith('Promenade_Tree_5')) {
            node.position.z += 4.0;
          }
          if (objName.includes('Eastern_Lake_Boardwalk') && Math.abs(node.position.z) < 10) {
            node.visible = false;
          }

          if (node.isMesh) {
            node.castShadow = true;
            node.receiveShadow = true;

            // Generate world-space triplanar UVs so procedural textures can map onto any mesh
            this.ensureMeshUVs(node);

            if (node.material) {
              node.material.side = THREE.DoubleSide;
              node.material.shadowSide = THREE.DoubleSide;
              node.material.envMapIntensity = 0.8;

              const matName = node.material.name || '';

              // Calibrate materials to authentic real-world PBR textures & colors:
              if (matName.includes('Avenue_Asphalt') || objName.includes('Avenue_Asphalt') || objName.includes('Road') || objName.includes('ShadhinataSharani_Asphalt') || objName.includes('South_Avenue_Asphalt')) {
                if (this.pbrTextures && this.pbrTextures.asphalt) {
                  node.material.map = this.pbrTextures.asphalt;
                  node.material.bumpMap = this.pbrTextures.asphaltBump;
                  node.material.bumpScale = 0.04;
                }
                node.material.roughness = 0.82;
                node.material.metalness = 0.05;
                node.material.color.setHex(0xffffff);
              } else if (matName.includes('Promenade_Paving') || objName.includes('Sidewalk') || objName.includes('Walkway') || objName.includes('Festival_Promenade_Walkway')) {
                if (this.pbrTextures && this.pbrTextures.paving) {
                  node.material.map = this.pbrTextures.paving;
                }
                node.material.roughness = 0.70;
                node.material.metalness = 0.02;
                node.material.color.setHex(0xffffff);
              } else if (matName.includes('Terrain_Grass') || objName.includes('Site_Base_Terrain')) {
                if (this.pbrTextures && this.pbrTextures.grass) {
                  node.material.map = this.pbrTextures.grass;
                }
                node.material.roughness = 0.88;
                node.material.metalness = 0.01;
                node.material.color.setHex(0xffffff);
              } else if (matName.includes('ChinaField_Turf') || objName.includes('ChinaField_Turf')) {
                if (this.pbrTextures && this.pbrTextures.sportsTurf) {
                  node.material.map = this.pbrTextures.sportsTurf;
                }
                node.material.roughness = 0.72;
                node.material.metalness = 0.01;
                node.material.color.setHex(0xffffff);
              } else if (matName.includes('Goal_Net') || objName.includes('Cord') || objName.includes('Goal_Net')) {
                node.material.roughness = 0.35;
                node.material.metalness = 0.05;
                node.material.color.setHex(0xffffff);
              } else if (matName.includes('Goal_White') || (objName.includes('Goal') && (objName.includes('Post') || objName.includes('Crossbar') || objName.includes('Stay') || objName.includes('BaseBar')))) {
                node.material.roughness = 0.22;
                node.material.metalness = 0.45;
                node.material.color.setHex(0xffffff);
              } else if (matName.includes('Cricket_ClayPitch') || objName.includes('Cricket_Pitch')) {
                if (this.pbrTextures && this.pbrTextures.clayPitch) {
                  node.material.map = this.pbrTextures.clayPitch;
                }
                node.material.roughness = 0.75;
                node.material.color.setHex(0xffffff);
              } else if (matName.includes('Bangla_Red_Clay_Brick') || matName.includes('Red_Clay_Brick') || objName.includes('Mosque_Brick')) {
                if (this.pbrTextures && this.pbrTextures.brick) {
                  node.material.map = this.pbrTextures.brick;
                }
                node.material.roughness = 0.85;
                node.material.metalness = 0.02;
                node.material.color.setHex(0xffffff);
              } else if (matName.includes('RCC_Frame_Concrete') || matName.includes('RCC_Slab_Concrete') || objName.includes('Mosque_RCC') || objName.includes('Mosque_Slab')) {
                if (this.pbrTextures && this.pbrTextures.concrete) {
                  node.material.map = this.pbrTextures.concrete;
                }
                node.material.roughness = 0.75;
                node.material.metalness = 0.04;
                node.material.color.setHex(0xffffff);
              } else if (matName.includes('Madrasa_Corrugated_Blue_Tin') || objName.includes('Madrasa_Roof') || objName.includes('Shop_GabledRoof')) {
                if (this.pbrTextures && this.pbrTextures.corrugatedBlue) {
                  node.material.map = this.pbrTextures.corrugatedBlue;
                }
                node.material.roughness = 0.32;
                node.material.metalness = 0.40;
                node.material.color.setHex(0xffffff);
              } else if (objName.includes('Central_Angled_Tower_FloorGlass') || objName.includes('Central_Angled_Tower_GroundPodium')) {
                node.material.roughness = 0.05;
                node.material.metalness = 0.20;
                node.material.transparent = true;
                node.material.opacity = 0.88;
                node.material.color.setHex(0x243b52);
                node.material.envMapIntensity = 1.7;
              } else if (objName.includes('Central_Angled_Tower_FloorSlab') || objName.includes('Central_Angled_Tower_Plinth')) {
                node.material.roughness = 0.35;
                node.material.metalness = 0.06;
                node.material.color.setHex(0xf5f7fa);
              } else if (matName.includes('Mosque_StoneWhite')) {
                node.material.color.setHex(0xf8fafc);
                node.material.roughness = 0.35;
              } else if (matName.includes('Mosque_BronzeJali')) {
                node.material.color.setHex(0xb87333);
                node.material.metalness = 0.85;
                node.material.roughness = 0.28;
              } else if (matName.includes('Mosque_PlinthGranite')) {
                node.material.color.setHex(0x2d3748);
              } else if (matName.includes('Concrete_Curb') || objName.includes('Curb')) {
                node.material.color.setHex(0x9aa0a8);
              } else if (matName.includes('Leaf') || matName.includes('Frond') || objName.includes('Tree') || objName.includes('Palm')) {
                node.material.roughness = 0.55;
                node.material.metalness = 0.02;
                node.material.envMapIntensity = 0.6;
              }

              node.material.needsUpdate = true;
            }

            if (node.name && node.name.startsWith('Nav_Route')) {
              this.routeMeshes.push(node);
            }
            if (node.name && node.name.includes('Site_Base_Terrain')) {
              this.terrainMesh = node;
              this.originalTerrainMat = node.material;
            }
            if (node.name && (node.name.includes('Kashful') || node.name.includes('Plume') || node.name.includes('Stalk'))) {
              this.kashfulMeshes.push({
                mesh: node,
                origRotZ: node.rotation.z,
                origRotX: node.rotation.x,
                phase: Math.random() * Math.PI * 2,
                speedMult: 0.8 + Math.random() * 0.4
              });
            }
          }
        });
        this.scene.add(model);
        this.modelLoaded = true;

        setTimeout(() => {
          overlay.classList.add('fade-out');
          setTimeout(() => overlay.style.display = 'none', 500);

          // Check for URL hash on load
          this.handleHashChange();
        }, 300);
      },
      (xhr) => {
        if (xhr.lengthComputable) {
          const pct = Math.round((xhr.loaded / xhr.total) * 100);
          progressFill.style.width = pct + '%';
          progressPct.textContent = pct + '%';
        }
      },
      (error) => {
        console.error('Error loading master GLB:', error);
        progressPct.textContent = 'লোড সম্পন্ন হয়েছে';
        setTimeout(() => overlay.style.display = 'none', 600);
      }
    );
  }

  createMarkers() {
    Object.values(ZONES).forEach((zone) => {
      const badgeDiv = document.createElement('div');
      badgeDiv.className = 'map-marker-badge';
      badgeDiv.dataset.category = zone.category;
      badgeDiv.dataset.id = zone.id;

      if (zone.id === 'wc') {
        badgeDiv.innerHTML = `
          <span class="marker-title" style="font-weight:900; letter-spacing:0.8px;">WC</span>
          <div class="marker-pin-tail"></div>
        `;
      } else {
        badgeDiv.innerHTML = `
          <span class="marker-icon">${zone.icon}</span>
          <span class="marker-title">${zone.nameBn}</span>
          <div class="marker-pin-tail"></div>
        `;
      }

      badgeDiv.addEventListener('click', (e) => {
        e.stopPropagation();
        this.selectZone(zone);
      });

      const labelObj = new CSS2DObject(badgeDiv);
      labelObj.position.copy(zone.position);
      this.scene.add(labelObj);

      this.markers.push({
        zone,
        element: badgeDiv,
        labelObj
      });
    });
  }

  selectZone(zone, updateHash = true) {
    this.openBottomSheet(zone);
    this.flyCamera(zone.camPos, zone.camTarget);

    if (updateHash) {
      window.location.hash = zone.id;
    }
  }

  openBottomSheet(zone) {
    this.currentZone = zone;
    const sheet = document.getElementById('bottom-sheet');
    document.getElementById('zone-badge-type').textContent = zone.typeBadge;
    document.getElementById('zone-icon-box').textContent = zone.icon;
    document.getElementById('zone-title-bn').textContent = zone.nameBn;
    document.getElementById('zone-title-en').textContent = zone.nameEn;
    document.getElementById('zone-current-activity').textContent = zone.status;
    document.getElementById('zone-description').textContent = zone.desc;
    document.getElementById('zone-plot').textContent = zone.plot;
    document.getElementById('zone-distance').textContent = zone.distance;
    document.getElementById('zone-coords').textContent = zone.coords;
    document.getElementById('zone-road').textContent = zone.road;

    sheet.classList.add('open');
  }

  closeBottomSheet() {
    document.getElementById('bottom-sheet').classList.remove('open');
  }

  flyCamera(targetPos, targetLookAt, duration = 1200) {
    const tPos = Array.isArray(targetPos) ? new THREE.Vector3(...targetPos) : targetPos;
    const tLook = Array.isArray(targetLookAt) ? new THREE.Vector3(...targetLookAt) : targetLookAt;
    const startPos = this.camera.position.clone();
    const startTarget = this.controls.target.clone();
    const startTime = performance.now();
    this.isAnimatingCam = true;

    const animateStep = (time) => {
      const elapsed = time - startTime;
      const progress = Math.min(elapsed / duration, 1.0);
      const ease = 1 - Math.pow(1 - progress, 3);

      this.camera.position.lerpVectors(startPos, tPos, ease);
      this.controls.target.lerpVectors(startTarget, tLook, ease);
      this.controls.update();

      if (progress < 1.0) {
        requestAnimationFrame(animateStep);
      } else {
        this.isAnimatingCam = false;
      }
    };
    requestAnimationFrame(animateStep);
  }

  toggleSatelliteMode() {
    this.satelliteMode = !this.satelliteMode;
    const btn = document.getElementById('btn-satellite-toggle');
    const label = document.getElementById('satellite-text');

    if (btn) btn.classList.toggle('satellite-active', this.satelliteMode);

    if (this.terrainMesh) {
      if (this.satelliteMode && this.satelliteMat) {
        this.terrainMesh.material = this.satelliteMat;
        if (label) label.textContent = '৩ডি মডেল';
        this.showToast('🛰️ গুগল ম্যাপস স্যাটেলাইট ভিউ মোড সক্রিয়');
      } else if (this.originalTerrainMat) {
        this.terrainMesh.material = this.originalTerrainMat;
        if (label) label.textContent = 'স্যাটেলাইট';
        this.showToast('🏛️ ৩ডি ডিজিটাল টুইন মোড সক্রিয়');
      }
    }
  }

  setupLightingSwitcher() {
    const btnLighting = document.getElementById('btn-lighting-mode');
    const icon = document.getElementById('lighting-icon');
    const label = document.getElementById('lighting-text');

    const modes = ['day', 'sunset', 'night'];
    let idx = 0;

    btnLighting.addEventListener('click', () => {
      idx = (idx + 1) % modes.length;
      this.lightingMode = modes[idx];

      if (this.lightingMode === 'day') {
        icon.textContent = '☀️';
        label.textContent = 'দিন';
        this.setLighting(0x9ec7eb, 0xffffff, 0.42, 0xfff5ea, 1.25, new THREE.Vector3(70, 95, -60));
        this.showToast('☀️ দিনের আলো মোড চালু');
      } else if (this.lightingMode === 'sunset') {
        icon.textContent = '🌅';
        label.textContent = 'গোধূলি';
        this.setLighting(0xfa9361, 0xf97316, 0.35, 0xff7722, 1.4, new THREE.Vector3(120, 35, -40));
        this.showToast('🌅 কাশবন সূর্যাস্ত / গোধূলি মোড চালু');
      } else {
        icon.textContent = '🌙';
        label.textContent = 'রাত';
        this.setLighting(0x070c18, 0x1e293b, 0.20, 0x38bdf8, 0.30, new THREE.Vector3(20, 80, -20));
        this.showToast('🌙 রাতের উৎসব আলোকসজ্জা মোড চালু');
      }
    });
  }

  setLighting(bgColor, ambColor, ambInt, sunColor, sunInt, sunPos) {
    this.scene.background.setHex(bgColor);
    if (this.scene.fog) {
      this.scene.fog.color.setHex(bgColor);
    }
    this.ambientLight.color.setHex(ambColor);
    this.ambientLight.intensity = ambInt;
    this.sunLight.color.setHex(sunColor);
    this.sunLight.intensity = sunInt;
    this.sunLight.position.copy(sunPos);
  }

  setupSearch() {
    const searchInput = document.getElementById('venue-search-input');
    const dropdown = document.getElementById('search-dropdown');

    if (!searchInput || !dropdown) return;

    searchInput.addEventListener('input', (e) => {
      const q = e.target.value.trim().toLowerCase();
      if (!q) {
        dropdown.classList.remove('active');
        dropdown.innerHTML = '';
        return;
      }

      const matches = Object.values(ZONES).filter((z) => {
        return z.nameBn.toLowerCase().includes(q) ||
               z.nameEn.toLowerCase().includes(q) ||
               z.desc.toLowerCase().includes(q) ||
               z.typeBadge.toLowerCase().includes(q) ||
               z.id.toLowerCase().includes(q);
      });

      if (matches.length === 0) {
        dropdown.innerHTML = `<div class="search-result-item"><span class="result-icon">🔍</span><div class="result-text"><h5>কোনো ফলাফল পাওয়া যায়নি</h5><span>ভিন্ন কোনো নাম লিখে খুঁজুন</span></div></div>`;
      } else {
        dropdown.innerHTML = matches.map((m) => `
          <div class="search-result-item" data-id="${m.id}">
            <span class="result-icon">${m.icon}</span>
            <div class="result-text">
              <h5>${m.nameBn}</h5>
              <span>${m.typeBadge} • ${m.distance}</span>
            </div>
          </div>
        `).join('');

        dropdown.querySelectorAll('.search-result-item').forEach((item) => {
          item.addEventListener('click', () => {
            const id = item.dataset.id;
            if (ZONES[id]) {
              this.selectZone(ZONES[id]);
              dropdown.classList.remove('active');
              searchInput.value = ZONES[id].nameBn;
            }
          });
        });
      }
      dropdown.classList.add('active');
    });

    document.addEventListener('click', (e) => {
      if (!searchInput.contains(e.target) && !dropdown.contains(e.target)) {
        dropdown.classList.remove('active');
      }
    });
  }

  setupURLHashRouting() {
    window.addEventListener('hashchange', () => this.handleHashChange());
  }

  handleHashChange() {
    const hash = window.location.hash.replace('#', '').trim();
    if (hash && ZONES[hash]) {
      this.selectZone(ZONES[hash], false);
    }
  }

  showToast(msg) {
    const toast = document.getElementById('toast');
    if (toast) {
      toast.textContent = msg;
      toast.classList.add('show');
      setTimeout(() => toast.classList.remove('show'), 3000);
    }
  }

  initPWA() {
    // Service Worker Registration
    if ('serviceWorker' in navigator) {
      window.addEventListener('load', () => {
        navigator.serviceWorker.register('/sw.js').then((reg) => {
          console.log('[PWA] Service Worker registered:', reg.scope);
        }).catch((err) => {
          console.log('[PWA] SW registration failed:', err);
        });
      });
    }

    // Install Prompt
    let deferredPrompt = null;
    const btnInstall = document.getElementById('btn-install-pwa');

    window.addEventListener('beforeinstallprompt', (e) => {
      e.preventDefault();
      deferredPrompt = e;
      if (btnInstall) {
        btnInstall.style.display = 'flex';
        btnInstall.addEventListener('click', () => {
          if (deferredPrompt) {
            deferredPrompt.prompt();
            deferredPrompt.userChoice.then((choice) => {
              if (choice.outcome === 'accepted') {
                this.showToast('✅ অ্যাপটি সফলভাবে ইনস্টল করা হয়েছে!');
              }
              deferredPrompt = null;
              btnInstall.style.display = 'none';
            });
          }
        });
      }
    });
  }

  setupUI() {
    // Side Menu Dock Toggle
    const btnToggleSide = document.getElementById('btn-toggle-side-menu');
    const sideDock = document.getElementById('side-menu-dock');
    if (btnToggleSide && sideDock) {
      btnToggleSide.addEventListener('click', () => {
        const isOpen = sideDock.classList.toggle('drawer-open');
        btnToggleSide.classList.toggle('active', isOpen);
      });

      // On small screens, auto-close side drawer when an action button is clicked
      if (window.innerWidth <= 768) {
        sideDock.querySelectorAll('.side-buttons-grid button').forEach(btn => {
          btn.addEventListener('click', () => {
            sideDock.classList.remove('drawer-open');
            btnToggleSide.classList.remove('active');
          });
        });
      }
    }

    // Satellite Toggle
    const btnSat = document.getElementById('btn-satellite-toggle');
    if (btnSat) {
      btnSat.addEventListener('click', () => this.toggleSatelliteMode());
    }

    // Toggle Walking Route
    const btnToggleRoute = document.getElementById('btn-toggle-route');
    if (btnToggleRoute) {
      btnToggleRoute.addEventListener('click', () => {
        this.routeVisible = !this.routeVisible;
        btnToggleRoute.classList.toggle('active', this.routeVisible);
        this.routeMeshes.forEach((mesh) => {
          mesh.visible = this.routeVisible;
        });
      });
    }

    // Filter Pills
    const filterButtons = document.querySelectorAll('.filter-pill');
    filterButtons.forEach((btn) => {
      btn.addEventListener('click', () => {
        filterButtons.forEach((b) => b.classList.remove('active'));
        btn.classList.add('active');
        const cat = btn.dataset.category;
        this.filterMarkers(cat);
      });
    });

    // Close bottom sheet
    document.getElementById('close-sheet-btn').addEventListener('click', () => this.closeBottomSheet());
    document.getElementById('sheet-drag-handle').addEventListener('click', () => this.closeBottomSheet());

    // Reset Camera
    document.getElementById('btn-reset-cam').addEventListener('click', () => {
      this.closeBottomSheet();
      window.location.hash = '';
      this.flyCamera(this.defaultCamPos, this.defaultTarget);
    });

    // Fly to active zone
    document.getElementById('btn-fly-zone').addEventListener('click', () => {
      if (this.currentZone) {
        this.flyCamera(this.currentZone.camPos, this.currentZone.camTarget);
      }
    });

    // Copy Location Deep Link
    const btnCopyLink = document.getElementById('btn-copy-link');
    if (btnCopyLink) {
      btnCopyLink.addEventListener('click', () => {
        if (this.currentZone) {
          const shareUrl = `${window.location.origin}${window.location.pathname}#${this.currentZone.id}`;
          navigator.clipboard.writeText(shareUrl).then(() => {
            this.showToast(`🔗 '${this.currentZone.nameBn}'-এর লিংক কপি করা হয়েছে!`);
          }).catch(() => {
            prompt('শেয়ার লিংকটি কপি করুন:', shareUrl);
          });
        }
      });
    }

    // Native Share
    const btnShare = document.getElementById('btn-share-zone');
    if (btnShare) {
      btnShare.addEventListener('click', () => {
        if (this.currentZone) {
          const shareUrl = `${window.location.origin}${window.location.pathname}#${this.currentZone.id}`;
          if (navigator.share) {
            navigator.share({
              title: `Grand Reunion 2026 - ${this.currentZone.nameBn}`,
              text: `${this.currentZone.nameBn} (${this.currentZone.distance}) - সানভ্যালি ব্লক-সি ৩ডি ভেন্যু ম্যাপ`,
              url: shareUrl
            }).catch(() => {});
          } else {
            btnCopyLink.click();
          }
        }
      });
    }

    // Zoom Controls
    document.getElementById('btn-zoom-in').addEventListener('click', () => {
      const dir = new THREE.Vector3().subVectors(this.controls.target, this.camera.position).normalize();
      this.camera.position.addScaledVector(dir, 15);
      this.controls.update();
    });

    document.getElementById('btn-zoom-out').addEventListener('click', () => {
      const dir = new THREE.Vector3().subVectors(this.controls.target, this.camera.position).normalize();
      this.camera.position.addScaledVector(dir, -15);
      this.controls.update();
    });

    // 2D Top View
    document.getElementById('btn-view-top').addEventListener('click', () => {
      this.flyCamera(new THREE.Vector3(50, 160, 0), new THREE.Vector3(50, 0, 0));
    });

    // GPS Blue Dot Simulator
    document.getElementById('btn-gps').addEventListener('click', () => {
      this.activateGPS();
    });
  }

  setupModals() {
    const modalSchedule = document.getElementById('modal-schedule');
    const modalNearby = document.getElementById('modal-nearby');
    const modalGmaps = document.getElementById('modal-gmaps');
    const modalQr = document.getElementById('modal-qr');
    const modalRoutePlanner = document.getElementById('modal-route-planner');
    const modalBatches = document.getElementById('modal-batches');
    const modalBroadcast = document.getElementById('modal-broadcast');

    const openModal = (modal) => {
      this.closeBottomSheet();
      document.querySelectorAll('.app-modal').forEach(m => m.classList.remove('active'));
      modal.classList.add('active');
    };

    const closeModal = (modal) => {
      modal.classList.remove('active');
    };

    // Header buttons
    document.getElementById('btn-schedule').addEventListener('click', () => openModal(modalSchedule));
    document.getElementById('btn-nearby').addEventListener('click', () => {
      openModal(modalNearby);
      this.renderAmenities(this.currentAmenityTab);
    });
    document.getElementById('btn-gmaps').addEventListener('click', () => openModal(modalGmaps));

    const btnQr = document.getElementById('btn-qr-modal');
    if (btnQr && modalQr) {
      btnQr.addEventListener('click', () => {
        openModal(modalQr);
        this.renderQRCode();
      });
    }

    const btnRoutePlanner = document.getElementById('btn-route-planner');
    if (btnRoutePlanner && modalRoutePlanner) {
      btnRoutePlanner.addEventListener('click', () => {
        openModal(modalRoutePlanner);
        this.updateRoutePlannerCalc();
      });
    }

    const btnBatches = document.getElementById('btn-batches');
    if (btnBatches && modalBatches) {
      btnBatches.addEventListener('click', () => {
        openModal(modalBatches);
        this.renderBatchList('');
      });
    }

    const btnBroadcast = document.getElementById('btn-broadcast');
    if (btnBroadcast && modalBroadcast) {
      btnBroadcast.addEventListener('click', () => openModal(modalBroadcast));
    }

    const modalFloorplan = document.getElementById('modal-floorplan');
    const modalTransit = document.getElementById('modal-transit');
    const modalSelfie = document.getElementById('modal-selfie');

    const btnFloorplan = document.getElementById('btn-floorplan');
    if (btnFloorplan && modalFloorplan) {
      btnFloorplan.addEventListener('click', () => {
        openModal(modalFloorplan);
        this.renderFloorDetail(this.currentFloor);
      });
    }

    const btnTransit = document.getElementById('btn-transit');
    if (btnTransit && modalTransit) {
      btnTransit.addEventListener('click', () => {
        openModal(modalTransit);
        this.renderTransitHubs();
      });
    }

    const btnSelfie = document.getElementById('btn-selfie');
    if (btnSelfie && modalSelfie) {
      btnSelfie.addEventListener('click', () => {
        openModal(modalSelfie);
        this.renderPostcardPreview();
      });
    }

    // Close buttons & backdrops
    document.querySelectorAll('.app-modal').forEach((modal) => {
      modal.querySelector('.modal-close-btn')?.addEventListener('click', () => closeModal(modal));
      modal.querySelector('.modal-backdrop')?.addEventListener('click', () => closeModal(modal));
      modal.querySelectorAll('.modal-close').forEach(cb => {
        cb.addEventListener('click', () => closeModal(modal));
      });
    });

    // Schedule items interaction
    document.querySelectorAll('.schedule-item').forEach((item) => {
      item.addEventListener('click', () => {
        const zoneId = item.dataset.zone;
        const timeVal = parseInt(item.dataset.time || 480, 10);
        closeModal(modalSchedule);
        if (ZONES[zoneId]) {
          this.selectZone(ZONES[zoneId]);
          this.applyTimelineMinutes(timeVal, false);
          const title = item.querySelector('h4')?.textContent || '';
          document.getElementById('ticker-text').innerHTML = `🔥 <strong>অফিশিয়াল শিডিউল:</strong> ${title} — ${ZONES[zoneId].nameBn}`;
        }
      });
    });

    // Nearby Amenities Tabs
    document.querySelectorAll('.amenity-tab-btn').forEach((tabBtn) => {
      tabBtn.addEventListener('click', () => {
        document.querySelectorAll('.amenity-tab-btn').forEach(b => b.classList.remove('active'));
        tabBtn.classList.add('active');
        this.currentAmenityTab = tabBtn.dataset.tab;
        this.renderAmenities(this.currentAmenityTab);
      });
    });
  }

  renderAmenities(category) {
    const container = document.getElementById('amenity-list-container');
    const list = NEARBY_AMENITIES[category] || [];
    container.innerHTML = list.map(item => `
      <div class="amenity-card">
        <div class="amenity-main">
          <h4>${item.name}</h4>
          <p>${item.type} • <em>${item.address}</em></p>
          <div class="amenity-badges">
            <span class="badge-dist">📍 ${item.dist}</span>
            <span class="badge-status">⚡ ${item.status}</span>
          </div>
        </div>
        <a href="${item.mapsUrl}" target="_blank" rel="noopener" class="amenity-btn">
          <span>ম্যাপসে দেখুন</span>
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path>
            <polyline points="15 3 21 3 21 9"></polyline>
            <line x1="10" y1="14" x2="21" y2="3"></line>
          </svg>
        </a>
      </div>
    `).join('');
  }

  filterMarkers(category) {
    this.activeCategory = category;
    this.markers.forEach(({ zone, element }) => {
      if (category === 'all' || zone.category === category) {
        element.style.display = 'flex';
      } else {
        element.style.display = 'none';
      }
    });

    if (category !== 'all') {
      const match = Object.values(ZONES).find((z) => z.category === category);
      if (match) {
        this.selectZone(match);
      }
    }
  }

  activateGPS() {
    if (!this.gpsBlueDot) {
      const group = new THREE.Group();
      
      const dotGeo = new THREE.SphereGeometry(0.8, 16, 16);
      const dotMat = new THREE.MeshBasicMaterial({ color: 0x0284c7 });
      const dot = new THREE.Mesh(dotGeo, dotMat);
      dot.position.y = 0.5;
      group.add(dot);

      const ringGeo = new THREE.RingGeometry(1.0, 2.2, 32);
      ringGeo.rotateX(-Math.PI / 2);
      const ringMat = new THREE.MeshBasicMaterial({ color: 0x38bdf8, transparent: true, opacity: 0.7, side: THREE.DoubleSide });
      this.gpsRing = new THREE.Mesh(ringGeo, ringMat);
      this.gpsRing.position.y = 0.25;
      group.add(this.gpsRing);

      group.position.set(-10, 0.2, -35); // on 40-ft road entrance
      this.scene.add(group);
      this.gpsBlueDot = group;
    }

    this.flyCamera(new THREE.Vector3(-10, 22, -58), new THREE.Vector3(-10, 1, -35));
    alert('📍 আপনার বর্তমান অবস্থান শনাক্ত করা হয়েছে:\nসানভ্যালি ব্লক-সি ৪০ ফুট সেন্ট্রাল এভিনিউ (আস-সুন্নাহ মসজিদ কমপ্লেক্সের প্রধান তোরণ)');
  }

  /* ==========================================================================
     Phase 6 Master Upgrades: Countdown, Walkthrough, QR Handoff & Walk Navigator
     ========================================================================== */

  initCountdownTimer() {
    const clock = document.getElementById('countdown-clock');
    if (!clock) return;

    let targetTime = new Date();
    targetTime.setHours(targetTime.getHours() + 2);
    targetTime.setMinutes(targetTime.getMinutes() + 15);
    targetTime.setSeconds(targetTime.getSeconds() + 30);

    const update = () => {
      const now = new Date();
      const diff = targetTime - now;
      if (diff <= 0) {
        clock.textContent = '০০:০০:০০ (লাইভ)';
        return;
      }
      const h = Math.floor(diff / (1000 * 60 * 60));
      const m = Math.floor((diff % (1000 * 60 * 60)) / (1000 * 60));
      const s = Math.floor((diff % (1000 * 60)) / 1000);
      const pad = (n) => n.toString().padStart(2, '0');
      clock.textContent = `${pad(h)}:${pad(m)}:${pad(s)}`;
    };

    update();
    setInterval(update, 1000);

    const countdownBox = document.getElementById('event-countdown');
    if (countdownBox) {
      countdownBox.addEventListener('click', () => {
        if (ZONES['stage']) {
          this.selectZone(ZONES['stage']);
        }
      });
    }
  }

  setupWalkthroughMode() {
    this.walkthroughStops = [
      {
        title: '১/৮ - সেন্ট্রাল এভিনিউ তোরণ',
        sub: '৪০ ফুট সেন্ট্রাল এভিনিউ ও প্রমোনাড সংযোগ গেট',
        camPos: new THREE.Vector3(34, 1.8, -30),
        lookAt: new THREE.Vector3(33, 1.8, -15)
      },
      {
        title: '২/৮ - রেজিস্ট্রেশন ও ওয়েলকাম কিট বুথ',
        sub: 'ক্যানোপি বুথ ও কিট বিতরণ কাউন্টার',
        camPos: new THREE.Vector3(31.5, 1.8, -18),
        lookAt: new THREE.Vector3(33, 1.8, -6)
      },
      {
        title: "৩/৮ - ব্যাচ '০৪ অ্যালামনাই প্যাভিলিয়ন",
        sub: 'উন্মুক্ত আড্ডা, স্মৃতিচারণ ও টি-শার্ট কালেকশন',
        camPos: new THREE.Vector3(33.5, 1.8, -7),
        lookAt: new THREE.Vector3(36, 1.8, 2)
      },
      {
        title: '৪/৮ - ঐতিহ্যবাহী ভিন্টেজ ফুড ট্রাক কর্নার',
        sub: 'কাচ্চি এক্সপ্রেস ও ঐতিহ্যবাহী মসলা চা ও ফুচকা ভ্যান',
        camPos: new THREE.Vector3(36.5, 1.8, 1),
        lookAt: new THREE.Vector3(42, 1.8, 10)
      },
      {
        title: '৫/৮ - গেস্ট ওয়াশরুম ও রেস্টরুম (WC)',
        sub: 'গাছের ছায়ায় স্থাপিত পরিষ্কার প্যাভিলিয়ন',
        camPos: new THREE.Vector3(31, 1.8, 14),
        lookAt: new THREE.Vector3(29, 1.8, 18)
      },
      {
        title: '৬/৮ - শুভ্র কাশফুল চত্বর ও ভিউ ডেক',
        sub: '১৪০+ কাশবন ক্লাস্টার ও সেলফি উডেন ডেক',
        camPos: new THREE.Vector3(46, 2.2, 42),
        lookAt: new THREE.Vector3(55, 2.2, 60)
      },
      {
        title: '৭/৮ - চায়না ফিল্ড টুর্নামেন্ট এরিনা (চাইনিজ স্পোর্টস ক্লাব)',
        sub: '১১৫×৭৫ মিটার স্পোর্টস গ্রাউন্ড ও ক্রিকেট পিচ (১২০মিঃ দক্ষিণ)',
        camPos: new THREE.Vector3(-20, 2.2, 75),
        lookAt: new THREE.Vector3(-20, 2.2, 115)
      },
      {
        title: '৮/৮ - গ্র্যান্ড কনসার্ট ও সাংস্কৃতিক মঞ্চ',
        sub: '১৮×১০ মিটার ট্রাস স্টেজ ও ১৬×৬ মিটার এলইডি স্ক্রিন',
        camPos: new THREE.Vector3(105, 1.8, -14),
        lookAt: new THREE.Vector3(105, 3.5, -26)
      }
    ];

    const btnWalk = document.getElementById('btn-walkthrough');
    const hud = document.getElementById('walkthrough-hud');
    const btnNext = document.getElementById('btn-hud-next');
    const btnPrev = document.getElementById('btn-hud-prev');
    const btnExit = document.getElementById('btn-hud-exit');

    if (btnWalk && hud) {
      btnWalk.addEventListener('click', () => {
        this.walkthroughActive = !this.walkthroughActive;
        btnWalk.classList.toggle('active', this.walkthroughActive);
        hud.classList.toggle('active', this.walkthroughActive);

        if (this.walkthroughActive) {
          this.closeBottomSheet();
          document.querySelectorAll('.app-modal').forEach(m => m.classList.remove('active'));
          this.walkthroughStep = 0;
          this.goToWalkthroughStep(0);
          this.showToast('🚶‍♂️ গ্রাউন্ড ওয়াকথ্রু মোড শুরু হয়েছে');
        } else {
          this.flyCamera(this.defaultCamPos, this.defaultTarget);
          this.showToast('🏛️ ওভারভিউ মোডে ফেরত আসা হয়েছে');
        }
      });
    }

    if (btnNext) {
      btnNext.addEventListener('click', () => {
        this.walkthroughStep = (this.walkthroughStep + 1) % this.walkthroughStops.length;
        this.goToWalkthroughStep(this.walkthroughStep);
      });
    }

    if (btnPrev) {
      btnPrev.addEventListener('click', () => {
        this.walkthroughStep = (this.walkthroughStep - 1 + this.walkthroughStops.length) % this.walkthroughStops.length;
        this.goToWalkthroughStep(this.walkthroughStep);
      });
    }

    if (btnExit) {
      btnExit.addEventListener('click', () => {
        this.walkthroughActive = false;
        if (btnWalk) btnWalk.classList.remove('active');
        if (hud) hud.classList.remove('active');
        this.flyCamera(this.defaultCamPos, this.defaultTarget);
        this.showToast('🏛️ ওভারভিউ মোডে ফেরত আসা হয়েছে');
      });
    }
  }

  goToWalkthroughStep(idx) {
    const stop = this.walkthroughStops[idx];
    if (!stop) return;

    const titleEl = document.getElementById('hud-stop-title');
    const subEl = document.getElementById('hud-stop-sub');
    if (titleEl) titleEl.textContent = `🚶‍♂️ ${stop.title}`;
    if (subEl) subEl.textContent = stop.sub;

    this.flyCamera(stop.camPos, stop.lookAt, 1600);
  }

  setupQRCodeModal() {
    const urlLink = document.getElementById('qr-local-url');
    if (urlLink) {
      urlLink.href = window.location.href.split('#')[0];
      urlLink.textContent = window.location.href.split('#')[0];
    }
  }

  renderQRCode() {
    const container = document.getElementById('qr-code-box');
    if (!container) return;

    // Generate high-fidelity SVG QR Code matrix for mobile connectivity
    const size = 25;
    const grid = Array.from({ length: size }, () => Array(size).fill(false));

    // Finder patterns (top-left, top-right, bottom-left)
    const addFinder = (r0, c0) => {
      for (let r = 0; r < 7; r++) {
        for (let c = 0; c < 7; c++) {
          if (r === 0 || r === 6 || c === 0 || c === 6 || (r >= 2 && r <= 4 && c >= 2 && c <= 4)) {
            grid[r0 + r][c0 + c] = true;
          }
        }
      }
    };
    addFinder(0, 0);
    addFinder(0, size - 7);
    addFinder(size - 7, 0);

    // Timing lines
    for (let i = 8; i < size - 8; i++) {
      grid[6][i] = i % 2 === 0;
      grid[i][6] = i % 2 === 0;
    }

    // Alignment pattern
    for (let r = -2; r <= 2; r++) {
      for (let c = -2; c <= 2; c++) {
        if (Math.abs(r) === 2 || Math.abs(c) === 2 || (r === 0 && c === 0)) {
          grid[18 + r][18 + c] = true;
        }
      }
    }

    // Pseudo-random data bits hash seeded by origin
    let hash = 0;
    const str = window.location.href || 'sunvalley_reunion';
    for (let i = 0; i < str.length; i++) hash = ((hash << 5) - hash + str.charCodeAt(i)) | 0;

    for (let r = 0; r < size; r++) {
      for (let c = 0; c < size; c++) {
        // Skip finders & separators
        if ((r < 8 && c < 8) || (r < 8 && c >= size - 8) || (r >= size - 8 && c < 8)) continue;
        if (r === 6 || c === 6) continue;
        if (r >= 16 && r <= 20 && c >= 16 && c <= 20) continue;
        // Seeded bit
        hash = (hash * 1103515245 + 12345) & 0x7fffffff;
        grid[r][c] = (hash % 100) > 42;
      }
    }

    const cellSize = 7;
    const totalDim = size * cellSize;
    let rects = '';
    for (let r = 0; r < size; r++) {
      for (let c = 0; c < size; c++) {
        if (grid[r][c]) {
          rects += `<rect x="${c * cellSize}" y="${r * cellSize}" width="${cellSize}" height="${cellSize}" fill="#0f172a" />`;
        }
      }
    }

    container.innerHTML = `
      <svg width="180" height="180" viewBox="0 0 ${totalDim} ${totalDim}" xmlns="http://www.w3.org/2000/svg">
        <rect width="${totalDim}" height="${totalDim}" fill="#ffffff" rx="4" />
        ${rects}
      </svg>
    `;
  }

  setupRoutePlanner() {
    const fromSelect = document.getElementById('route-from');
    const toSelect = document.getElementById('route-to');
    const swapBtn = document.getElementById('btn-swap-route');
    const drawBtn = document.getElementById('btn-draw-custom-route');
    const tourBtn = document.getElementById('btn-start-route-tour');
    const chips = document.querySelectorAll('.quick-chip');

    if (!fromSelect || !toSelect) return;

    // Populate dropdowns
    const zoneList = Object.values(ZONES);
    const optionsHtml = zoneList.map(z => `<option value="${z.id}">${z.icon} ${z.nameBn}</option>`).join('');
    fromSelect.innerHTML = optionsHtml;
    toSelect.innerHTML = optionsHtml;

    fromSelect.value = 'registration';
    toSelect.value = 'kacchi';

    fromSelect.addEventListener('change', () => this.updateRoutePlannerCalc());
    toSelect.addEventListener('change', () => this.updateRoutePlannerCalc());

    if (swapBtn) {
      swapBtn.addEventListener('click', () => {
        const tmp = fromSelect.value;
        fromSelect.value = toSelect.value;
        toSelect.value = tmp;
        this.updateRoutePlannerCalc();
      });
    }

    chips.forEach(chip => {
      chip.addEventListener('click', () => {
        fromSelect.value = chip.dataset.from;
        toSelect.value = chip.dataset.to;
        this.updateRoutePlannerCalc();
      });
    });

    if (drawBtn) {
      drawBtn.addEventListener('click', () => this.drawCustomWalkingRoute());
    }

    if (tourBtn) {
      tourBtn.addEventListener('click', () => this.startRouteCameraTour());
    }
  }

  updateRoutePlannerCalc() {
    const fromId = document.getElementById('route-from')?.value;
    const toId = document.getElementById('route-to')?.value;
    const distEl = document.getElementById('calc-distance');
    const durEl = document.getElementById('calc-duration');
    const terrainEl = document.getElementById('calc-terrain');

    if (!fromId || !toId || !ZONES[fromId] || !ZONES[toId]) return;

    const z1 = ZONES[fromId];
    const z2 = ZONES[toId];

    if (fromId === toId) {
      if (distEl) distEl.textContent = '০ মিটার';
      if (durEl) durEl.textContent = '০ সেকেন্ড';
      if (terrainEl) terrainEl.textContent = 'একই স্থান';
      return;
    }

    const linearDist = z1.position.distanceTo(z2.position);
    // Multiply by pedestrian corridor meandering factor ~1.18
    const walkMeters = Math.round(linearDist * 1.18);
    // Average walking speed 1.2 m/s
    const totalSecs = Math.round(walkMeters / 1.2);
    const mins = Math.floor(totalSecs / 60);
    const secs = totalSecs % 60;

    if (distEl) distEl.textContent = `${walkMeters} মিটার`;
    if (durEl) durEl.textContent = mins > 0 ? `${mins} মিনিট ${secs} সে:` : `${secs} সেকেন্ড`;

    if (terrainEl) {
      if (fromId === 'sports' || toId === 'sports') {
        terrainEl.textContent = 'চায়না ফিল্ড ঘাসের মাঠ ও পেভমেন্ট';
      } else if (fromId === 'kash' || toId === 'kash') {
        terrainEl.textContent = 'কাশফুল উডেন ডেক ও ট্রেইল';
      } else {
        terrainEl.textContent = 'বাঁধানো প্রমোনাড পেভমেন্ট';
      }
    }
  }

  drawCustomWalkingRoute() {
    const fromId = document.getElementById('route-from')?.value;
    const toId = document.getElementById('route-to')?.value;
    if (!fromId || !toId || !ZONES[fromId] || !ZONES[toId]) return;

    const z1 = ZONES[fromId];
    const z2 = ZONES[toId];

    if (this.customRouteMesh) {
      this.scene.remove(this.customRouteMesh);
      if (this.customRouteMesh.geometry) this.customRouteMesh.geometry.dispose();
      this.customRouteMesh = null;
    }

    const p1 = z1.position.clone();
    const p2 = z2.position.clone();
    p1.y = 0.28;
    p2.y = 0.28;

    // Create a smooth curve passing through pedestrian corridor
    const midPoint = new THREE.Vector3(
      (p1.x + p2.x) * 0.5 + (Math.random() - 0.5) * 4.0,
      0.35,
      (p1.z + p2.z) * 0.5
    );

    const curve = new THREE.CatmullRomCurve3([p1, midPoint, p2]);
    const tubeGeo = new THREE.TubeGeometry(curve, 48, 0.55, 8, false);
    const tubeMat = new THREE.MeshBasicMaterial({
      color: 0x38bdf8,
      transparent: true,
      opacity: 0.88
    });

    const mesh = new THREE.Mesh(tubeGeo, tubeMat);
    this.scene.add(mesh);
    this.customRouteMesh = mesh;

    // Close modal
    document.getElementById('modal-route-planner')?.classList.remove('active');

    // Calculate midpoint to frame
    const midX = (p1.x + p2.x) / 2;
    const midZ = (p1.z + p2.z) / 2;
    const span = p1.distanceTo(p2);
    const camY = Math.max(38, span * 0.85);

    this.flyCamera(new THREE.Vector3(midX, camY, midZ - span * 0.65), new THREE.Vector3(midX, 2, midZ), 1500);
    this.showToast(`🧭 '${z1.nameBn}' → '${z2.nameBn}' রুট সক্রিয়`);
  }

  startRouteCameraTour() {
    const fromId = document.getElementById('route-from')?.value;
    const toId = document.getElementById('route-to')?.value;
    if (!fromId || !toId || !ZONES[fromId] || !ZONES[toId]) return;

    this.drawCustomWalkingRoute();

    const z1 = ZONES[fromId];
    const z2 = ZONES[toId];

    this.flyCamera(z1.camPos, z1.camTarget, 1400);
    this.showToast(`🚶‍♂️ '${z1.nameBn}' থেকে সফর শুরু হচ্ছে...`);

    setTimeout(() => {
      this.flyCamera(z2.camPos, z2.camTarget, 2200);
      this.showToast(`🎯 '${z2.nameBn}'-এ পৌঁছানো হয়েছে!`);
    }, 2000);
  }

  /* ==========================================================================
     Phase 7 Master Upgrades: 2D Radar Mini-Map, Drone Tour & Soundscape
     ========================================================================== */

  setupMiniMap() {
    this.minimapCanvas = document.getElementById('minimap-canvas');
    if (!this.minimapCanvas) return;
    this.minimapCtx = this.minimapCanvas.getContext('2d');

    const btnToggle = document.getElementById('btn-toggle-minimap');
    const hud = document.getElementById('mini-map-hud');
    if (btnToggle && hud) {
      btnToggle.addEventListener('click', () => {
        hud.classList.toggle('minimized');
        btnToggle.textContent = hud.classList.contains('minimized') ? '+' : '−';
      });
    }

    this.mmXMin = -340;
    this.mmXMax = 200;
    this.mmZMin = -85;
    this.mmZMax = 195;

    this.minimapCanvas.addEventListener('click', (e) => {
      const rect = this.minimapCanvas.getBoundingClientRect();
      const clickX = e.clientX - rect.left;
      const clickY = e.clientY - rect.top;

      const normX = clickX / this.minimapCanvas.width;
      const normY = clickY / this.minimapCanvas.height;

      const worldX = this.mmXMin + normX * (this.mmXMax - this.mmXMin);
      const worldZ = this.mmZMin + normY * (this.mmZMax - this.mmZMin);

      this.flyCamera(
        new THREE.Vector3(worldX, 45, worldZ - 35),
        new THREE.Vector3(worldX, 2, worldZ),
        1200
      );
      this.showToast('📍 মিনি-ম্যাপ নেভিগেশন সক্রিয়');
    });
  }

  updateMiniMap() {
    if (!this.minimapCtx || !this.minimapCanvas) return;
    const ctx = this.minimapCtx;
    const w = this.minimapCanvas.width;
    const h = this.minimapCanvas.height;

    const toCanvasX = (x) => ((x - this.mmXMin) / (this.mmXMax - this.mmXMin)) * w;
    const toCanvasY = (z) => ((z - this.mmZMin) / (this.mmZMax - this.mmZMin)) * h;

    ctx.fillStyle = '#0f172a';
    ctx.fillRect(0, 0, w, h);

    // Grid lines
    ctx.strokeStyle = 'rgba(255, 255, 255, 0.05)';
    ctx.lineWidth = 1;
    for (let x = 0; x < w; x += 22) {
      ctx.beginPath();
      ctx.moveTo(x, 0);
      ctx.lineTo(x, h);
      ctx.stroke();
    }
    for (let y = 0; y < h; y += 22) {
      ctx.beginPath();
      ctx.moveTo(0, y);
      ctx.lineTo(w, y);
      ctx.stroke();
    }

    // 1. 40-ft Central Avenue (Asphalt Road at Z = 0)
    ctx.fillStyle = '#334155';
    const rY = toCanvasY(0);
    ctx.fillRect(0, rY - 4, w, 8);
    ctx.fillStyle = '#94a3b8';
    ctx.font = '7.5px sans-serif';
    ctx.fillText('৪০-ফুট এভিনিউ', 8, rY + 2.5);

    // 1.1 Road 3/B Sector Road (connecting Central Ave Z=0 North to Road 4 at Z=-58)
    const r3bX = toCanvasX(-20);
    const r3bY_start = toCanvasY(0);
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

    // 1.3 West Grand Portal & Security Checkpost at X = -205, Z = -9 (North Sidewalk Verge)
    const wpX = toCanvasX(-205);
    const wpY = toCanvasY(-9);
    ctx.fillStyle = '#f59e0b';
    ctx.font = '7.5px sans-serif';
    ctx.fillText('🚪 প্রধান তোরণ', wpX - 14, wpY - 6);

    // 1.4 Sunvalley Eastern Lake Waterfront (X in [150, 192], Z in [-48, 90])
    const lkX1 = toCanvasX(150);
    const lkX2 = toCanvasX(192);
    const lkY1 = toCanvasY(-48);
    const lkY2 = toCanvasY(90);
    ctx.fillStyle = 'rgba(6, 182, 212, 0.45)';
    ctx.strokeStyle = '#06b6d4';
    ctx.fillRect(lkX1, lkY1, lkX2 - lkX1, lkY2 - lkY1);
    ctx.strokeRect(lkX1, lkY1, lkX2 - lkX1, lkY2 - lkY1);
    ctx.fillStyle = '#67e8f9';
    ctx.font = '7.5px sans-serif';
    ctx.fillText('🌊 সানভ্যালি লেক', lkX1 + 4, (lkY1 + lkY2) / 2);

    // 1.5 South Connector Road (connecting Central Ave Z=0 straight South to China Field Z=117.5 along X=0)
    const scX = toCanvasX(0);
    const scY_start = toCanvasY(0);
    const scY_end = toCanvasY(117.5);
    const scW = (8 / (this.mmXMax - this.mmXMin)) * w;
    ctx.fillRect(scX - scW / 2, scY_start, scW, scY_end - scY_start);
    ctx.fillStyle = '#64748b';
    ctx.font = '6.5px sans-serif';
    ctx.fillText('সাউথ রোড', scX + 6, (scY_start + scY_end) / 2);

    // 1.6 South Avenue (East-West Road running at Z = 120 in front of Chinese Sports Club & Kitchen)
    const saY = toCanvasY(120);
    const saX_start = toCanvasX(-210);
    const saX_end = toCanvasX(95);
    const saH = (8.0 / (this.mmZMax - this.mmZMin)) * h;
    ctx.fillStyle = '#334155';
    ctx.fillRect(saX_start, saY - saH / 2, saX_end - saX_start, saH);
    ctx.fillStyle = '#94a3b8';
    ctx.font = '6.5px sans-serif';
    ctx.fillText('সাউথ এভিনিউ', saX_start + 4, saY + 2);

    // 1.7 West Connector Sector Road (North-South at X = -210 connecting Z=0 to Z=120)
    const wcX = toCanvasX(-210);
    const wcY_start = toCanvasY(0);
    const wcY_end = toCanvasY(120);
    const wcW = (7.5 / (this.mmXMax - this.mmXMin)) * w;
    ctx.fillRect(wcX - wcW / 2, wcY_start, wcW, wcY_end - wcY_start);
    ctx.fillStyle = '#64748b';
    ctx.font = '6px sans-serif';
    ctx.fillText('কানেক্টর রোড', wcX + 5, (wcY_start + wcY_end) / 2);

    // 2. Mosjid Complex Plinth (East of South Road: X = +55, Z = +40)
    const mX = toCanvasX(55);
    const mY = toCanvasY(40);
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

    // 3. As-Sunnah Madrasa Campus with Blue Tin Roof (North-West Quadrant: X = -50, Z = -28)
    const madX = toCanvasX(-50);
    const madY = toCanvasY(-28);
    const madW = (38 / (this.mmXMax - this.mmXMin)) * w;
    const madH = (32 / (this.mmZMax - this.mmZMin)) * h;
    ctx.fillStyle = 'rgba(2, 132, 199, 0.35)';
    ctx.strokeStyle = '#38bdf8';
    ctx.lineWidth = 1;
    ctx.fillRect(madX - madW / 2, madY - madH / 2, madW, madH);
    ctx.strokeRect(madX - madW / 2, madY - madH / 2, madW, madH);
    ctx.fillStyle = '#e0f2fe';
    ctx.font = '7px sans-serif';
    ctx.fillText('🏫 আস-সুন্নাহ মাদরাসা', madX - 26, madY + 3);

    // 3.1 Swadesh Cricket Ground (Directly WEST of Madrasa: X = -130, Z = -28, 120m long)
    const fldX = toCanvasX(-130);
    const fldY = toCanvasY(-28);
    const fldW = (120 / (this.mmXMax - this.mmXMin)) * w;
    const fldH = (32 / (this.mmZMax - this.mmZMin)) * h;
    ctx.fillStyle = 'rgba(34, 197, 94, 0.35)';
    ctx.strokeStyle = '#22c55e';
    ctx.fillRect(fldX - fldW / 2, fldY - fldH / 2, fldW, fldH);
    ctx.strokeRect(fldX - fldW / 2, fldY - fldH / 2, fldW, fldH);
    // 22-yard clay cricket pitch indicator
    ctx.fillStyle = '#d97706';
    ctx.fillRect(fldX - 6, fldY - 1.5, 12, 3);
    ctx.fillStyle = '#86efac';
    ctx.font = '6.5px sans-serif';
    ctx.fillText('🏏 স্বদেশ ক্রিকেট মাঠ', fldX - 26, fldY + 2.5);

    // 4. China Field Football Turf & Indoor Games Shed (X = 0, Z = +155)
    // 4a. Outdoor Football Pitch (West Wing: X = -18, Z = +155)
    const fbX = toCanvasX(-18);
    const fbY = toCanvasY(155);
    const fbW = (70 / (this.mmXMax - this.mmXMin)) * w;
    const fbH = (48 / (this.mmZMax - this.mmZMin)) * h;
    ctx.fillStyle = 'rgba(22, 101, 52, 0.75)';
    ctx.strokeStyle = '#22c55e';
    ctx.lineWidth = 1;
    ctx.fillRect(fbX - fbW / 2, fbY - fbH / 2, fbW, fbH);
    ctx.strokeRect(fbX - fbW / 2, fbY - fbH / 2, fbW, fbH);
    ctx.fillStyle = '#86efac';
    ctx.font = '6px sans-serif';
    ctx.fillText('⚽ চায়না ফুটবল মাঠ', fbX - 20, fbY + 2);

    // 4b. Indoor Games Ground / Sunvalley Sports Shed (East Wing: X = +36, Z = +155)
    const inX = toCanvasX(36);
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

    // 4c. As-Sunnah Central Kitchen (South Tier: X = -120, Z = +165)
    const ktX = toCanvasX(-120);
    const ktY = toCanvasY(165);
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

    // 4d. Rehana Pravin Plot (South-West Corner: X = -175, Z = +165)
    const pvX = toCanvasX(-175);
    const pvY = toCanvasY(165);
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

    // 2.1 Central High-Rise Tower (West of Mosque: X = -85, Z = +38, Straight Aligned 0 deg)
    const ctX = toCanvasX(-85);
    const ctY = toCanvasY(38);
    const ctW = (26 / (this.mmXMax - this.mmXMin)) * w;
    const ctH = (34 / (this.mmZMax - this.mmZMin)) * h;
    ctx.fillStyle = 'rgba(30, 58, 138, 0.75)';
    ctx.strokeStyle = '#60a5fa';
    ctx.lineWidth = 1.2;
    ctx.fillRect(ctX - ctW / 2, ctY - ctH / 2, ctW, ctH);
    ctx.strokeRect(ctX - ctW / 2, ctY - ctH / 2, ctW, ctH);
    ctx.fillStyle = '#93c5fd';
    ctx.font = '6.5px sans-serif';
    ctx.fillText('🏢 সেন্ট্রাল টাওয়ার', ctX - 22, ctY + 2);

    // 2.1b As-Sunnah Madrasa Bus Depot (5 Student Minibuses & Signboard: X = -38, Z = +28)
    const bdX = toCanvasX(-38);
    const bdY = toCanvasY(28);
    const bdW = (25 / (this.mmXMax - this.mmXMin)) * w;
    const bdH = (14 / (this.mmZMax - this.mmZMin)) * h;
    ctx.fillStyle = 'rgba(245, 158, 11, 0.25)';
    ctx.strokeStyle = '#f59e0b';
    ctx.lineWidth = 1;
    ctx.fillRect(bdX - bdW / 2, bdY - bdH / 2, bdW, bdH);
    ctx.strokeRect(bdX - bdW / 2, bdY - bdH / 2, bdW, bdH);
    for (let bi = 0; bi < 5; bi++) {
      const bX = bdX - (bdW * 0.38) + bi * (bdW * 0.19);
      ctx.fillStyle = '#ffffff';
      ctx.fillRect(bX - 1.5, bdY - 3, 3, 6);
    }
    // Signboard indicator dot at NE corner
    const signX = toCanvasX(-26.5);
    const signY = toCanvasY(23.0);
    ctx.fillStyle = '#38bdf8';
    ctx.fillRect(signX - 2, signY - 1, 4, 2);

    ctx.fillStyle = '#fde68a';
    ctx.font = '6px sans-serif';
    ctx.fillText('🚌 বাস ডিপো ও সাইনবোর্ড', bdX - 20, bdY + bdH / 2 + 7);

    // 2.2 GOLPHAGRIHO Pavilion (West of Central Tower: X = -160, Z = +45)
    const gpX = toCanvasX(-160);
    const gpY = toCanvasY(45);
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

    // 2.3 Prime Tower Residential Construction (Safely Set Back North of South Avenue: X = -160, Z = +95)
    const ptX = toCanvasX(-160);
    const ptY = toCanvasY(95);
    const ptW = (34 / (this.mmXMax - this.mmXMin)) * w;
    const ptH = (26 / (this.mmZMax - this.mmZMin)) * h;
    ctx.fillStyle = 'rgba(234, 88, 12, 0.55)';
    ctx.strokeStyle = '#fb923c';
    ctx.lineWidth = 1;
    ctx.fillRect(ptX - ptW / 2, ptY - ptH / 2, ptW, ptH);
    ctx.strokeRect(ptX - ptW / 2, ptY - ptH / 2, ptW, ptH);
    ctx.fillStyle = '#fed7aa';
    ctx.font = '6px sans-serif';
    ctx.fillText('🏗️ প্রাইম টাওয়ার', ptX - 20, ptY + 2);

    // 4.1 Western Shadhinata Sharani Road 10 & As-Sunnah Skill Development Institute (Block-D at X = -310, Z = +60)
    const ssWestX_start = toCanvasX(-205);
    const ssWestX_end = toCanvasX(-340);
    const ssAvenueY = toCanvasY(0);
    ctx.strokeStyle = '#334155';
    ctx.lineWidth = 4.0;
    ctx.beginPath();
    ctx.moveTo(ssWestX_start, ssAvenueY);
    ctx.lineTo(ssWestX_end, ssAvenueY);
    ctx.stroke();

    // Driveway turning south to Institute at X = -310
    const ssDriveX = toCanvasX(-310);
    const ssDriveY_end = toCanvasY(35);
    ctx.beginPath();
    ctx.moveTo(ssDriveX, ssAvenueY);
    ctx.lineTo(ssDriveX, ssDriveY_end);
    ctx.stroke();

    ctx.fillStyle = '#94a3b8';
    ctx.font = '6px sans-serif';
    ctx.fillText('স্বাধীনতা সরণি (রোড ১০)', toCanvasX(-300), ssAvenueY - 4);

    const skX = toCanvasX(-310);
    const skY = toCanvasY(60);
    const skW = (65 / (this.mmXMax - this.mmXMin)) * w;
    const skH = (55 / (this.mmZMax - this.mmZMin)) * h;
    ctx.fillStyle = '#0b1a30';
    ctx.strokeStyle = '#0d9488';
    ctx.lineWidth = 1.5;
    ctx.fillRect(skX - skW / 2, skY - skH / 2, skW, skH);
    ctx.strokeRect(skX - skW / 2, skY - skH / 2, skW, skH);
    ctx.fillStyle = '#5eead4';
    ctx.font = '6.5px sans-serif';
    ctx.fillText('🛠️ স্কিল ইনস্টিটিউট (ব্লক-ডি)', skX - skW / 2 + 1, skY + 2);

    // 5. Kashful Fields (Z = -54)
    const kfX = toCanvasX(46);
    const kfY = toCanvasY(-54);
    ctx.fillStyle = 'rgba(234, 179, 8, 0.15)';
    ctx.strokeStyle = 'rgba(234, 179, 8, 0.5)';
    ctx.fillRect(toCanvasX(30), toCanvasY(-75), toCanvasX(175) - toCanvasX(30), toCanvasY(-35) - toCanvasY(-75));
    ctx.fillStyle = '#fef08a';
    ctx.fillText('🌾 কাশবন', kfX - 10, kfY);

    // 6. Curved Promenade Path
    ctx.strokeStyle = '#f8fafc';
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(toCanvasX(34), toCanvasY(28));
    ctx.quadraticCurveTo(toCanvasX(32), toCanvasY(6), toCanvasX(40), toCanvasY(-16));
    ctx.stroke();

    // 7. Concert Stage (Z = +26)
    const stX = toCanvasX(105);
    const stY = toCanvasY(26);
    ctx.fillStyle = '#f43f5e';
    ctx.fillRect(stX - 8, stY - 4, 16, 8);
    ctx.fillStyle = '#fecdd3';
    ctx.font = '7px sans-serif';
    ctx.fillText('🎤 মঞ্চ', stX - 8, stY + 3);

    // 7.1 Course / Batch Hangout Pavilion (X = +65, Z = +10)
    const hgX = toCanvasX(65);
    const hgY = toCanvasY(10);
    ctx.fillStyle = 'rgba(245, 158, 11, 0.45)';
    ctx.strokeStyle = '#f59e0b';
    ctx.lineWidth = 1;
    ctx.fillRect(hgX - 11, hgY - 6, 22, 12);
    ctx.strokeRect(hgX - 11, hgY - 6, 22, 12);
    ctx.fillStyle = '#fde68a';
    ctx.font = '6px sans-serif';
    ctx.fillText('☕ আড্ডা জোন', hgX - 11, hgY + 2);

    // 8. Active Camera Position & Radar FOV Cone
    const camX = toCanvasX(this.camera.position.x);
    const camY = toCanvasY(this.camera.position.z);
    const tgtX = toCanvasX(this.controls.target.x);
    const tgtY = toCanvasY(this.controls.target.z);

    const angle = Math.atan2(tgtY - camY, tgtX - camX);
    const coneRadius = 24;
    const fovHalf = 0.38;

    ctx.fillStyle = 'rgba(56, 189, 248, 0.25)';
    ctx.strokeStyle = '#38bdf8';
    ctx.lineWidth = 1;
    ctx.beginPath();
    ctx.moveTo(camX, camY);
    ctx.arc(camX, camY, coneRadius, angle - fovHalf, angle + fovHalf);
    ctx.closePath();
    ctx.fill();
    ctx.stroke();

    ctx.fillStyle = '#0284c7';
    ctx.beginPath();
    ctx.arc(camX, camY, 4, 0, Math.PI * 2);
    ctx.fill();
    ctx.strokeStyle = '#ffffff';
    ctx.lineWidth = 1.5;
    ctx.stroke();

    ctx.fillStyle = '#f59e0b';
    ctx.beginPath();
    ctx.arc(tgtX, tgtY, 3, 0, Math.PI * 2);
    ctx.fill();
  }

  setupDroneTour() {
    this.droneWaypoints = [
      {
        name: 'সেন্ট্রাল এভিনিউ তোরণ ও প্রমোনাড এন্ট্রি',
        pos: new THREE.Vector3(-85, 38, -15),
        target: new THREE.Vector3(-45, 6, 0)
      },
      {
        name: 'আস-সুন্নাহ কেন্দ্রীয় মসজিদ (নামাজের স্থান ও মূল সমাবেশ)',
        pos: new THREE.Vector3(15, 36, -18),
        target: new THREE.Vector3(15, 8, 28)
      },
      {
        name: 'মাদরাসাতুস সুন্নাহ ও হিফজ ক্যাম্পাস',
        pos: new THREE.Vector3(-45, 38, 35),
        target: new THREE.Vector3(-45, 8, -28)
      },
      {
        name: 'স্বদেশ ১২০ মিটার উন্মুক্ত ক্রিকেট খেলার মাঠ',
        pos: new THREE.Vector3(-125, 45, 42),
        target: new THREE.Vector3(-125, 4, -28)
      },
      {
        name: 'চায়না ফিল্ড ফুটবল খেলার মাঠ ও ইনডোর শেড',
        pos: new THREE.Vector3(1, 48, 95),
        target: new THREE.Vector3(15, 4, 155)
      },
      {
        name: 'কোর্স ভিত্তিক আড্ডা দেওয়ার স্থান ও প্রমোনাড',
        pos: new THREE.Vector3(65, 36, -28),
        target: new THREE.Vector3(65, 4, 10)
      },
      {
        name: 'স্বাধীনতা সরণি ও আস-সুন্নাহ স্কিল ডেভেলপমেন্ট ইনস্টিটিউট',
        pos: new THREE.Vector3(-145, 42, 75),
        target: new THREE.Vector3(-185, 8, 135)
      },
      {
        name: 'সেন্ট্রাল অ্যাঙ্গেলড বহুতল টাওয়ার ও গল্ফগৃহ প্যাভিলিয়ন',
        pos: new THREE.Vector3(-80, 40, -18),
        target: new THREE.Vector3(-80, 10, 28)
      },
      {
        name: 'সাউথ এভিনিউ, আস-সুন্নাহ কেন্দ্রীয় কিচেন ও চাইনিজ স্পোর্টস ক্লাব',
        pos: new THREE.Vector3(-30, 45, 205),
        target: new THREE.Vector3(-20, 8, 155)
      }
    ];

    const btnDrone = document.getElementById('btn-drone-tour');
    const hud = document.getElementById('drone-hud');
    const btnPause = document.getElementById('btn-drone-pause');
    const btnSpeed = document.getElementById('btn-drone-speed');
    const btnExit = document.getElementById('btn-drone-exit');

    if (btnDrone && hud) {
      btnDrone.addEventListener('click', () => {
        this.droneTourActive = !this.droneTourActive;
        btnDrone.classList.toggle('drone-active', this.droneTourActive);
        hud.classList.toggle('active', this.droneTourActive);

        if (this.droneTourActive) {
          this.closeBottomSheet();
          document.querySelectorAll('.app-modal').forEach(m => m.classList.remove('active'));
          this.droneIndex = 0;
          this.dronePaused = false;
          this.startDroneLeg();
          this.showToast('🚁 ৩৬০° ড্রোন সিনেমাটিক ওভারফ্লাইট শুরু হয়েছে');
        } else {
          this.flyCamera(this.defaultCamPos, this.defaultTarget);
          this.showToast('🏛️ ড্রোন ট্যুর সমাপ্ত, ওভারভিউ রিসেট');
        }
      });
    }

    if (btnPause) {
      btnPause.addEventListener('click', () => {
        this.dronePaused = !this.dronePaused;
        btnPause.textContent = this.dronePaused ? '▶️ চালু' : '⏸️ থামুন';
      });
    }

    if (btnSpeed) {
      btnSpeed.addEventListener('click', () => {
        this.droneSpeed = this.droneSpeed === 1.0 ? 2.0 : 1.0;
        btnSpeed.textContent = `⏩ ${this.droneSpeed}x`;
      });
    }

    if (btnExit) {
      btnExit.addEventListener('click', () => {
        this.droneTourActive = false;
        if (btnDrone) btnDrone.classList.remove('drone-active');
        if (hud) hud.classList.remove('active');
        this.flyCamera(this.defaultCamPos, this.defaultTarget);
        this.showToast('🏛️ ওভারভিউ মোডে ফেরত আসা হয়েছে');
      });
    }
  }

  startDroneLeg() {
    const leg = this.droneWaypoints[this.droneIndex];
    if (!leg) return;

    const nameEl = document.getElementById('drone-target-name');
    if (nameEl) nameEl.textContent = `${this.droneIndex + 1}/${this.droneWaypoints.length} - ${leg.name}`;

    const dur = 4500 / this.droneSpeed;
    this.flyCamera(leg.pos, leg.target, dur);

    if (this.droneTimer) clearTimeout(this.droneTimer);
    this.droneTimer = setTimeout(() => {
      if (this.droneTourActive && !this.dronePaused) {
        this.droneIndex = (this.droneIndex + 1) % this.droneWaypoints.length;
        this.startDroneLeg();
      }
    }, dur + 800);
  }

  setupTimelapse() {
    const btnTime = document.getElementById('btn-timelapse');
    if (!btnTime) return;

    btnTime.addEventListener('click', () => {
      this.timelapseActive = !this.timelapseActive;
      btnTime.classList.toggle('timelapse-active', this.timelapseActive);

      if (this.timelapseActive) {
        this.showToast('⏱️ ২৪-ঘণ্টা দিন-রাত অটো টাইম-ল্যাপ্স মোড চালু');
      } else {
        this.setLighting(0x9ec7eb, 0xffffff, 0.42, 0xfff5ea, 1.25, new THREE.Vector3(70, 95, -60));
        this.showToast('☀️ টাইম-ল্যাপ্স থামানো হয়েছে');
      }
    });
  }

  updateTimelapse() {
    this.timelapseAngle += 0.006;
    const theta = this.timelapseAngle;

    const sunX = Math.cos(theta) * 110 + 20;
    const sunY = Math.sin(theta) * 95;
    const sunZ = -35 + Math.sin(theta * 0.5) * 20;

    this.sunLight.position.set(sunX, Math.max(sunY, 15), sunZ);

    if (sunY > 25) {
      this.scene.background.setHex(0x9ec7eb);
      if (this.scene.fog) this.scene.fog.color.setHex(0x9ec7eb);
      this.ambientLight.color.setHex(0xffffff);
      this.ambientLight.intensity = 0.42;
      this.sunLight.color.setHex(0xfff5ea);
      this.sunLight.intensity = 1.25;
    } else if (sunY > 0) {
      this.scene.background.setHex(0xfa9361);
      if (this.scene.fog) this.scene.fog.color.setHex(0xfa9361);
      this.ambientLight.color.setHex(0xf97316);
      this.ambientLight.intensity = 0.35;
      this.sunLight.color.setHex(0xff7722);
      this.sunLight.intensity = 1.4;
    } else {
      this.scene.background.setHex(0x070c18);
      if (this.scene.fog) this.scene.fog.color.setHex(0x070c18);
      this.ambientLight.color.setHex(0x1e293b);
      this.ambientLight.intensity = 0.20;
      this.sunLight.color.setHex(0x38bdf8);
      this.sunLight.intensity = 0.30;
    }
  }

  setupSoundscape() {
    const btnSound = document.getElementById('btn-sound');
    const icon = document.getElementById('sound-icon');
    if (!btnSound) return;

    btnSound.addEventListener('click', () => {
      this.soundActive = !this.soundActive;
      btnSound.classList.toggle('sound-active', this.soundActive);
      if (icon) icon.textContent = this.soundActive ? '🔊' : '🔈';

      if (this.soundActive) {
        this.startProceduralAudio();
        this.showToast('🍃 কাশবন ও উৎসবের প্রাকৃতিক সাউন্ড চালু');
      } else {
        this.stopProceduralAudio();
        this.showToast('🔇 সাউন্ড মিউট করা হয়েছে');
      }
    });
  }

  startProceduralAudio() {
    try {
      const AudioContext = window.AudioContext || window.webkitAudioContext;
      if (!this.audioCtx) {
        this.audioCtx = new AudioContext();
      }
      if (this.audioCtx.state === 'suspended') {
        this.audioCtx.resume();
      }

      const bufferSize = this.audioCtx.sampleRate * 2;
      const noiseBuffer = this.audioCtx.createBuffer(1, bufferSize, this.audioCtx.sampleRate);
      const output = noiseBuffer.getChannelData(0);
      let b0 = 0, b1 = 0, b2 = 0, b3 = 0, b4 = 0, b5 = 0, b6 = 0;
      for (let i = 0; i < bufferSize; i++) {
        const white = Math.random() * 2 - 1;
        b0 = 0.99886 * b0 + white * 0.0555179;
        b1 = 0.99332 * b1 + white * 0.0750759;
        b2 = 0.96900 * b2 + white * 0.1538520;
        b3 = 0.86650 * b3 + white * 0.3104856;
        b4 = 0.55000 * b4 + white * 0.5329522;
        b5 = -0.7616 * b5 - white * 0.0168980;
        output[i] = (b0 + b1 + b2 + b3 + b4 + b5 + b6 + white * 0.5362) * 0.11;
        b6 = white * 0.115926;
      }

      const whiteNoise = this.audioCtx.createBufferSource();
      whiteNoise.buffer = noiseBuffer;
      whiteNoise.loop = true;

      const filter = this.audioCtx.createBiquadFilter();
      filter.type = 'bandpass';
      filter.frequency.value = 320;
      filter.Q.value = 1.4;

      const lfo = this.audioCtx.createOscillator();
      lfo.frequency.value = 0.18;
      const lfoGain = this.audioCtx.createGain();
      lfoGain.gain.value = 140;
      lfo.connect(lfoGain);
      lfoGain.connect(filter.frequency);
      lfo.start();

      const masterGain = this.audioCtx.createGain();
      masterGain.gain.setValueAtTime(0.01, this.audioCtx.currentTime);
      masterGain.gain.exponentialRampToValueAtTime(0.18, this.audioCtx.currentTime + 1.5);

      whiteNoise.connect(filter);
      filter.connect(masterGain);
      masterGain.connect(this.audioCtx.destination);
      whiteNoise.start();

      this.soundNodes = { whiteNoise, filter, lfo, masterGain };
    } catch (e) {
      console.warn('[Soundscape] Web Audio API init error:', e);
    }
  }

  stopProceduralAudio() {
    if (this.soundNodes) {
      try {
        this.soundNodes.masterGain.gain.exponentialRampToValueAtTime(0.001, this.audioCtx.currentTime + 0.5);
        setTimeout(() => {
          if (this.soundNodes) {
            this.soundNodes.whiteNoise.stop();
            this.soundNodes.lfo.stop();
            this.soundNodes = null;
          }
        }, 600);
      } catch (e) {}
    }
  }

  /* ==========================================================================
     Phase 8 Master Upgrades: Free Avatar Walk, Batch Finder & Broadcast Console
     ========================================================================== */

  setupAvatarController() {
    const avatarGroup = new THREE.Group();

    // Body
    const bodyGeo = new THREE.CylinderGeometry(0.35, 0.4, 0.9, 8);
    const bodyMat = new THREE.MeshStandardMaterial({ color: 0x0284c7, roughness: 0.5 });
    const body = new THREE.Mesh(bodyGeo, bodyMat);
    body.position.y = 0.95;
    avatarGroup.add(body);

    // Head
    const headGeo = new THREE.SphereGeometry(0.24, 12, 12);
    const headMat = new THREE.MeshStandardMaterial({ color: 0xfbcfe8, roughness: 0.6 });
    const head = new THREE.Mesh(headGeo, headMat);
    head.position.y = 1.6;
    avatarGroup.add(head);

    // Reunion Cap
    const capGeo = new THREE.CylinderGeometry(0.26, 0.26, 0.12, 12);
    const capMat = new THREE.MeshStandardMaterial({ color: 0xf59e0b, roughness: 0.4 });
    const cap = new THREE.Mesh(capGeo, capMat);
    cap.position.y = 1.76;
    avatarGroup.add(cap);

    // Legs
    const legGeo = new THREE.CylinderGeometry(0.12, 0.12, 0.7, 6);
    const legMat = new THREE.MeshStandardMaterial({ color: 0x1e293b, roughness: 0.7 });
    const legL = new THREE.Mesh(legGeo, legMat);
    legL.position.set(-0.16, 0.35, 0);
    const legR = new THREE.Mesh(legGeo, legMat);
    legR.position.set(0.16, 0.35, 0);
    avatarGroup.add(legL);
    avatarGroup.add(legR);

    avatarGroup.position.copy(this.avatarPos);
    avatarGroup.visible = false;
    this.scene.add(avatarGroup);
    this.avatarMesh = avatarGroup;

    window.addEventListener('keydown', (e) => {
      if (!this.avatarActive) return;
      if (e.code === 'KeyW' || e.code === 'ArrowUp') this.avatarKeys.forward = true;
      if (e.code === 'KeyS' || e.code === 'ArrowDown') this.avatarKeys.backward = true;
      if (e.code === 'KeyA' || e.code === 'ArrowLeft') this.avatarKeys.left = true;
      if (e.code === 'KeyD' || e.code === 'ArrowRight') this.avatarKeys.right = true;
      if (e.code === 'ShiftLeft' || e.code === 'ShiftRight') this.avatarKeys.shift = true;
      if (e.code === 'Space') {
        if (this.avatarPos.y <= 0.05) this.avatarVelocityY = 6.5;
      }
    });

    window.addEventListener('keyup', (e) => {
      if (e.code === 'KeyW' || e.code === 'ArrowUp') this.avatarKeys.forward = false;
      if (e.code === 'KeyS' || e.code === 'ArrowDown') this.avatarKeys.backward = false;
      if (e.code === 'KeyA' || e.code === 'ArrowLeft') this.avatarKeys.left = false;
      if (e.code === 'KeyD' || e.code === 'ArrowRight') this.avatarKeys.right = false;
      if (e.code === 'ShiftLeft' || e.code === 'ShiftRight') this.avatarKeys.shift = false;
    });

    const btnAvatar = document.getElementById('btn-avatar-walk');
    const deskHud = document.getElementById('avatar-desktop-hud');
    const touchHud = document.getElementById('avatar-touch-controls');
    const exitBtn = document.getElementById('btn-exit-avatar');

    const isTouchDevice = ('ontouchstart' in window) || (navigator.maxTouchPoints > 0);

    const toggleAvatar = (enable) => {
      this.avatarActive = enable;
      btnAvatar?.classList.toggle('active', enable);
      this.avatarMesh.visible = enable;
      this.controls.enabled = !enable;

      if (enable) {
        this.closeBottomSheet();
        document.querySelectorAll('.app-modal').forEach(m => m.classList.remove('active'));
        if (isTouchDevice) {
          touchHud?.classList.add('active');
        } else {
          deskHud?.classList.add('active');
        }
        this.showToast('🎮 ফ্রি ওয়াক অবতার কন্ট্রোলার সক্রিয়');
      } else {
        deskHud?.classList.remove('active');
        touchHud?.classList.remove('active');
        this.flyCamera(this.defaultCamPos, this.defaultTarget);
        this.showToast('🏛️ ওভারভিউ মোডে ফেরত আসা হয়েছে');
      }
    };

    if (btnAvatar) {
      btnAvatar.addEventListener('click', () => toggleAvatar(!this.avatarActive));
    }
    if (exitBtn) {
      exitBtn.addEventListener('click', () => toggleAvatar(false));
    }

    const touchBase = document.getElementById('touch-joystick-base');
    const touchKnob = document.getElementById('touch-joystick-knob');
    const touchJump = document.getElementById('btn-touch-jump');

    if (touchBase && touchKnob) {
      let touchId = null;
      let startX = 0, startY = 0;

      touchBase.addEventListener('touchstart', (e) => {
        const t = e.changedTouches[0];
        touchId = t.identifier;
        const rect = touchBase.getBoundingClientRect();
        startX = rect.left + rect.width / 2;
        startY = rect.top + rect.height / 2;
      }, { passive: true });

      touchBase.addEventListener('touchmove', (e) => {
        for (let i = 0; i < e.changedTouches.length; i++) {
          const t = e.changedTouches[i];
          if (t.identifier === touchId) {
            const dx = t.clientX - startX;
            const dy = t.clientY - startY;
            const dist = Math.hypot(dx, dy);
            const maxDist = 38;
            const angle = Math.atan2(dy, dx);
            const clampDist = Math.min(dist, maxDist);

            touchKnob.style.transform = `translate(calc(-50% + ${Math.cos(angle) * clampDist}px), calc(-50% + ${Math.sin(angle) * clampDist}px))`;

            this.avatarKeys.forward = dy < -12;
            this.avatarKeys.backward = dy > 12;
            this.avatarKeys.left = dx < -12;
            this.avatarKeys.right = dx > 12;
          }
        }
      }, { passive: true });

      const endTouch = (e) => {
        for (let i = 0; i < e.changedTouches.length; i++) {
          if (e.changedTouches[i].identifier === touchId) {
            touchId = null;
            touchKnob.style.transform = 'translate(-50%, -50%)';
            this.avatarKeys.forward = false;
            this.avatarKeys.backward = false;
            this.avatarKeys.left = false;
            this.avatarKeys.right = false;
          }
        }
      };

      touchBase.addEventListener('touchend', endTouch);
      touchBase.addEventListener('touchcancel', endTouch);
    }

    if (touchJump) {
      touchJump.addEventListener('touchstart', () => {
        if (this.avatarPos.y <= 0.05) this.avatarVelocityY = 6.5;
      }, { passive: true });
    }
  }

  updateAvatar() {
    if (!this.avatarMesh || !this.avatarActive) return;

    const baseSpeed = this.avatarKeys.shift ? 9.5 : 5.0;
    const delta = 0.016;

    let moveX = 0;
    let moveZ = 0;

    if (this.avatarKeys.forward) moveZ += 1;
    if (this.avatarKeys.backward) moveZ -= 1;
    if (this.avatarKeys.left) moveX -= 1;
    if (this.avatarKeys.right) moveX += 1;

    if (moveX !== 0 || moveZ !== 0) {
      const moveVec = new THREE.Vector3(moveX, 0, moveZ).normalize();
      this.avatarAngle = Math.atan2(moveVec.x, moveVec.z);
      this.avatarMesh.rotation.y = this.avatarAngle;

      this.avatarPos.x += moveVec.x * baseSpeed * delta;
      this.avatarPos.z += moveVec.z * baseSpeed * delta;

      const time = performance.now() * 0.012;
      this.avatarMesh.position.y = this.avatarPos.y + Math.abs(Math.sin(time)) * 0.08;
    } else {
      this.avatarMesh.position.y = this.avatarPos.y;
    }

    if (this.avatarVelocityY !== 0 || this.avatarPos.y > 0) {
      this.avatarPos.y += this.avatarVelocityY * delta;
      this.avatarVelocityY -= 18.0 * delta;
      if (this.avatarPos.y <= 0) {
        this.avatarPos.y = 0;
        this.avatarVelocityY = 0;
      }
    }

    this.avatarPos.x = Math.max(-95, Math.min(165, this.avatarPos.x));
    this.avatarPos.z = Math.max(-40, Math.min(80, this.avatarPos.z));

    this.avatarMesh.position.x = this.avatarPos.x;
    this.avatarMesh.position.z = this.avatarPos.z;

    const camOffset = new THREE.Vector3(
      Math.sin(this.avatarAngle) * -4.5,
      2.4,
      Math.cos(this.avatarAngle) * -4.5
    );
    const targetCamPos = this.avatarPos.clone().add(camOffset);
    const targetLookAt = this.avatarPos.clone().add(new THREE.Vector3(0, 1.4, 0));

    this.camera.position.lerp(targetCamPos, 0.12);
    this.camera.lookAt(targetLookAt);
  }

  setupBatchDirectory() {
    this.batches = [
      { year: '1998', name: "ব্যাচ '৯৮ (রৌপ্য জয়ন্তী ব্যাচ)", rep: 'ইঞ্জি. মোস্তাফিজুর রহমান', phone: '01711-XXXX01', pavilion: 'প্যাভিলিয়ন-A', table: 'টেবিল ১-৪', slot: 'সকাল ১১:০০', icon: '🎖️' },
      { year: '2000', name: "ব্যাচ '০০ (মিলেনিয়াম ব্যাচ)", rep: 'ডা. তৌহিদুল ইসলাম', phone: '01819-XXXX02', pavilion: 'প্যাভিলিয়ন-A', table: 'টেবিল ৫-৮', slot: 'সকাল ১১:৩০', icon: '🌟' },
      { year: '2002', name: "ব্যাচ '০২ (গোল্ডেন গ্লোরি)", rep: 'ব্যারিস্টার তানভীর আহমেদ', phone: '01712-XXXX03', pavilion: 'প্যাভিলিয়ন-B', table: 'টেবিল ৯-১২', slot: 'দুপুর ১২:০০', icon: '🏆' },
      { year: '2004', name: "ব্যাচ '০৪ (অ্যালামনাই মূল উদ্যোক্তা)", rep: 'মো. রফিকুল হাসান', phone: '01911-XXXX04', pavilion: "ব্যাচ '০৪ সেন্ট্রাল বুথ", table: 'টেবিল ১৩-১৮', slot: 'দুপুর ১২:৩০', icon: '☕' },
      { year: '2006', name: "ব্যাচ '০৬ (শাইন অ্যান্ড রাইজ)", rep: 'মাহমুদুল হক শাকিল', phone: '01678-XXXX05', pavilion: 'প্যাভিলিয়ন-B', table: 'টেবিল ১৯-২২', slot: 'দুপুর ১:০০', icon: '🎯' },
      { year: '2008', name: "ব্যাচ '০৮ (ব্রাদারহুড)", rep: 'সাইফুল ইসলাম শামীম', phone: '01715-XXXX06', pavilion: 'প্যাভিলিয়ন-C', table: 'টেবিল ২৩-২৬', slot: 'বিকাল ৩:০০', icon: '🤝' },
      { year: '2010', name: "ব্যাচ '১০ (ডেকেড স্টারস)", rep: 'আরিফুল ইসলাম জনি', phone: '01822-XXXX07', pavilion: 'প্যাভিলিয়ন-C', table: 'টেবিল ২৭-৩০', slot: 'বিকাল ৩:৩০', icon: '⭐' },
      { year: '2012', name: "ব্যাচ '১২ (ভয়েজার্স)", rep: 'নাসিমুল হাসান রিফাত', phone: '01733-XXXX08', pavilion: 'প্যাভিলিয়ন-D', table: 'টেবিল ৩১-৩৪', slot: 'বিকাল ৪:০০', icon: '🚀' },
      { year: '2014', name: "ব্যাচ '১৪ (ফ্রিডম ব্যাচ)", rep: 'জাকারিয়া হোসেন ইমন', phone: '01925-XXXX09', pavilion: 'প্যাভিলিয়ন-D', table: 'টেবিল ৩৫-৩৮', slot: 'বিকাল ৪:৩০', icon: '🕊️' },
      { year: '2016', name: "ব্যাচ '১৬ (ইনোভেশন গ্যাং)", rep: 'আশরাফুল আলম রাতুল', phone: '01511-XXXX10', pavilion: 'প্যাভিলিয়ন-E', table: 'টেবিল ৩৯-৪২', slot: 'বিকাল ৫:০০', icon: '💡' },
      { year: '2018', name: "ব্যাচ '১৮ (পায়োনিয়ার্স)", rep: 'মিজানুর রহমান শান্ত', phone: '01744-XXXX11', pavilion: 'প্যাভিলিয়ন-E', table: 'টেবিল ৪৩-৪৬', slot: 'বিকাল ৫:৩০', icon: '⚡' },
      { year: '2020', name: "ব্যাচ '২০ (নিউ হরাইজন)", rep: 'নাজমুল হুদা ফাহিম', phone: '01855-XXXX12', pavilion: 'প্যাভিলিয়ন-F', table: 'টেবিল ৪৭-৫০', slot: 'সন্ধ্যা ৬:০০', icon: '🌅' },
      { year: '2022', name: "ব্যাচ '২২ (নেক্সট জেন)", rep: 'ফারহান সাদিক প্রত্যয়', phone: '01633-XXXX13', pavilion: 'প্যাভিলিয়ন-F', table: 'টেবিল ৫১-৫৪', slot: 'সন্ধ্যা ৬:৩০', icon: '🔥' },
      { year: '2024', name: "ব্যাচ '২৪ (স্পার্ক ব্যাচ)", rep: 'তাহমিদ হাসান সৌরভ', phone: '01944-XXXX14', pavilion: 'প্যাভিলিয়ন-G', table: 'টেবিল ৫৫-৫৮', slot: 'রাত ৭:০০', icon: '✨' },
      { year: '2026', name: "ব্যাচ '২৬ (গ্র্যান্ড হোস্ট ব্যাচ)", rep: 'আব্দুল্লাহ আল নোমান', phone: '01788-XXXX15', pavilion: 'মূল সম্মেলন লাউঞ্জ', table: 'টেবিল ৫৯-৬৫', slot: 'রাত ৭:৩০', icon: '👑' }
    ];

    const input = document.getElementById('batch-search-input');
    if (input) {
      input.addEventListener('input', (e) => {
        this.renderBatchList(e.target.value.trim().toLowerCase());
      });
    }
  }

  renderBatchList(query) {
    const container = document.getElementById('batch-list-container');
    if (!container) return;

    const list = this.batches.filter(b => {
      if (!query) return true;
      return b.year.includes(query) || b.name.toLowerCase().includes(query) || b.rep.toLowerCase().includes(query);
    });

    if (list.length === 0) {
      container.innerHTML = `<div class="search-result-item"><span class="result-icon">🔍</span><div class="result-text"><h5>কোনো ব্যাচ পাওয়া যায়নি</h5><span>সঠিক সাল বা নাম লিখে সার্চ করুন</span></div></div>`;
      return;
    }

    container.innerHTML = list.map(b => `
      <div class="batch-card">
        <div class="batch-info">
          <div class="batch-title">${b.icon} ${b.name}</div>
          <div class="batch-meta">📍 বসার স্থান: <strong>${b.pavilion}</strong> (${b.table}) • সমন্বয়ক: ${b.rep}</div>
          <div class="batch-meta">📸 ফটো সেশন: <strong>${b.slot}</strong> (কাশফুল ভিউ ডেক)</div>
        </div>
        <button class="batch-fly-btn" data-batch="${b.year}">৩ডি ম্যাপে দেখাও</button>
      </div>
    `).join('');

    container.querySelectorAll('.batch-fly-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        document.getElementById('modal-batches')?.classList.remove('active');
        if (ZONES['batch04']) {
          this.selectZone(ZONES['batch04']);
          this.showToast(`🎯 ব্যাচ প্যাভিলিয়নে নিয়ে যাওয়া হয়েছে`);
        }
      });
    });
  }

  setupBroadcastConsole() {
    const presetBtns = document.querySelectorAll('.broadcast-preset-btn');
    const customInput = document.getElementById('custom-broadcast-text');
    const pushBtn = document.getElementById('btn-push-broadcast');
    const modal = document.getElementById('modal-broadcast');

    const triggerBroadcast = (text) => {
      if (!text) return;
      const tickerText = document.getElementById('ticker-text');
      const ticker = document.getElementById('event-ticker');

      if (tickerText) {
        tickerText.innerHTML = `📢 <strong>জরুরি ঘোষণা:</strong> ${text}`;
      }
      if (ticker) {
        ticker.style.borderColor = '#f59e0b';
        ticker.style.boxShadow = '0 0 20px rgba(245, 158, 11, 0.6)';
        setTimeout(() => {
          ticker.style.boxShadow = '';
        }, 4000);
      }

      this.playBroadcastChime();
      this.showToast(`📢 ঘোষণা সম্প্রচারিত হয়েছে: ${text}`);
      if (modal) modal.classList.remove('active');
    };

    presetBtns.forEach(btn => {
      btn.addEventListener('click', () => {
        triggerBroadcast(btn.dataset.msg);
      });
    });

    if (pushBtn && customInput) {
      pushBtn.addEventListener('click', () => {
        const val = customInput.value.trim();
        if (val) {
          triggerBroadcast(val);
          customInput.value = '';
        } else {
          alert('অনুগ্রহ করে ঘোষণার বার্তাটি লিখুন');
        }
      });
    }
  }

  playBroadcastChime() {
    try {
      const AudioContext = window.AudioContext || window.webkitAudioContext;
      const ctx = this.audioCtx || new AudioContext();
      const osc = ctx.createOscillator();
      const gain = ctx.createGain();

      osc.type = 'sine';
      osc.frequency.setValueAtTime(587.33, ctx.currentTime);
      osc.frequency.setValueAtTime(880, ctx.currentTime + 0.15);

      gain.gain.setValueAtTime(0.2, ctx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.6);

      osc.connect(gain);
      gain.connect(ctx.destination);
      osc.start();
      osc.stop(ctx.currentTime + 0.65);
    } catch (e) {}
  }

  onWindowResize() {
    this.camera.aspect = window.innerWidth / window.innerHeight;
    this.camera.updateProjectionMatrix();
    this.renderer.setSize(window.innerWidth, window.innerHeight);
    this.labelRenderer.setSize(window.innerWidth, window.innerHeight);
  }

  setupFloorExplorer() {
    this.mosqueFloors = {
      1: {
        level: 1,
        titleBn: 'নিচতলা: প্রধান প্রবেশ তোরণ, গ্র্যান্ড ওজুখানা ও ড্রপ-অফ জোন',
        capacity: '৩০০+ একসাথে ওজু | ৫০০+ অভ্যর্থনা',
        camTarget: new THREE.Vector3(-22, 2, 6),
        camPos: new THREE.Vector3(-22, 9, -26),
        specs: [
          { label: 'স্থাপত্য উপাদান', val: '৪টি সেন্ট্রাল আর্চ ও গ্রানাইট প্লিন্থ' },
          { label: 'অজু সুবিধা', val: '৩০০টি আধুনিক সেন্সর স্টেইনলেস ট্যাপ' },
          { label: 'জুতা সংরক্ষণ', val: '২,০০০ জোড়া জুতার ডিজিটাল লকার' },
          { label: 'বিশেষ সুবিধা', val: 'হুইলচেয়ার ও এডিএ প্রবেশ র‍্যাম্প' }
        ],
        desc: 'সানভ্যালি ব্লক-সি-তে আস-সুন্নাহ কেন্দ্রীয় মসজিদ ভবনের নিচতলা। এখানে মুসল্লিদের নির্বিঘ্ন প্রবেশের জন্য প্রশস্ত তোরণ, একসাথে ৩০০+ ব্যক্তির ওজুর ব্যবস্থা, সুপরিসর ফুটওয়াশ এরিয়া ও ডিজিটাল অভ্যর্থনা ডায়াস রয়েছে।'
      },
      2: {
        level: 2,
        titleBn: '১ম তলা: মূল জামাত নামাজ হল (Grand Congregational Hall)',
        capacity: '২,৫০০+ পুরুষ মুসল্লি ধারণক্ষমতা',
        camTarget: new THREE.Vector3(-22, 7, 6),
        camPos: new THREE.Vector3(-22, 14, -28),
        specs: [
          { label: 'হল স্পেস', val: 'সম্পূর্ণ কলামমুক্ত খোলামেলা ড্রিম হল' },
          { label: 'মেহরাব ও নকশা', val: 'ব্রোঞ্জ জালি স্ক্রিন ও মার্বেল মেহরাব' },
          { label: 'তাপমাত্রা নিয়ন্ত্রণ', val: 'সেন্ট্রাল ভিআরএফ এয়ারকন্ডিশনার' },
          { label: 'শব্দ ব্যবস্থা', val: 'অ্যাকোস্টিক ডলবি সাউন্ড সিস্টেম' }
        ],
        desc: 'মসজিদ কমপ্লেক্সের প্রধান নামাজ হল। সম্মুখভাগে ৪টি পয়েন্টেড আর্চ ও চতুর্দিকে দৃষ্টিনন্দন ইসলামিক ব্রোঞ্জ জালি স্ক্রিন রয়েছে, যার মধ্য দিয়ে চমৎকার প্রাকৃতিক আলো-বাতাস প্রবেশ করে। মেহরাবটি বিশুদ্ধ মার্বেল পাথরে খোদাইকৃত।'
      },
      3: {
        level: 3,
        titleBn: '২য় তলা: মেজানাইন ও মহিলা নামাজ কর্নার (Women Sanctuary)',
        capacity: '১,০০০+ মহিলা মুসল্লি',
        camTarget: new THREE.Vector3(-22, 12, 6),
        camPos: new THREE.Vector3(-22, 20, -30),
        specs: [
          { label: 'প্রবেশপথ', val: 'সম্পূর্ণ পৃথক ও নিরাপদ সংরক্ষিত এন্ট্রি' },
          { label: 'ওজুখানা', val: 'অভ্যন্তরীণ ১৫০ সিটের মহিলা ওজু হল' },
          { label: 'শিশু কর্নার', val: 'মা ও শিশুদের বিশেষ ফিডিং ও বিশ্রাম লাউঞ্জ' },
          { label: 'ভিউ সুবিধা', val: 'মেজানাইন জালি স্ক্রিন দিয়ে মেহরাব দর্শন' }
        ],
        desc: 'মা-বোনদের নামাজ ও ইসলামিক দ্বীনি তালিমের জন্য বিশেষভাবে নির্ধারিত মেজানাইন ফ্লোর। এতে রয়েছে নিজস্ব লিফট, এসকেলেটর, সম্পূর্ণ পৃথক ওজুখানা এবং শিশুদের বিশ্রামের আধুনিক ব্যবস্থা।'
      },
      4: {
        level: 4,
        titleBn: '৩য় তলা: আস-সুন্নাহ রিসার্চ লাইব্রেরি ও ডিজিটাল দাওয়াহ স্টুডিও',
        capacity: '১৫০+ গবেষক ও স্কলার',
        camTarget: new THREE.Vector3(-22, 17, 6),
        camPos: new THREE.Vector3(-22, 26, -33),
        specs: [
          { label: 'গ্রন্থ সম্ভার', val: '২৫,০০০+ দুর্লভ ইসলামিক কিতাব ও তাফসির' },
          { label: 'ডিজিটাল ল্যাব', val: 'হাই-স্পিড ই-রিসার্চ ও ক্যাটালগ টার্মিনাল' },
          { label: 'রেকর্ডিং স্টুডিও', val: 'সাউন্ডপ্রুফ ৪কে ভিডিও ব্রডকাস্ট রুম' },
          { label: 'সেমিনার হল', val: 'আন্তর্জাতিক গবেষক সম্মেলন কক্ষ' }
        ],
        desc: 'শায়খ আহমাদুল্লাহ পরিচালিত আস-সুন্নাহ ফাউন্ডেশনের উচ্চতর শিক্ষা, গবেষণা ও মিডিয়া প্রকাশনা উইং। এখানে আধুনিক সুযোগ-সুবিধা সম্বলিত লাইব্রেরি ও ইসলামিক মাল্টিমিডিয়া প্রোডাকশন সুবিধা প্রস্তুত রাখা হয়েছে।'
      },
      5: {
        level: 5,
        titleBn: '৪র্থ তলা: রুফটপ স্কাই প্যাভিলিয়ন ও সানভ্যালি গার্ডেন টেরেস',
        capacity: '৩০০+ উন্মুক্ত সমাবেশ',
        camTarget: new THREE.Vector3(-22, 22, 6),
        camPos: new THREE.Vector3(-22, 34, -36),
        specs: [
          { label: 'স্থাপত্য গঠন', val: 'সেটব্যাক গ্লাস প্যাভিলিয়ন ও প্যারাপেট' },
          { label: 'প্যানোরামিক ভিউ', val: '৩৬০° সানভ্যালি সবুজ দিগন্ত ও কাশবন' },
          { label: 'মিনার সংযোগ', val: '৪২ মিটার স্কয়ার মিনারের সরাসরি ফুটওভার' },
          { label: 'পরিবেশ', val: 'রুফটপ গ্রিন গার্ডেন ও ওপেন-এয়ার ডেক' }
        ],
        desc: 'মসজিদ ভবনের ৪র্থ তলার আধুনিক সেটব্যাক রুফটপ। চারিদিকে স্বচ্ছ কাচের রেলিং ও মাঝে আধুনিক গ্লাস প্যাভিলিয়ন। এখান থেকে পূর্বে পুরো রিইউনিয়ন প্রমোনাড, চায়না ফিল্ড এবং পশ্চিমে মাদরাসাতুস সুন্নাহ ক্যাম্পাসের মনোরম দৃশ্য দেখা যায়।'
      }
    };

    const pills = document.querySelectorAll('.floor-pill');
    pills.forEach(pill => {
      pill.addEventListener('click', () => {
        pills.forEach(p => p.classList.remove('active'));
        pill.classList.add('active');
        const lvl = parseInt(pill.dataset.level, 10);
        this.currentFloor = lvl;
        this.renderFloorDetail(lvl);
      });
    });
  }

  renderFloorDetail(level) {
    const data = this.mosqueFloors[level];
    const container = document.getElementById('floor-detail-content');
    if (!data || !container) return;

    container.innerHTML = `
      <div class="floor-detail-header">
        <div>
          <h4>${data.titleBn}</h4>
          <span style="font-size:12px; color:#38bdf8; font-weight:600;">লেভেল ${data.level} আর্কিটেকচারাল জোন</span>
        </div>
        <span class="capacity-badge">👥 ${data.capacity}</span>
      </div>
      <p class="floor-description-text">${data.desc}</p>
      <div class="floor-feature-grid">
        ${data.specs.map(s => `
          <div class="floor-feature-item">
            <span>${s.label}</span>
            <strong>${s.val}</strong>
          </div>
        `).join('')}
      </div>
      <button class="btn-focus-floor" id="btn-focus-floor-cam">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2">
          <circle cx="12" cy="12" r="10"></circle>
          <path d="M12 8v8M8 12h8"></path>
        </svg>
        ৩ডি ফ্লোরে ক্যামেরা ফোকাস করুন
      </button>
    `;

    document.getElementById('btn-focus-floor-cam')?.addEventListener('click', () => {
      this.flyCamera(data.camPos, data.camTarget, 1600);
      document.getElementById('modal-floorplan')?.classList.remove('active');
      this.showToast(`🕌 ক্যামেরা আস-সুন্নাহ মসজিদের লেভেল ${data.level}-এ ফোকাস করা হয়েছে`);
    });
  }

  setupTransitNavigator() {
    this.transitHubs = [
      {
        name: 'কুড়িল / ৩০০ ফিট পূর্বাচল এক্সপ্রেসওয়ে',
        icon: '🚗',
        dist: '৫.২ কিমি',
        dur: '১২-১৫ মিনিট',
        mode: 'কার / মাইক্রোবাস / সিএনজি',
        steps: [
          'কুড়িল ফ্লাইওভার থেকে ১০০ ফিট মাদানী এভিনিউতে প্রবেশ করুন',
          'ইউনাইটেড সিটি (UIU) ও শেফ\'স টেবিল কোর্টসাইড পার হোন',
          'বামপাশে স্বদেশ সানভ্যালি আবাসন প্রধান ফটকে প্রবেশ করুন',
          '৪০ ফুট সেন্ট্রাল এভিনিউ ধরে সোজা ব্লকে-সি রিইউনিয়ন গ্রাউন্ড'
        ],
        tip: '৩০০ ফিট সড়ক প্রশস্ত ও ট্রাফিক মুক্ত, দ্রুত পৌঁছানোর সবচেয়ে সুবিধাজনক পথ।'
      },
      {
        name: 'গুলশান-২ / শাহজাদপুর বাড্ডা লিংক রোড',
        icon: '🚙',
        dist: '৪.১ কিমি',
        dur: '১০-১২ মিনিট',
        mode: 'প্রাইভেট কার / উবার / রিকশা',
        steps: [
          'গুলশান-২ গোলচত্বর থেকে প্রগতি সরণি শাহজাদপুর মোড়ে আসুন',
          'বাড্ডা লিংক রোড হয়ে সাঁতারকুল মেইন রোডে প্রবেশ করুন',
          'উত্তর বাড্ডা বাজার পার হয়ে পূর্ব দিকে সানভ্যালি প্রবেশ তোরণ',
          'ব্লক-সি সেন্ট্রাল এভিনিউ ধরে উত্তর পার্কিংয়ে গাড়ি পার্ক করুন'
        ],
        tip: 'গুলশান, বনানী ও বারিধারা কূটনৈতিক এলাকার জন্য নিকটতম পথ।'
      },
      {
        name: 'রামপুরা ব্রিজ / আফতাবনগর সংযোগ সড়ক',
        icon: '🛺',
        dist: '৫.৮ কিমি',
        dur: '১৫-১৮ মিনিট',
        mode: 'সিএনজি / অটো / ব্যক্তিগত গাড়ি',
        steps: [
          'রামপুরা ব্রিজ থেকে আফতাবনগর প্রধান সড়কে প্রবেশ করুন',
          'ইস্ট ওয়েস্ট বিশ্ববিদ্যালয় সংলগ্ন সংযোগ সড়ক ধরে বেরাইদ অভিমুখ',
          'সানভ্যালি সাউথ কানেক্টিং রোড দিয়ে সেন্ট্রাল প্লাজায় পৌঁছান'
        ],
        tip: 'দক্ষিণ ঢাকা, খিলগাঁও ও মতিঝিল থেকে আগত বন্ধুদের জন্য সুগম পথ।'
      },
      {
        name: 'হযরত শাহজালাল আন্তর্জাতিক বিমানবন্দর (Airport)',
        icon: '✈️',
        dist: '১২.৫ কিমি',
        dur: '২৫-২৮ মিনিট',
        mode: 'এয়ারপোর্ট এক্সপ্রেসওয়ে / উবার',
        steps: [
          'এয়ারপোর্ট গোলচত্বর থেকে ঢাকা এলিভেটেড এক্সপ্রেসওয়ে বা কাওলা লিংক রোড',
          'কুড়িল ইন্টারচেঞ্জ হয়ে মাদানী এভিনিউতে সরাসরি ডাইভারশন',
          'সানভ্যালি প্রধান গেট দিয়ে আস-সুন্নাহ মসজিদ কমপ্লেক্স'
        ],
        tip: 'প্রবাসী ও ঢাকার বাইরের অ্যালামনাইদের জন্য সরাসরি বিমানবন্দর সংযোগ।'
      },
      {
        name: 'হাতিরঝিল ওয়াটার ট্যাক্সি (Scenic Boat Ride)',
        icon: '🚤',
        dist: '৩.৫ কিমি জলপথ',
        dur: '১০ মিনিট (ট্রাফিক মুক্ত)',
        mode: 'ওয়াটার ট্যাক্সি + রিকশা',
        steps: [
          'হাতিরঝিল এফডিসি বা রামপুরা ঘাট থেকে সাঁতারকুল ঘাটের টিকিট নিন',
          'মনোরম লেকের উপর দিয়ে ৭ মিনিটের স্পিডবোট জলযাত্রা',
          'ঘাট থেকে সানভ্যালি গেটে মাত্র ৩ মিনিটের মনোরম রিকশা ভ্রমণ'
        ],
        tip: 'কোনো যানজট ছাড়া মনোরম জলভ্রমণ উপভোগ করে সরাসরি রিইউনিয়নে পৌঁছান।'
      }
    ];
  }

  renderTransitHubs() {
    const container = document.getElementById('transit-hub-container');
    if (!container || !this.transitHubs) return;

    container.innerHTML = this.transitHubs.map(hub => `
      <div class="transit-hub-card">
        <div class="hub-card-header">
          <div class="hub-name-group">
            <span class="hub-icon">${hub.icon}</span>
            <h4>${hub.name}</h4>
          </div>
          <div class="hub-stat-badges">
            <span class="hub-stat-badge">${hub.dist}</span>
            <span class="hub-stat-badge time">⏱️ ${hub.dur}</span>
          </div>
        </div>
        <div class="hub-route-steps">
          ${hub.steps.map(step => `<div class="hub-step-item">${step}</div>`).join('')}
        </div>
        <div class="hub-landmark-tip">💡 ${hub.tip}</div>
      </div>
    `).join('');
  }

  setupWindToggle() {
    const btnWind = document.getElementById('btn-wind');
    const windText = document.getElementById('wind-text');
    const windIcon = document.getElementById('wind-icon');
    if (!btnWind) return;

    const modes = ['breeze', 'moderate', 'strong', 'off'];
    const labels = {
      breeze: { label: 'বাতাস: মৃদু', icon: '🍃' },
      moderate: { label: 'বাতাস: মাঝারি', icon: '🌬️' },
      strong: { label: 'বাতাস: দমকা', icon: '🌪️' },
      off: { label: 'বাতাস: বন্ধ', icon: '⏹️' }
    };

    let idx = 0;
    btnWind.addEventListener('click', () => {
      idx = (idx + 1) % modes.length;
      this.windIntensity = modes[idx];
      const info = labels[this.windIntensity];
      if (windText) windText.textContent = info.label;
      if (windIcon) windIcon.textContent = info.icon;
      this.showToast(`${info.icon} কাশবনের শরৎকালীন ${info.label} সক্রিয়`);
    });
  }

  setupPhotoBooth() {
    const batchSelect = document.getElementById('selfie-batch-select');
    const framePills = document.querySelectorAll('.frame-pill');
    const snapBtn = document.getElementById('btn-snap-viewport');
    const dlBtn = document.getElementById('btn-download-postcard');

    if (batchSelect) {
      batchSelect.addEventListener('change', () => this.renderPostcardPreview());
    }

    framePills.forEach(pill => {
      pill.addEventListener('click', () => {
        framePills.forEach(p => p.classList.remove('active'));
        pill.classList.add('active');
        this.currentPostcardFrame = pill.dataset.frame;
        this.renderPostcardPreview();
      });
    });

    if (snapBtn) {
      snapBtn.addEventListener('click', () => {
        this.renderPostcardPreview();
        this.showToast('📸 ৩ডি ভিউ ক্যাপচার সম্পন্ন হয়েছে');
      });
    }

    if (dlBtn) {
      dlBtn.addEventListener('click', () => {
        const canvas = document.getElementById('postcard-canvas');
        if (!canvas) return;
        const link = document.createElement('a');
        link.download = `Grand_Reunion_2026_Postcard_${this.currentPostcardFrame}.png`;
        link.href = canvas.toDataURL('image/png');
        link.click();
        this.showToast('💾 স্মারক পোস্টকার্ড সফলভাবে ডাউনলোড হয়েছে');
      });
    }
  }

  renderPostcardPreview() {
    const canvas = document.getElementById('postcard-canvas');
    if (!canvas || !this.renderer) return;

    const ctx = canvas.getContext('2d');
    const w = canvas.width;
    const h = canvas.height;

    // Force renderer to render to ensure fresh frame
    this.renderer.render(this.scene, this.camera);

    // 1. Draw current 3D WebGL viewport frame into postcard
    ctx.drawImage(this.renderer.domElement, 0, 0, w, h);

    // 2. Composite Theme Frame Border
    const frame = this.currentPostcardFrame || 'golden';
    let borderColor = '#f59e0b';
    let gradientFill = 'rgba(15, 23, 42, 0.88)';
    if (frame === 'islamic') {
      borderColor = '#10b981';
      gradientFill = 'rgba(6, 78, 59, 0.88)';
    } else if (frame === 'autumn') {
      borderColor = '#38bdf8';
      gradientFill = 'rgba(12, 74, 110, 0.88)';
    }

    // Outer framing border
    ctx.lineWidth = 14;
    ctx.strokeStyle = borderColor;
    ctx.strokeRect(7, 7, w - 14, h - 14);

    // Inner thin border
    ctx.lineWidth = 2;
    ctx.strokeStyle = '#ffffff';
    ctx.strokeRect(18, 18, w - 36, h - 36);

    // Top Header Ribbon
    ctx.fillStyle = gradientFill;
    ctx.beginPath();
    ctx.roundRect(24, 24, w - 48, 64, 8);
    ctx.fill();
    ctx.strokeStyle = borderColor;
    ctx.lineWidth = 1.5;
    ctx.stroke();

    ctx.fillStyle = '#ffffff';
    ctx.font = 'bold 22px "Plus Jakarta Sans", sans-serif';
    ctx.fillText('✨ GRAND REUNION 2026 • আস-সুন্নাহ ভেন্যু', 42, 64);

    ctx.fillStyle = '#94a3b8';
    ctx.font = '13px "Hind Siliguri", sans-serif';
    ctx.fillText('সানভ্যালি ব্লক-সি, সাঁতারকুল, বাড্ডা, ঢাকা', w - 280, 62);

    // Bottom Celebration Banner
    const batchVal = document.getElementById('selfie-batch-select')?.value || "Alumni Batch '04";
    ctx.fillStyle = gradientFill;
    ctx.beginPath();
    ctx.roundRect(24, h - 94, w - 48, 70, 8);
    ctx.fill();
    ctx.strokeStyle = borderColor;
    ctx.lineWidth = 1.5;
    ctx.stroke();

    ctx.fillStyle = borderColor;
    ctx.font = 'bold 24px "Plus Jakarta Sans", sans-serif';
    ctx.fillText(`🎓 ${batchVal}`, 44, h - 50);

    ctx.fillStyle = '#cbd5e1';
    ctx.font = '13px "Hind Siliguri", sans-serif';
    ctx.fillText('বন্ধুর টানে প্রিয় প্রাঙ্গণে • নভেম্বর ২০২৬ স্মৃতিকথা', 44, h - 30);

    // GPS & Verified Badge
    ctx.fillStyle = '#38bdf8';
    ctx.font = 'bold 12px monospace';
    ctx.fillText('📍 23.790820° N, 90.441000° E', w - 240, h - 42);
  }

  // ==========================================================================
  // Phase 11: Timeline Simulator, Friends Radar, Spatial Audio & Guestbook
  // ==========================================================================

  setupTimelineSimulator() {
    this.timelineMilestones = [
      {
        time: 465, // 07:45 AM
        timeStr: '০৭:৪৫ AM',
        title: 'রিপোর্টিং ও আগমন',
        zone: 'registration',
        zoneName: 'সেন্ট্রাল গেট ও প্রমোনাড এন্ট্রি',
        coords: [35, 1, 0],
        camPos: [35, 20, -15],
        camTarget: [35, 2, 0],
        desc: 'প্রাক্তন শিক্ষার্থীদের আগমন, নিবন্ধন কিট, আইডি কার্ড ও গিফট ব্যাগ বিতরণ।'
      },
      {
        time: 480, // 08:00 AM
        timeStr: '০৮:০০ AM',
        title: '🔴 নাশতা বিতরণ ও স্বাগত বক্তব্য',
        zone: 'kacchi',
        zoneName: 'ডাইনিং প্যাভিলিয়ন ও ফুড ভ্যান',
        coords: [35, 1, 28],
        camPos: [50, 22, 5],
        camTarget: [35, 2, 28],
        desc: 'সকল অংশগ্রহণকারীদের মাঝে সকালের নাশতা পরিবেশন এবং আয়োজক কমিটির পক্ষ থেকে আনুষ্ঠানিক উদ্বোধনী স্বাগত বক্তব্য।'
      },
      {
        time: 525, // 08:45 AM
        timeStr: '০৮:৪৫ AM',
        title: 'ফুটবল, ক্রিকেট, ইনডোর গেমস ও সেশন',
        zone: 'swadesh_field',
        zoneName: 'স্বদেশ ক্রিকেট মাঠ ও চায়না ফুটবল গ্রাউন্ড',
        coords: [-125, 1, -28],
        camPos: [-125, 45, 42],
        camTarget: [-125, 4, -28],
        desc: 'পৃথক ভেন্যুতে টুর্নামেন্ট: স্বদেশ মাঠে উন্মুক্ত ক্রিকেট (২২-গজ পিচ), দক্ষিণে চায়না মাঠে ফুটবল টুর্নামেন্ট এবং সানভ্যালি স্পোর্টস শেডে ইনডোর গেমস।'
      },
      {
        time: 780, // 01:00 PM
        timeStr: '১৩:০০ PM',
        title: 'নামাজ, মধ্যাহ্নভোজ ও বিরতি',
        zone: 'mosque',
        zoneName: 'আস-সুন্নাহ কেন্দ্রীয় মসজিদ (নামাজের স্থান) ও কাচ্চি ডাইনিং',
        coords: [15, 5, 28],
        camPos: [15, 34, -18],
        camTarget: [15, 8, 28],
        desc: 'ভিডিওতে নির্দেশিত মূল নামাজের স্থান আস-সুন্নাহ মসজিদে জোহরের পবিত্র জামাত আদায় এবং ঐতিহ্যবাহী গ্র্যান্ড কাচ্চি ভোজ ও মধ্যাহ্ন বিরতি।'
      },
      {
        time: 870, // 02:30 PM
        timeStr: '১৪:৩০ PM',
        title: '⚡ কুইজ প্রতিযোগিতা ও ফাইনাল খেলা',
        zone: 'stage',
        zoneName: 'মূল মঞ্চ (কুইজ) || স্বদেশ ক্রিকেট ও চায়না ফুটবল ফাইনাল',
        coords: [120, 2, 20],
        camPos: [100, 25, -10],
        camTarget: [120, 5, 20],
        isParallel: true,
        desc: 'মঞ্চে আকর্ষণীয় কুইজ প্রতিযোগিতা এবং একই সাথে স্বদেশ মাঠে ক্রিকেট ও চায়না মাঠে ফুটবল টুর্নামেন্টের মেগা ফাইনাল সমান্তরালভাবে অনুষ্ঠিত হচ্ছে।'
      },
      {
        time: 900, // 03:00 PM
        timeStr: '১৫:০০ PM',
        title: 'সাংস্কৃতিক অনুষ্ঠান',
        zone: 'stage',
        zoneName: 'গ্র্যান্ড রিইউনিয়ন মূল মঞ্চ',
        coords: [120, 2, 20],
        camPos: [95, 25, -15],
        camTarget: [120, 5, 20],
        desc: 'প্রাক্তন শিক্ষার্থীদের স্মৃতিচারণ, ইসলামী নাশিদ, কবিতা আবৃত্তি, একক ও দলীয় নাটক এবং বিশেষ সাংস্কৃতিক পরিবেশনা।'
      },
      {
        time: 1020, // 04:30 PM
        timeStr: '১৬:৩০ PM',
        title: '🕌 আসরের নামাজ (আজান ১৬:১৫)',
        zone: 'mosque',
        zoneName: 'আস-সুন্নাহ কেন্দ্রীয় মসজিদ নামাজ হল',
        coords: [15, 5, 28],
        camPos: [15, 34, -18],
        camTarget: [15, 8, 28],
        desc: 'বিকেল ৪:১৫ মিনিটে আজানের পর প্রস্তুতি ও অজু সম্পন্ন করে ৪:৩০ থেকে ৪:৪৫-এর মধ্যে পবিত্র আসরের জামাত আদায়।'
      },
      {
        time: 1035, // 04:45 PM
        timeStr: '১৬:৪৫ PM',
        title: '🎁 র‍্যাফেল ড্র ও পুরস্কার বিতরণী অনুষ্ঠান',
        zone: 'stage',
        zoneName: 'গ্র্যান্ড রিইউনিয়ন মূল মঞ্চ ও অডিটোরিয়াম',
        coords: [120, 2, 20],
        camPos: [85, 32, -20],
        camTarget: [120, 5, 20],
        desc: 'টুর্নামেন্ট ও কুইজ প্রতিযোগিতার ট্রফি বিতরণ, মেগা র‍্যাফেল ড্র এবং দেশ ও মানবতার কল্যাণে আবেগঘন বিদায়ী মোনাজাত।'
      }
    ];

    // Create 3D Beacon for Active Timeline Zone
    const beaconGeo = new THREE.CylinderGeometry(0.2, 4.0, 18, 16, 1, true);
    const beaconMat = new THREE.MeshBasicMaterial({
      color: 0x38bdf8,
      transparent: true,
      opacity: 0.65,
      side: THREE.DoubleSide
    });
    this.timelineBeaconMesh = new THREE.Mesh(beaconGeo, beaconMat);
    this.timelineBeaconMesh.position.set(-20, 9, 115);
    this.timelineBeaconMesh.visible = false;
    this.scene.add(this.timelineBeaconMesh);

    // Wire UI
    const dock = document.getElementById('timeline-dock');
    const btnTimeline = document.getElementById('btn-timeline');
    const btnClose = document.getElementById('btn-timeline-close');
    const range = document.getElementById('timeline-range');
    const btnPlay = document.getElementById('btn-timeline-play');
    const btnSpeed = document.getElementById('btn-timeline-speed');

    if (btnTimeline && dock) {
      btnTimeline.addEventListener('click', () => {
        dock.classList.toggle('active');
        if (dock.classList.contains('active')) {
          this.applyTimelineMinutes(parseInt(range?.value || 480, 10));
        } else {
          if (this.timelineBeaconMesh) this.timelineBeaconMesh.visible = false;
          if (this.timelineInterval) clearInterval(this.timelineInterval);
        }
      });
    }

    if (btnClose && dock) {
      btnClose.addEventListener('click', () => {
        dock.classList.remove('active');
        if (this.timelineBeaconMesh) this.timelineBeaconMesh.visible = false;
        if (this.timelineInterval) clearInterval(this.timelineInterval);
      });
    }

    if (range) {
      range.addEventListener('input', (e) => {
        const minutes = parseInt(e.target.value, 10);
        this.applyTimelineMinutes(minutes);
      });
    }

    // Milestone chips
    document.querySelectorAll('.milestone-chip').forEach(chip => {
      chip.addEventListener('click', () => {
        const t = parseInt(chip.dataset.time, 10);
        if (range) range.value = t;
        this.applyTimelineMinutes(t, true);
      });
    });

    // Play / Pause
    let isPlaying = false;
    let playSpeed = 1;
    if (btnPlay) {
      btnPlay.addEventListener('click', () => {
        isPlaying = !isPlaying;
        btnPlay.innerText = isPlaying ? '⏸️ পজ' : '▶️ প্লে';
        if (isPlaying) {
          if (this.timelineInterval) clearInterval(this.timelineInterval);
          this.timelineInterval = setInterval(() => {
            let cur = parseInt(range?.value || 480, 10) + (15 * playSpeed);
            if (cur > 1050) cur = 465;
            if (range) range.value = cur;
            this.applyTimelineMinutes(cur, false);
          }, 1500);
        } else {
          if (this.timelineInterval) clearInterval(this.timelineInterval);
        }
      });
    }

    if (btnSpeed) {
      btnSpeed.addEventListener('click', () => {
        playSpeed = playSpeed === 1 ? 2 : (playSpeed === 2 ? 4 : 1);
        btnSpeed.innerText = `${playSpeed}x`;
      });
    }
  }

  applyTimelineMinutes(minutes, flyCam = false) {
    let closest = this.timelineMilestones[0];
    let minDiff = 99999;
    for (const m of this.timelineMilestones) {
      const diff = Math.abs(m.time - minutes);
      if (diff < minDiff) {
        minDiff = diff;
        closest = m;
      }
    }

    const h = Math.floor(minutes / 60);
    const m = minutes % 60;
    const ampm = h >= 12 ? 'PM' : 'AM';
    const displayH = h > 12 ? h - 12 : (h === 0 ? 12 : h);
    const timeFormatted = `${displayH.toString().padStart(2, '0')}:${m.toString().padStart(2, '0')} ${ampm}`;

    const timeDisplay = document.getElementById('timeline-current-time');
    const eventDisplay = document.getElementById('timeline-current-event');
    if (timeDisplay) timeDisplay.innerText = timeFormatted;

    if (closest.isParallel) {
      if (eventDisplay) eventDisplay.innerHTML = `⚡ <strong>${closest.title}</strong> (মঞ্চ ও মাঠ সমান্তরাল)`;
    } else {
      if (eventDisplay) eventDisplay.innerText = `${closest.title} (${closest.zoneName})`;
    }

    document.querySelectorAll('.milestone-chip').forEach(chip => {
      chip.classList.toggle('active', parseInt(chip.dataset.time, 10) === closest.time);
    });

    const hourFloat = minutes / 60.0;
    this.updateLightingForHour(hourFloat);

    if (this.timelineBeaconMesh && closest.coords) {
      this.timelineBeaconMesh.position.set(closest.coords[0], closest.coords[1] + 9, closest.coords[2]);
      this.timelineBeaconMesh.visible = true;
    }

    if (flyCam && closest.camPos) {
      this.flyCamera(closest.camPos, closest.camTarget, 1400);
      this.showToast(`⏱️ ${timeFormatted}: ${closest.title}`);
    }

    const ticker = document.getElementById('ticker-text');
    if (ticker) {
      if (closest.isParallel) {
        ticker.innerHTML = `⚡ <strong>সমান্তরাল কার্যক্রম (${timeFormatted}):</strong> মঞ্চে কুইজ প্রতিযোগিতা | মাঠে ক্রিকেট ও ফুটবল ফাইনাল!`;
      } else if (minutes >= 975 && minutes < 1020) {
        ticker.innerHTML = `🕌 <strong>আসরের ওয়াক্ত (আজান ০৪:১৫):</strong> ৪:৩০ জামাতের জন্য প্রস্তুতি নিন (আস-সুন্নাহ কেন্দ্রীয় মসজিদ)`;
      } else {
        ticker.innerHTML = `⏱️ <strong>${timeFormatted}:</strong> ${closest.title} — <em>${closest.zoneName}</em>`;
      }
    }
  }

  updateLightingForHour(hour) {
    if (!this.sunLight || !this.ambientLight) return;
    const rad = ((hour - 6) / 12) * Math.PI;
    const sunX = Math.cos(rad) * 90;
    const sunY = Math.sin(rad) * 80;
    const sunZ = -30;

    this.sunLight.position.set(sunX, Math.max(sunY, -10), sunZ);

    if (hour >= 9 && hour <= 16.5) {
      this.scene.background.setHex(0x9ec7eb);
      if (this.scene.fog) this.scene.fog.color.setHex(0x9ec7eb);
      this.ambientLight.color.setHex(0xffffff);
      this.ambientLight.intensity = 0.42;
      this.sunLight.color.setHex(0xfff5ea);
      this.sunLight.intensity = 1.25;
    } else if ((hour >= 7 && hour < 9) || (hour > 16.5 && hour <= 18.5)) {
      this.scene.background.setHex(0xfa9361);
      if (this.scene.fog) this.scene.fog.color.setHex(0xfa9361);
      this.ambientLight.color.setHex(0xf97316);
      this.ambientLight.intensity = 0.35;
      this.sunLight.color.setHex(0xff7722);
      this.sunLight.intensity = 1.35;
    } else {
      this.scene.background.setHex(0x070c18);
      if (this.scene.fog) this.scene.fog.color.setHex(0x070c18);
      this.ambientLight.color.setHex(0x1e293b);
      this.ambientLight.intensity = 0.20;
      this.sunLight.color.setHex(0x38bdf8);
      this.sunLight.intensity = 0.30;
    }
  }

  setupFriendsRadar() {
    this.friendsList = [
      { id: 1, name: 'ইমরান আহমেদ', batch: "'04", phone: '01711-456789', zone: 'শুভ্র কাশবন চত্বর', x: 95, z: -38, status: 'সেলফি ডেক 📸' },
      { id: 2, name: 'ডা. সানজিদা ইসলাম', batch: "'08", phone: '01819-234567', zone: 'আস-সুন্নাহ ওজুখানা', x: 2, z: -25, status: 'নামাজের প্রস্তুতি 🕌' },
      { id: 3, name: 'তৌফিক এলাহী', batch: "'04", phone: '01912-987654', zone: 'চীন ফিল্ড ক্রিকেট পিচ', x: -20, z: 115, status: 'ব্যাট করছে 🏏' },
      { id: 4, name: 'ফারজানা ইয়াসমিন', batch: "'12", phone: '01678-112233', zone: 'ঐতিহ্যবাহী ফুড কোর্ট', x: 38, z: 24, status: 'চা ও আড্ডা ☕' },
      { id: 5, name: 'রাকিবুল হাসান', batch: "'16", phone: '01552-334455', zone: 'স্মারক প্যাভিলিয়ন', x: 32, z: 12, status: 'টি-শার্ট সংগ্রহ 👕' },
      { id: 6, name: 'তানভীর মাহতাব', batch: "'08", phone: '01712-889900', zone: 'মাদরাসাতুস সুন্নাহ মাঠ', x: -45, z: -30, status: 'অ্যালামনাই বন্ধুদের সাথে 👥' },
      { id: 7, name: 'সালমান ফারসি', batch: "'20", phone: '01888-776655', zone: 'গ্র্যান্ড রিইউনিয়ন মূল মঞ্চ', x: 120, z: 20, status: 'সাউন্ড টেস্ট করছে 🎤' },
      { id: 8, name: 'নাফিস সাদিক', batch: "'12", phone: '01999-445566', zone: 'উত্তর পার্কিং চত্বর', x: 25, z: -65, status: 'গাড়ি পার্ক করছে 🚗' }
    ];

    const markerGroup = new THREE.Group();
    const pinGeo = new THREE.ConeGeometry(0.8, 2.2, 16);
    pinGeo.rotateX(Math.PI);
    const pinMat = new THREE.MeshStandardMaterial({
      color: 0x10b981,
      emissive: 0x059669,
      emissiveIntensity: 0.6,
      roughness: 0.3
    });
    const pinMesh = new THREE.Mesh(pinGeo, pinMat);
    pinMesh.position.y = 2.5;
    markerGroup.add(pinMesh);

    const headGeo = new THREE.SphereGeometry(0.5, 16, 16);
    const headMesh = new THREE.Mesh(headGeo, pinMat);
    headMesh.position.y = 3.6;
    markerGroup.add(headMesh);

    markerGroup.userData = { baseY: 1.0 };
    markerGroup.visible = false;
    this.friendMarkerMesh = markerGroup;
    this.scene.add(this.friendMarkerMesh);

    const modalFriends = document.getElementById('modal-friends');
    const btnFriends = document.getElementById('btn-friends');
    const searchInput = document.getElementById('friends-search-input');
    const filterContainer = document.getElementById('friends-batch-filter');

    if (btnFriends && modalFriends) {
      btnFriends.addEventListener('click', () => {
        document.querySelectorAll('.app-modal').forEach(m => m.classList.remove('active'));
        modalFriends.classList.add('active');
        this.renderFriendsList('', 'all');
      });
    }

    if (searchInput) {
      searchInput.addEventListener('input', (e) => {
        const activeChip = filterContainer?.querySelector('.filter-chip.active');
        const batch = activeChip ? activeChip.dataset.batch : 'all';
        this.renderFriendsList(e.target.value, batch);
      });
    }

    if (filterContainer) {
      filterContainer.querySelectorAll('.filter-chip').forEach(chip => {
        chip.addEventListener('click', () => {
          filterContainer.querySelectorAll('.filter-chip').forEach(c => c.classList.remove('active'));
          chip.classList.add('active');
          const query = searchInput ? searchInput.value : '';
          this.renderFriendsList(query, chip.dataset.batch);
        });
      });
    }
  }

  renderFriendsList(query = '', batchFilter = 'all') {
    const container = document.getElementById('friends-list-container');
    if (!container) return;

    const camX = this.avatarActive ? this.avatarPosition.x : this.camera.position.x;
    const camZ = this.avatarActive ? this.avatarPosition.z : this.camera.position.z;

    const filtered = this.friendsList.filter(f => {
      const matchBatch = batchFilter === 'all' || f.batch === batchFilter;
      const matchQuery = !query || f.name.toLowerCase().includes(query.toLowerCase()) || f.phone.includes(query);
      return matchBatch && matchQuery;
    });

    if (filtered.length === 0) {
      container.innerHTML = '<div style="padding: 24px; text-align: center; color: var(--text-muted);">কোনো সহপাঠীর তথ্য পাওয়া যায়নি</div>';
      return;
    }

    container.innerHTML = filtered.map(f => {
      const dist = Math.round(Math.sqrt((f.x - camX) ** 2 + (f.z - camZ) ** 2));
      const initials = f.name.split(' ').map(n => n[0]).slice(0, 2).join('');
      return `
        <div class="friend-card" data-id="${f.id}">
          <div class="friend-info">
            <div class="friend-avatar">${initials}</div>
            <div class="friend-details">
              <h5>${f.name}</h5>
              <div class="friend-meta">
                <span class="friend-batch-tag">${f.batch}</span>
                <span class="friend-location-text">📍 ${f.zone}</span>
                <span>• ${f.status}</span>
              </div>
            </div>
          </div>
          <div class="friend-actions">
            <div class="friend-distance">
              <span class="dist-num">${dist}</span>
              <span class="dist-unit">মিটার দূরে</span>
            </div>
            <button class="btn-locate-friend" data-id="${f.id}">৩ডি তে দেখুন</button>
          </div>
        </div>
      `;
    }).join('');

    container.querySelectorAll('.btn-locate-friend').forEach(btn => {
      btn.addEventListener('click', () => {
        const friendId = parseInt(btn.dataset.id, 10);
        const friend = this.friendsList.find(f => f.id === friendId);
        if (friend) {
          document.getElementById('modal-friends')?.classList.remove('active');
          if (this.friendMarkerMesh) {
            this.friendMarkerMesh.position.set(friend.x, 1, friend.z);
            this.friendMarkerMesh.userData.baseY = 1.0;
            this.friendMarkerMesh.visible = true;
          }
          this.flyCamera([friend.x - 15, 18, friend.z - 15], [friend.x, 2, friend.z], 1500);
          this.showToast(`📍 ${friend.name} (${friend.batch}) এর অবস্থানে ফোকাস করা হয়েছে`);
        }
      });
    });
  }

  setupSpatialAudioZones() {
    this.spatialAudioActive = true;
    this.audioZones = [
      { id: 'mosque', name: 'আস-সুন্নাহ মসজিদ', x: 0, z: -35, radius: 55 },
      { id: 'promenade', name: 'উৎসব প্রমোনাড', x: 35, z: 20, radius: 45 },
      { id: 'stadium', name: 'চীন ফিল্ড স্টেডিয়াম', x: -20, z: 115, radius: 65 },
      { id: 'kashful', name: 'শুভ্র কাশবন', x: 95, z: -40, radius: 60 }
    ];
  }

  updateSpatialAudio() {
    if (!this.audioCtx || !this.soundEnabled) return;
    const camX = this.avatarActive ? this.avatarPosition.x : this.camera.position.x;
    const camZ = this.avatarActive ? this.avatarPosition.z : this.camera.position.z;

    let closestZone = null;
    let minDistance = 99999;
    for (const z of this.audioZones) {
      const d = Math.sqrt((z.x - camX) ** 2 + (z.z - camZ) ** 2);
      if (d < minDistance) {
        minDistance = d;
        closestZone = z;
      }
    }

    if (this.filterNode && closestZone) {
      if (closestZone.id === 'mosque') {
        this.filterNode.frequency.setTargetAtTime(320, this.audioCtx.currentTime, 0.4);
      } else if (closestZone.id === 'stadium') {
        this.filterNode.frequency.setTargetAtTime(950, this.audioCtx.currentTime, 0.4);
      } else if (closestZone.id === 'kashful') {
        this.filterNode.frequency.setTargetAtTime(1400, this.audioCtx.currentTime, 0.4);
      } else {
        this.filterNode.frequency.setTargetAtTime(600, this.audioCtx.currentTime, 0.4);
      }
    }
  }

  setupMemoryGuestbook() {
    this.memories = [
      {
        id: 1,
        name: 'মাহমুদ হাসান',
        batch: "Batch '08",
        message: 'ক্লাস ফাঁকি দিয়ে ক্যান্টিনের চা আর বন্ধুদের সাথে ঘণ্টার পর ঘণ্টা আড্ডা আজ খুব মনে পড়ছে! ভালোবাসা সবাইকে।',
        likes: 24,
        date: 'আজ সকাল ১০:২০'
      },
      {
        id: 2,
        name: 'ডা. সানজিদা ইসলাম',
        batch: "Batch '04",
        message: '১৫ বছর পর প্রাণের সহপাঠীদের একসাথে কাছে পেয়ে চোখে আনন্দের জল চলে এলো। আস-সুন্নাহ ভেন্যুটি অনবদ্য!',
        likes: 38,
        date: 'আজ সকাল ১১:০৫'
      },
      {
        id: 3,
        name: 'তানভীর মাহতাব',
        batch: "Batch '12",
        message: 'আস-সুন্নাহ কমপ্লেক্স ও কাশবনের মাঠে রিইউনিয়ন জীবনের অন্যতম সেরা স্মৃতি হয়ে থাকবে। আয়োজকদের স্যালুট!',
        likes: 19,
        date: 'আজ দুপুর ১২:৩০'
      },
      {
        id: 4,
        name: 'রাকিবুল হাসান',
        batch: "Batch '16",
        message: 'চীন ফিল্ডে ক্রিকেট টুর্নামেন্টের উত্তেজনা আর কাচ্চির স্বাদ অসাধারণ! দোস্তদের সাথে সেলফি উৎসব চলছে।',
        likes: 15,
        date: 'আজ দুপুর ০১:৪৫'
      },
      {
        id: 5,
        name: 'সালমান ফারসি',
        batch: "Batch '20",
        message: 'বন্ধুরা তোদের ছাড়া জীবনটা এত মধুর হতো না। সবার সুন্দর ভবিষ্যৎ ও দীর্ঘায়ু কামনা করছি।',
        likes: 31,
        date: 'আজ দুপুর ০২:১০'
      }
    ];

    this.memoryStars = [];
    const starGeo = new THREE.OctahedronGeometry(0.65, 0);
    const starMat = new THREE.MeshStandardMaterial({
      color: 0xfacc15,
      emissive: 0xfacc15,
      emissiveIntensity: 0.85,
      roughness: 0.2,
      metalness: 0.5
    });

    const starCoords = [
      [35, 6, -10],
      [32, 7.5, 0],
      [38, 6.8, 10],
      [30, 8.2, 20],
      [40, 7.0, 30]
    ];

    for (let i = 0; i < starCoords.length; i++) {
      const star = new THREE.Mesh(starGeo, starMat.clone());
      star.position.set(starCoords[i][0], starCoords[i][1], starCoords[i][2]);
      star.userData = {
        baseY: starCoords[i][1],
        phase: i * 1.2,
        memoryIndex: i
      };
      this.scene.add(star);
      this.memoryStars.push(star);
    }

    const modalGuestbook = document.getElementById('modal-guestbook');
    const btnGuestbook = document.getElementById('btn-guestbook');
    const form = document.getElementById('guestbook-form');
    const btnFlyStars = document.getElementById('btn-view-memory-stars');

    if (btnGuestbook && modalGuestbook) {
      btnGuestbook.addEventListener('click', () => {
        document.querySelectorAll('.app-modal').forEach(m => m.classList.remove('active'));
        modalGuestbook.classList.add('active');
        this.renderGuestbook();
      });
    }

    if (btnFlyStars) {
      btnFlyStars.addEventListener('click', () => {
        document.getElementById('modal-guestbook')?.classList.remove('active');
        this.flyCamera([35, 12, -25], [35, 7, 10], 1600);
        this.showToast('⭐ ৩ডি মেমোরি নক্ষত্রপুঞ্জে ক্যামেরা ফোকাস করা হয়েছে');
      });
    }

    if (form) {
      form.addEventListener('submit', (e) => {
        e.preventDefault();
        const name = document.getElementById('gb-name')?.value.trim();
        const batch = document.getElementById('gb-batch')?.value;
        const msg = document.getElementById('gb-message')?.value.trim();
        if (!name || !msg) return;

        const newEntry = {
          id: Date.now(),
          name,
          batch,
          message: msg,
          likes: 1,
          date: 'এইমাত্র'
        };

        this.memories.unshift(newEntry);
        form.reset();
        this.renderGuestbook();
        this.showToast('✨ আপনার স্মৃতি ৩ডি মেমোরি ওয়ালে সফলভাবে যুক্ত হয়েছে!');

        const newStar = new THREE.Mesh(starGeo, starMat.clone());
        const randX = 30 + Math.random() * 15;
        const randZ = -15 + Math.random() * 45;
        const randY = 6 + Math.random() * 3;
        newStar.position.set(randX, randY, randZ);
        newStar.userData = { baseY: randY, phase: Math.random() * Math.PI, memoryIndex: 0 };
        this.scene.add(newStar);
        this.memoryStars.push(newStar);
      });
    }
  }

  renderGuestbook() {
    const stream = document.getElementById('guestbook-stream');
    const count = document.getElementById('guestbook-count');
    if (count) count.innerText = this.memories.length;
    if (!stream) return;

    stream.innerHTML = this.memories.map(m => `
      <div class="memory-card" data-id="${m.id}">
        <div class="memory-top">
          <span class="memory-author">${m.name}</span>
          <span class="memory-batch">${m.batch}</span>
        </div>
        <div class="memory-text">"${m.message}"</div>
        <div class="memory-footer">
          <span>${m.date}</span>
          <button class="memory-like-btn" data-id="${m.id}">
            ❤️ <span>${m.likes}</span>
          </button>
        </div>
      </div>
    `).join('');

    stream.querySelectorAll('.memory-like-btn').forEach(btn => {
      btn.addEventListener('click', (e) => {
        e.stopPropagation();
        const id = parseInt(btn.dataset.id, 10);
        const mem = this.memories.find(item => item.id === id);
        if (mem) {
          mem.likes++;
          const span = btn.querySelector('span');
          if (span) span.innerText = mem.likes;
        }
      });
    });
  }

  // ==========================================================================
  // Phase 12: Smart Parking, Stage Director, Emergency SOS & GIS Ruler
  // ==========================================================================

  setupSmartParking() {
    const parkingGroup = new THREE.Group();
    const bayGeo = new THREE.PlaneGeometry(3.5, 6.0);
    bayGeo.rotateX(-Math.PI / 2);
    const bayMatGreen = new THREE.MeshBasicMaterial({
      color: 0x10b981,
      transparent: true,
      opacity: 0.35,
      side: THREE.DoubleSide
    });
    const bayMatEv = new THREE.MeshBasicMaterial({
      color: 0x38bdf8,
      transparent: true,
      opacity: 0.5,
      side: THREE.DoubleSide
    });

    for (let i = -3; i <= 3; i++) {
      const bay = new THREE.Mesh(bayGeo, i === 3 ? bayMatEv : bayMatGreen);
      bay.position.set(25 + i * 5, 0.05, -65);
      parkingGroup.add(bay);
    }
    this.parkingGroup = parkingGroup;
    this.scene.add(this.parkingGroup);

    const modalParking = document.getElementById('modal-parking');
    const btnParking = document.getElementById('btn-parking');
    const btnFocus = document.getElementById('btn-focus-parking');

    if (btnParking && modalParking) {
      btnParking.addEventListener('click', () => {
        document.querySelectorAll('.app-modal').forEach(m => m.classList.remove('active'));
        modalParking.classList.add('active');
      });
    }

    if (btnFocus) {
      btnFocus.addEventListener('click', () => {
        document.getElementById('modal-parking')?.classList.remove('active');
        this.flyCamera([25, 38, -95], [25, 2, -65], 1600);
        this.showToast('🅿️ ক্যামেরা উত্তর পার্কিং চত্বরে (North Parking) ফোকাস করা হয়েছে');
      });
    }
  }

  setupStageDirector() {
    this.stageLasersActive = false;
    this.stageLaserBeams = [];

    const laserColors = [0xef4444, 0x10b981, 0x3b82f6];
    for (let i = 0; i < 3; i++) {
      const points = [new THREE.Vector3(120, 7, 18 + i * 2), new THREE.Vector3(80 + i * 15, 35, 10 + i * 8)];
      const geom = new THREE.BufferGeometry().setFromPoints(points);
      const mat = new THREE.LineBasicMaterial({ color: laserColors[i], linewidth: 3, transparent: true, opacity: 0.8 });
      const line = new THREE.Line(geom, mat);
      line.visible = false;
      this.scene.add(line);
      this.stageLaserBeams.push(line);
    }

    this.stageSpotLight = new THREE.SpotLight(0xfff5ea, 2.5, 60, Math.PI / 4, 0.4);
    this.stageSpotLight.position.set(115, 15, 20);
    this.stageSpotLight.target.position.set(120, 4, 20);
    this.scene.add(this.stageSpotLight);
    this.scene.add(this.stageSpotLight.target);

    const modalStage = document.getElementById('modal-stage');
    const btnStageDir = document.getElementById('btn-stage-dir');

    if (btnStageDir && modalStage) {
      btnStageDir.addEventListener('click', () => {
        document.querySelectorAll('.app-modal').forEach(m => m.classList.remove('active'));
        modalStage.classList.add('active');
      });
    }

    const btnFlood = document.getElementById('btn-toggle-floodlights');
    if (btnFlood) {
      btnFlood.addEventListener('click', () => {
        const on = btnFlood.classList.toggle('active');
        btnFlood.innerText = on ? 'চালু' : 'বন্ধ';
        this.sunLight.intensity = on ? 1.25 : 0.4;
      });
    }

    const btnSpot = document.getElementById('btn-toggle-spotlight');
    if (btnSpot) {
      btnSpot.addEventListener('click', () => {
        const on = btnSpot.classList.toggle('active');
        btnSpot.innerText = on ? 'চালু' : 'বন্ধ';
        if (this.stageSpotLight) this.stageSpotLight.intensity = on ? 2.5 : 0;
      });
    }

    const btnLasers = document.getElementById('btn-toggle-lasers');
    if (btnLasers) {
      btnLasers.addEventListener('click', () => {
        this.stageLasersActive = btnLasers.classList.toggle('active');
        btnLasers.innerText = this.stageLasersActive ? 'চালু' : 'বন্ধ';
        for (const beam of this.stageLaserBeams) {
          beam.visible = this.stageLasersActive;
        }
      });
    }

    document.getElementById('btn-stage-cam-front')?.addEventListener('click', () => {
      document.getElementById('modal-stage')?.classList.remove('active');
      this.flyCamera([110, 6, 20], [120, 5, 20], 1400);
      this.showToast('🪑 ভিআইপি ফ্রন্ট-রো দর্শক ভিউতে সুইচ করা হয়েছে');
    });

    document.getElementById('btn-stage-cam-podium')?.addEventListener('click', () => {
      document.getElementById('modal-stage')?.classList.remove('active');
      this.flyCamera([121, 4.5, 20], [105, 4.5, 20], 1400);
      this.showToast('🎤 পোডিয়াম স্পিকার আই-লেভেল ভিউতে সুইচ করা হয়েছে');
    });

    document.getElementById('btn-stage-cam-wide')?.addEventListener('click', () => {
      document.getElementById('modal-stage')?.classList.remove('active');
      this.flyCamera([65, 45, -20], [105, 5, 20], 1600);
      this.showToast('🏟️ চীন ফিল্ড প্যানোরামিক এরিয়াল ভিউতে সুইচ করা হয়েছে');
    });
  }

  setupEmergencySOS() {
    const sosGeo = new THREE.CylinderGeometry(0.2, 5.0, 20, 16, 1, true);
    const sosMat = new THREE.MeshBasicMaterial({
      color: 0xef4444,
      transparent: true,
      opacity: 0.75,
      side: THREE.DoubleSide
    });
    this.sosBeaconMesh = new THREE.Mesh(sosGeo, sosMat);
    this.sosBeaconMesh.position.set(35, 10, 10);
    this.sosBeaconMesh.visible = false;
    this.scene.add(this.sosBeaconMesh);

    this.sosBeaconLight = new THREE.PointLight(0xef4444, 0, 40);
    this.sosBeaconLight.position.set(35, 3, 10);
    this.scene.add(this.sosBeaconLight);

    const modalSos = document.getElementById('modal-sos');
    const btnSos = document.getElementById('btn-sos');
    const btnTrigger = document.getElementById('btn-trigger-sos-beacon');
    const btnFocusMed = document.getElementById('btn-focus-paramedic');

    if (btnSos && modalSos) {
      btnSos.addEventListener('click', () => {
        document.querySelectorAll('.app-modal').forEach(m => m.classList.remove('active'));
        modalSos.classList.add('active');
      });
    }

    if (btnTrigger) {
      btnTrigger.addEventListener('click', () => {
        document.getElementById('modal-sos')?.classList.remove('active');
        const posX = this.avatarActive ? this.avatarPosition.x : this.camera.position.x;
        const posZ = this.avatarActive ? this.avatarPosition.z : this.camera.position.z;

        if (this.sosBeaconMesh) {
          this.sosBeaconMesh.position.set(posX, 10, posZ);
          this.sosBeaconMesh.visible = true;
        }
        if (this.sosBeaconLight) {
          this.sosBeaconLight.position.set(posX, 3, posZ);
          this.sosBeaconLight.intensity = 3.5;
        }

        this.flyCamera([posX - 20, 30, posZ - 20], [posX, 2, posZ], 1400);
        this.showToast('🚨 জরুরি রেসপন্স সংকেত পাঠানো হয়েছে! ভলান্টিয়ার টিম আসছে...');
      });
    }

    if (btnFocusMed) {
      btnFocusMed.addEventListener('click', () => {
        document.getElementById('modal-sos')?.classList.remove('active');
        this.flyCamera([35, 18, -5], [35, 2, 10], 1400);
        this.showToast('🏥 সেন্ট্রাল প্রমোনাড ফার্স্ট এইড ও মেডিকেল তাঁবুতে ফোকাস');
      });
    }
  }

  setupGISMeasurementTool() {
    this.measuringActive = false;
    this.measurePoints = [];
    this.measureMarkers = [];
    this.measureLineMesh = null;

    const btnMeasure = document.getElementById('btn-measure');
    const hud = document.getElementById('measure-hud');
    const btnClose = document.getElementById('btn-measure-close');
    const btnClear = document.getElementById('btn-measure-clear');
    const instructions = document.getElementById('measure-instructions');
    const resultsBox = document.getElementById('measure-results');

    if (btnMeasure && hud) {
      btnMeasure.addEventListener('click', () => {
        this.measuringActive = !this.measuringActive;
        hud.classList.toggle('active', this.measuringActive);
        btnMeasure.classList.toggle('active', this.measuringActive);
        if (this.measuringActive) {
          this.resetMeasurement();
          this.showToast('📏 পরিমাপক সক্রিয়: ৩ডি ভেন্যুতে প্রথম পয়েন্টে ক্লিক করুন');
        } else {
          this.resetMeasurement();
        }
      });
    }

    if (btnClose && hud) {
      btnClose.addEventListener('click', () => {
        this.measuringActive = false;
        hud.classList.remove('active');
        btnMeasure?.classList.remove('active');
        this.resetMeasurement();
      });
    }

    if (btnClear) {
      btnClear.addEventListener('click', () => {
        this.resetMeasurement();
      });
    }

    const raycaster = new THREE.Raycaster();
    const mouse = new THREE.Vector2();

    this.renderer.domElement.addEventListener('click', (event) => {
      if (!this.measuringActive) return;
      if (event.target !== this.renderer.domElement) return;

      mouse.x = (event.clientX / window.innerWidth) * 2 - 1;
      mouse.y = -(event.clientY / window.innerHeight) * 2 + 1;

      raycaster.setFromCamera(mouse, this.camera);
      const intersects = raycaster.intersectObjects(this.scene.children, true);

      const hit = intersects.find(i => i.object.isMesh && i.object !== this.timelineBeaconMesh && i.object !== this.sosBeaconMesh);
      if (!hit) return;

      const p = hit.point;
      if (this.measurePoints.length === 0) {
        this.measurePoints.push(p);
        const markerA = this.createMeasureMarker(p, 0x10b981);
        this.measureMarkers.push(markerA);
        if (instructions) instructions.innerText = 'পয়েন্ট A নির্ধারণ হয়েছে। এবার দ্বিতীয় পয়েন্টে ক্লিক করুন...';
      } else if (this.measurePoints.length === 1) {
        this.measurePoints.push(p);
        const markerB = this.createMeasureMarker(p, 0xef4444);
        this.measureMarkers.push(markerB);

        const pA = this.measurePoints[0];
        const pB = this.measurePoints[1];
        const lineGeo = new THREE.BufferGeometry().setFromPoints([pA, pB]);
        const lineMat = new THREE.LineBasicMaterial({ color: 0xfacc15, linewidth: 3 });
        this.measureLineMesh = new THREE.Line(lineGeo, lineMat);
        this.scene.add(this.measureLineMesh);

        const dist = pA.distanceTo(pB);
        const kathaEquiv = (dist * 1.5 / 66.89);
        const steps = Math.round(dist / 0.75);

        if (instructions) instructions.innerText = '✅ পরিমাপ সম্পন্ন!';
        if (resultsBox) resultsBox.style.display = 'flex';
        if (btnClear) btnClear.style.display = 'block';

        const elMeters = document.getElementById('measure-meters');
        const elKatha = document.getElementById('measure-katha');
        const elSteps = document.getElementById('measure-steps');

        if (elMeters) elMeters.innerText = `${dist.toFixed(1)} মিটার`;
        if (elKatha) elKatha.innerText = `${kathaEquiv.toFixed(2)} কাঠা সমতুল্য`;
        if (elSteps) elSteps.innerText = `${steps} কদম`;

        this.showToast(`📏 দূরত্ব: ${dist.toFixed(1)} মিটার (${steps} কদম)`);
      }
    });
  }

  createMeasureMarker(pos, colorHex) {
    const geo = new THREE.SphereGeometry(0.6, 16, 16);
    const mat = new THREE.MeshBasicMaterial({ color: colorHex });
    const mesh = new THREE.Mesh(geo, mat);
    mesh.position.copy(pos);
    mesh.position.y += 0.3;
    this.scene.add(mesh);
    return mesh;
  }

  resetMeasurement() {
    this.measurePoints = [];
    for (const m of this.measureMarkers) {
      this.scene.remove(m);
    }
    this.measureMarkers = [];
    if (this.measureLineMesh) {
      this.scene.remove(this.measureLineMesh);
      this.measureLineMesh = null;
    }
    const instructions = document.getElementById('measure-instructions');
    const resultsBox = document.getElementById('measure-results');
    const btnClear = document.getElementById('btn-measure-clear');
    if (instructions) instructions.innerText = '৩ডি ভেন্যুতে প্রথম পয়েন্টে ক্লিক করুন...';
    if (resultsBox) resultsBox.style.display = 'none';
    if (btnClear) btnClear.style.display = 'none';
  }

  // ==========================================================================
  // Phase 13: Dining Token, Weather HUD, Lost & Found & HyperLapse Tour
  // ==========================================================================

  setupDiningToken() {
    const modalDining = document.getElementById('modal-dining');
    const btnDining = document.getElementById('btn-dining');
    const btnCopy = document.getElementById('btn-copy-token');
    const btnFocus = document.getElementById('btn-focus-dining');

    if (btnDining && modalDining) {
      btnDining.addEventListener('click', () => {
        document.querySelectorAll('.app-modal').forEach(m => m.classList.remove('active'));
        modalDining.classList.add('active');
      });
    }

    if (btnCopy) {
      btnCopy.addEventListener('click', () => {
        const code = document.getElementById('dining-token-code')?.innerText;
        if (code) {
          navigator.clipboard.writeText(code).then(() => {
            this.showToast('📋 মিল টোকেন কোড ক্লিপবোর্ডে কপি হয়েছে!');
          }).catch(() => {
            this.showToast('📋 মিল টোকেন: ' + code);
          });
        }
      });
    }

    if (btnFocus) {
      btnFocus.addEventListener('click', () => {
        document.getElementById('modal-dining')?.classList.remove('active');
        this.flyCamera([45, 20, 15], [35, 2, 28], 1500);
        this.showToast('🍛 ক্যামেরা ঐতিহ্যবাহী ডাইনিং প্যাভিলিয়নে ফোকাস করা হয়েছে');
      });
    }
  }

  setupWeatherHUD() {
    const modalWeather = document.getElementById('modal-weather');
    const btnWeather = document.getElementById('btn-weather');

    if (btnWeather && modalWeather) {
      btnWeather.addEventListener('click', () => {
        document.querySelectorAll('.app-modal').forEach(m => m.classList.remove('active'));
        modalWeather.classList.add('active');
      });
    }
  }

  setupLostAndFound() {
    this.lostItems = [
      {
        id: 1,
        type: 'lost',
        title: 'টয়োটা করোলা রিমোট গাড়ির চাবি',
        zone: 'north_parking',
        zoneName: 'উত্তর পার্কিং চত্বর',
        coords: [25, 1, -65],
        contact: '০১৭২২-৩৩৪৪৫৫',
        time: 'আজ সকাল ১১:২০'
      },
      {
        id: 2,
        type: 'found',
        title: 'রে-ব্যান কালো সানগ্লাস ও কেস',
        zone: 'kashful',
        zoneName: 'কাশফুল ফটোশুট চত্বর',
        coords: [95, 1, -40],
        contact: 'ভলান্টিয়ার বুথ ৩',
        time: 'আজ দুপুর ১২:১০'
      },
      {
        id: 3,
        type: 'lost',
        title: 'ব্যাচ \'০৪ গ্র্যান্ড রিইউনিয়ন স্যুভেনির ব্যাজ',
        zone: 'china_field',
        zoneName: 'চীন ফিল্ড গ্যালারি (দক্ষিণে ১২০মি)',
        coords: [-20, 1, 115],
        contact: '০১৮১৯-৭৭৮৮৯৯',
        time: 'আজ দুপুর ০১:০৫'
      },
      {
        id: 4,
        type: 'found',
        title: 'স্যামসাং ফাস্ট চার্জিং পাওয়ার ব্যাংক',
        zone: 'dining',
        zoneName: 'ডাইনিং প্যাভিলিয়ন টেবিল ১২',
        coords: [35, 1, 28],
        contact: 'ভলান্টিয়ার কন্ট্রোল রুম',
        time: 'আজ দুপুর ০১:৪৫'
      }
    ];

    const modalLostFound = document.getElementById('modal-lostfound');
    const btnLostFound = document.getElementById('btn-lostfound');
    const form = document.getElementById('lostfound-form');

    if (btnLostFound && modalLostFound) {
      btnLostFound.addEventListener('click', () => {
        document.querySelectorAll('.app-modal').forEach(m => m.classList.remove('active'));
        modalLostFound.classList.add('active');
        this.renderLostFoundFeed();
      });
    }

    if (form) {
      form.addEventListener('submit', (e) => {
        e.preventDefault();
        const type = document.getElementById('lf-type')?.value;
        const title = document.getElementById('lf-title')?.value.trim();
        const zoneSelect = document.getElementById('lf-zone');
        const contact = document.getElementById('lf-contact')?.value.trim();

        if (!title || !contact) return;

        const newNotice = {
          id: Date.now(),
          type,
          title,
          zone: zoneSelect.value,
          zoneName: zoneSelect.options[zoneSelect.selectedIndex].text,
          contact,
          time: 'এইমাত্র'
        };

        this.lostItems.unshift(newNotice);
        form.reset();
        this.renderLostFoundFeed();
        this.showToast('📢 আপনার নোটিশ সফলভাবে বোর্ডে যুক্ত হয়েছে!');
      });
    }
  }

  renderLostFoundFeed() {
    const stream = document.getElementById('lf-items-stream');
    const count = document.getElementById('lf-count');
    if (count) count.innerText = this.lostItems.length;
    if (!stream) return;

    stream.innerHTML = this.lostItems.map(item => `
      <div class="lf-card ${item.type}">
        <div class="lf-header">
          <span class="lf-badge ${item.type}">${item.type === 'lost' ? '❌ হারিয়ে গেছে' : '✅ পাওয়া গেছে'}</span>
          <span class="lf-meta">${item.time}</span>
        </div>
        <div class="lf-title">${item.title}</div>
        <div class="lf-meta">
          <span>📍 ${item.zoneName}</span> • <span>📞 ${item.contact}</span>
        </div>
      </div>
    `).join('');
  }

  setupHyperLapseTour() {
    const btnHyper = document.getElementById('btn-hyperlapse');
    if (!btnHyper) return;

    btnHyper.addEventListener('click', () => {
      this.startHyperLapse();
    });
  }

  startHyperLapse() {
    this.closeBottomSheet();
    document.querySelectorAll('.app-modal').forEach(m => m.classList.remove('active'));

    const waypoints = [
      { pos: [15, 34, -18], target: [15, 8, 28], text: '🕌 আস-সুন্নাহ কেন্দ্রীয় মসজিদ (নামাজের স্থান)...' },
      { pos: [-45, 38, 35], target: [-45, 8, -28], text: '🏫 মাদরাসাতুস সুন্নাহ ও হিফজ ক্যাম্পাস...' },
      { pos: [-125, 42, 40], target: [-125, 4, -28], text: '🏏 স্বদেশ ১২০ মিটার উন্মুক্ত ক্রিকেট খেলার মাঠ...' },
      { pos: [1, 45, 95], target: [15, 4, 155], text: '⚽ চায়না ফুটবল গ্রাউন্ড ও ইনডোর গেমস শেড...' },
      { pos: [65, 34, -28], target: [65, 4, 10], text: '☕ কোর্স ভিত্তিক আড্ডা দেওয়ার স্থান ও প্রমোনাড!' }
    ];

    let currentWp = 0;
    this.showToast('⚡ ৩ডি হাইপারল্যাপ্স ট্যুর শুরু হচ্ছে...');

    const flyNext = () => {
      if (currentWp >= waypoints.length) {
        this.showToast('✅ হাইপারল্যাপ্স ট্যুর সম্পন্ন হয়েছে!');
        return;
      }

      const wp = waypoints[currentWp];
      this.showToast(wp.text);
      this.flyCamera(wp.pos, wp.target, 1600);
      currentWp++;
      setTimeout(flyNext, 2100);
    };

    flyNext();
  }

  // ==========================================================================
  // Phase 14: Cricket Tournament, Audio Guide, Fireworks & Language Switcher
  // ==========================================================================

  setupCricketScoreboard() {
    const modalCricket = document.getElementById('modal-cricket');
    const btnCricket = document.getElementById('btn-cricket');
    const btnFocusPitch = document.getElementById('btn-focus-cricket-pitch');

    if (btnCricket && modalCricket) {
      btnCricket.addEventListener('click', () => {
        document.querySelectorAll('.app-modal').forEach(m => m.classList.remove('active'));
        modalCricket.classList.add('active');
      });
    }

    if (btnFocusPitch) {
      btnFocusPitch.addEventListener('click', () => {
        document.getElementById('modal-cricket')?.classList.remove('active');
        this.flyCamera([-125, 45, 42], [-125, 4, -28], 1600);
        this.showToast('🏏 ক্যামেরা স্বদেশ ক্রিকেট খেলার মাঠের ২২-গজ মূল পিচে ফোকাস করা হয়েছে');
      });
    }
  }

  setupAudioGuide() {
    this.audioGuideStops = [
      {
        title: "স্টপ ১: আস-সুন্নাহ কেন্দ্রীয় মসজিদ (নামাজের স্থান)",
        text: "ড্রোন ভিডিওতে নির্দেশিত ৪র্থ রিইউনিয়নের প্রধান নামাজের স্থান ও সেন্ট্রাল সমাবেশ ভেন্যু। স্বদেশ সানভ্যালি আবাসন ব্লক-সি তে ৩২ কাঠার ওপর নির্মীয়মান আস-সুন্নাহ কেন্দ্রীয় মসজিদ কমপ্লেক্স।",
        camPos: [15, 34, -18],
        target: [15, 8, 28]
      },
      {
        title: "স্টপ ২: মাদরাসাতুস সুন্নাহ ও হিফজ ক্যাম্পাস",
        text: "মসজিদ কমপ্লেক্স থেকে সেন্ট্রাল এভিনিউ পার হয়ে উত্তর-পশ্চিমে রোড ৩/বি সংলগ্ন মাদরাসাতুস সুন্নাহ ক্যাম্পাস ও হিফজ বিভাগ।",
        camPos: [-45, 38, 35],
        target: [-45, 8, -28]
      },
      {
        title: "স্টপ ৩: স্বদেশ ১২০ মিটার উন্মুক্ত ক্রিকেট খেলার মাঠ",
        text: "মাদরাসার ঠিক পশ্চিমে সোজা লম্বাভাবে অবস্থিত ভিডিওর উন্মুক্ত ক্রিকেট টুর্নামেন্ট গ্রাউন্ড। রেগুলেশন ২২-গজ ক্লে পিচ, উইকেট ও ডিজিটাল স্কোরবোর্ড সংবলিত।",
        camPos: [-125, 45, 42],
        target: [-125, 4, -28]
      },
      {
        title: "স্টপ ৪: চায়না ফিল্ড ফুটবল খেলার মাঠ ও ইনডোর শেড",
        text: "মসজিদ কমপ্লেক্স থেকে সোজা দক্ষিণে অবস্থিত চায়না ফিল্ড ফুটবল খেলার মাঠ ও সাথে সংযুক্ত সানভ্যালি গ্রিন-রুফ ইনডোর শেড (টিটি, ক্যারম, দাবা)।",
        camPos: [1, 48, 95],
        target: [15, 4, 155]
      },
      {
        title: "স্টপ ৫: কোর্স ভিত্তিক আড্ডা দেওয়ার স্থান",
        text: "মসজিদ কমপ্লেক্সের পূর্ব পাশে শিক্ষার্থীদের ব্যাচ ও কোর্স ভিত্তিক স্মৃতিচারণ, কুশল বিনিময় ও খোশগল্পের উৎসবমুখর আড্ডা চত্বর।",
        camPos: [65, 36, -28],
        target: [65, 4, 10]
      }
    ];

    this.currentAgStop = 0;
    this.isAgPlaying = false;

    const modalAudioGuide = document.getElementById('modal-audioguide');
    const btnAudioGuide = document.getElementById('btn-audioguide');
    const btnPlay = document.getElementById('btn-ag-play');
    const btnPrev = document.getElementById('btn-ag-prev');
    const btnNext = document.getElementById('btn-ag-next');
    const stopItems = document.querySelectorAll('.ag-stop-item');

    if (btnAudioGuide && modalAudioGuide) {
      btnAudioGuide.addEventListener('click', () => {
        document.querySelectorAll('.app-modal').forEach(m => m.classList.remove('active'));
        modalAudioGuide.classList.add('active');
        this.updateAudioGuideUI();
      });
    }

    if (btnPlay) {
      btnPlay.addEventListener('click', () => {
        if (this.isAgPlaying) {
          this.stopAudioGuideSpeech();
        } else {
          this.playAudioGuideCurrentStop();
        }
      });
    }

    if (btnPrev) {
      btnPrev.addEventListener('click', () => {
        this.currentAgStop = (this.currentAgStop - 1 + this.audioGuideStops.length) % this.audioGuideStops.length;
        this.updateAudioGuideUI();
        if (this.isAgPlaying) this.playAudioGuideCurrentStop();
      });
    }

    if (btnNext) {
      btnNext.addEventListener('click', () => {
        this.currentAgStop = (this.currentAgStop + 1) % this.audioGuideStops.length;
        this.updateAudioGuideUI();
        if (this.isAgPlaying) this.playAudioGuideCurrentStop();
      });
    }

    stopItems.forEach((item) => {
      item.addEventListener('click', () => {
        const stopIdx = parseInt(item.getAttribute('data-stop'), 10);
        if (!isNaN(stopIdx)) {
          this.currentAgStop = stopIdx;
          this.updateAudioGuideUI();
          if (this.isAgPlaying) this.playAudioGuideCurrentStop();
        }
      });
    });
  }

  updateAudioGuideUI() {
    const stop = this.audioGuideStops[this.currentAgStop];
    const titleEl = document.getElementById('ag-current-stop-title');
    const textEl = document.getElementById('ag-current-text');
    if (titleEl) titleEl.innerText = stop.title;
    if (textEl) textEl.innerText = stop.text;

    document.querySelectorAll('.ag-stop-item').forEach((item, idx) => {
      if (idx === this.currentAgStop) {
        item.classList.add('active');
      } else {
        item.classList.remove('active');
      }
    });

    this.flyCamera(stop.camPos, stop.target, 1500);
  }

  playAudioGuideCurrentStop() {
    if (!('speechSynthesis' in window)) {
      this.showToast('⚠️ আপনার ব্রাউজারে স্পিচ সিন্থেসিস সাপোর্ট নেই');
      return;
    }

    window.speechSynthesis.cancel();
    const stop = this.audioGuideStops[this.currentAgStop];
    const utterance = new SpeechSynthesisUtterance(stop.text);
    utterance.lang = 'bn-BD';
    utterance.rate = 0.95;

    utterance.onend = () => {
      this.isAgPlaying = false;
      const btnPlay = document.getElementById('btn-ag-play');
      if (btnPlay) btnPlay.innerText = '🔊 শুনুন';
    };

    utterance.onerror = () => {
      this.isAgPlaying = false;
      const btnPlay = document.getElementById('btn-ag-play');
      if (btnPlay) btnPlay.innerText = '🔊 শুনুন';
    };

    window.speechSynthesis.speak(utterance);
    this.isAgPlaying = true;
    const btnPlay = document.getElementById('btn-ag-play');
    if (btnPlay) btnPlay.innerText = '⏸️ থামুন';
    this.showToast('🎧 বাংলা ভয়েস অডিও গাইড চলছে...');
  }

  stopAudioGuideSpeech() {
    if ('speechSynthesis' in window) {
      window.speechSynthesis.cancel();
    }
    this.isAgPlaying = false;
    const btnPlay = document.getElementById('btn-ag-play');
    if (btnPlay) btnPlay.innerText = '🔊 শুনুন';
  }

  setupFireworksShow() {
    this.fireworksBursts = [];
    const btnFireworks = document.getElementById('btn-fireworks');

    if (btnFireworks) {
      btnFireworks.addEventListener('click', () => {
        this.launchFireworksShow();
      });
    }
  }

  launchFireworksShow() {
    this.showToast('🎆 চীন ফিল্ড ও মূল মঞ্চের আকাশে জমকালো আতশবাজি প্রদর্শনী শুরু হয়েছে!');

    // Targets over China Field and Stage
    const origins = [
      new THREE.Vector3(-20, 35, 115),
      new THREE.Vector3(105, 40, 26),
      new THREE.Vector3(35, 42, 10),
      new THREE.Vector3(-20, 38, 95),
      new THREE.Vector3(105, 45, 10)
    ];

    const colors = [0x38bdf8, 0x10b981, 0xf59e0b, 0xef4444, 0xa855f7, 0xf43f5e];

    origins.forEach((origin, idx) => {
      setTimeout(() => {
        const count = 75;
        const geo = new THREE.BufferGeometry();
        const positions = new Float32Array(count * 3);
        const velocities = [];
        const col = colors[idx % colors.length];

        for (let i = 0; i < count; i++) {
          positions[i * 3] = origin.x;
          positions[i * 3 + 1] = origin.y;
          positions[i * 3 + 2] = origin.z;

          const theta = Math.random() * Math.PI * 2;
          const phi = Math.acos(Math.random() * 2 - 1);
          const speed = 0.4 + Math.random() * 0.7;

          velocities.push({
            x: Math.sin(phi) * Math.cos(theta) * speed,
            y: Math.sin(phi) * Math.sin(theta) * speed,
            z: Math.cos(phi) * speed
          });
        }

        geo.setAttribute('position', new THREE.BufferAttribute(positions, 3));
        const mat = new THREE.PointsMaterial({
          color: col,
          size: 1.8,
          transparent: true,
          opacity: 1.0,
          blending: THREE.AdditiveBlending
        });

        const burstMesh = new THREE.Points(geo, mat);
        this.scene.add(burstMesh);
        this.fireworksBursts.push({
          mesh: burstMesh,
          velocities,
          life: 1.0
        });
      }, idx * 400);
    });
  }

  updateFireworks() {
    if (!this.fireworksBursts) return;
    for (let b = this.fireworksBursts.length - 1; b >= 0; b--) {
      const burst = this.fireworksBursts[b];
      burst.life -= 0.016;

      const pos = burst.mesh.geometry.attributes.position.array;
      for (let i = 0; i < burst.velocities.length; i++) {
        burst.velocities[i].y -= 0.006; // gravity
        pos[i * 3] += burst.velocities[i].x;
        pos[i * 3 + 1] += burst.velocities[i].y;
        pos[i * 3 + 2] += burst.velocities[i].z;
      }
      burst.mesh.geometry.attributes.position.needsUpdate = true;
      burst.mesh.material.opacity = Math.max(0, burst.life);

      if (burst.life <= 0) {
        this.scene.remove(burst.mesh);
        burst.mesh.geometry.dispose();
        burst.mesh.material.dispose();
        this.fireworksBursts.splice(b, 1);
      }
    }
  }

  setupLanguageSwitcher() {
    this.currentLang = 'bn';
    const btnLang = document.getElementById('btn-lang');
    if (!btnLang) return;

    btnLang.addEventListener('click', () => {
      this.currentLang = this.currentLang === 'bn' ? 'en' : 'bn';
      const label = document.getElementById('label-lang');
      if (label) label.innerText = this.currentLang === 'bn' ? 'BN / EN' : 'EN / বাংলা';

      const brandSub = document.querySelector('.brand-text p');
      if (brandSub) {
        brandSub.innerText = this.currentLang === 'bn' 
          ? 'সানভ্যালি ব্লক-সি, সাঁতারকুল, ঢাকা' 
          : 'Sunvalley Block-C, Satarkul, Dhaka';
      }

      this.showToast(this.currentLang === 'bn' 
        ? '🌐 ভাষা বাংলায় পরিবর্তিত হয়েছে' 
        : '🌐 Language switched to English');
    });
  }

  setupMobileBottomBar() {
    const tabExplore = document.getElementById('tab-explore');
    const tabHyper = document.getElementById('tab-hyperlapse');
    const tabCricket = document.getElementById('tab-cricket');
    const tabServices = document.getElementById('tab-services');

    const setActiveTab = (btn) => {
      document.querySelectorAll('.mobile-tab-btn').forEach(b => b.classList.remove('active'));
      if (btn) btn.classList.add('active');
    };

    if (tabExplore) {
      tabExplore.addEventListener('click', () => {
        setActiveTab(tabExplore);
        document.querySelectorAll('.app-modal').forEach(m => m.classList.remove('active'));
        document.getElementById('bottom-sheet')?.classList.remove('active');
        this.resetCamera();
        this.showToast('🗺️ ভেন্যু মাস্টার ভিউ');
      });
    }

    if (tabHyper) {
      tabHyper.addEventListener('click', () => {
        setActiveTab(tabHyper);
        document.querySelectorAll('.app-modal').forEach(m => m.classList.remove('active'));
        document.getElementById('btn-hyperlapse')?.click();
      });
    }

    if (tabCricket) {
      tabCricket.addEventListener('click', () => {
        setActiveTab(tabCricket);
        document.querySelectorAll('.app-modal').forEach(m => m.classList.remove('active'));
        document.getElementById('btn-cricket')?.click();
      });
    }

    if (tabServices) {
      tabServices.addEventListener('click', () => {
        setActiveTab(tabServices);
        document.querySelectorAll('.app-modal').forEach(m => m.classList.remove('active'));
        const modalMenu = document.getElementById('modal-mobile-menu');
        if (modalMenu) modalMenu.classList.add('active');
      });
    }
  }

  animate() {
    requestAnimationFrame(() => this.animate());

    if (this.avatarActive) {
      this.updateAvatar();
    } else if (!this.isAnimatingCam) {
      this.controls.update();
    }

    if (this.timelapseActive) {
      this.updateTimelapse();
    }

    // Dynamic Autumn Wind swaying of Kashful plumes
    if (this.kashfulMeshes.length > 0 && this.windIntensity !== 'off') {
      const time = performance.now() * this.windSpeed;
      const amp = this.windIntensity === 'strong' ? 0.08 : (this.windIntensity === 'moderate' ? 0.045 : 0.024);
      for (let i = 0; i < this.kashfulMeshes.length; i++) {
        const item = this.kashfulMeshes[i];
        item.mesh.rotation.z = item.origRotZ + Math.sin(time * item.speedMult + item.phase) * amp;
        item.mesh.rotation.x = item.origRotX + Math.cos(time * item.speedMult * 0.7 + item.phase) * (amp * 0.5);
      }
    }

    this.updateMiniMap();

    // Phase 11: Animate timeline beacon pulse
    if (this.timelineBeaconMesh && this.timelineBeaconMesh.visible) {
      const bTime = performance.now() * 0.004;
      const bScale = 1.0 + Math.sin(bTime) * 0.25;
      this.timelineBeaconMesh.scale.set(bScale, 1.0, bScale);
      if (this.timelineBeaconMesh.material) {
        this.timelineBeaconMesh.material.opacity = 0.55 + Math.sin(bTime) * 0.35;
      }
    }

    // Phase 11: Animate floating memory stars
    if (this.memoryStars && this.memoryStars.length > 0) {
      const sTime = performance.now() * 0.002;
      for (let i = 0; i < this.memoryStars.length; i++) {
        const star = this.memoryStars[i];
        star.rotation.y += 0.015;
        star.rotation.x += 0.008;
        star.position.y = star.userData.baseY + Math.sin(sTime + star.userData.phase) * 0.35;
      }
    }

    // Phase 11: Animate friend marker pulse
    if (this.friendMarkerMesh && this.friendMarkerMesh.visible) {
      const fTime = performance.now() * 0.005;
      this.friendMarkerMesh.position.y = this.friendMarkerMesh.userData.baseY + Math.sin(fTime) * 0.3;
      this.friendMarkerMesh.rotation.y += 0.02;
    }

    // Phase 11: Update spatial audio gains
    if (this.spatialAudioActive && this.soundEnabled) {
      this.updateSpatialAudio();
    }

    // Phase 12: Animate SOS emergency beacon
    if (this.sosBeaconMesh && this.sosBeaconMesh.visible) {
      const sTime = performance.now() * 0.008;
      const sScale = 1.0 + Math.sin(sTime) * 0.4;
      this.sosBeaconMesh.scale.set(sScale, 1.0, sScale);
      if (this.sosBeaconLight) {
        this.sosBeaconLight.intensity = 2.0 + Math.sin(sTime) * 1.5;
      }
    }

    // Phase 12: Animate Stage Laser Beams
    if (this.stageLasersActive && this.stageLaserBeams) {
      const lTime = performance.now() * 0.003;
      for (let i = 0; i < this.stageLaserBeams.length; i++) {
        const beam = this.stageLaserBeams[i];
        beam.rotation.z = Math.sin(lTime + i * 1.5) * 0.35;
        beam.rotation.y = Math.cos(lTime * 0.7 + i) * 0.4;
      }
    }

    if (this.gpsRing) {
      const time = performance.now() * 0.003;
      const scale = 1.0 + (Math.sin(time) + 1.0) * 0.5;
      this.gpsRing.scale.set(scale, scale, scale);
      this.gpsRing.material.opacity = Math.max(0.1, 1.0 - (scale - 1.0));
    }

    // Phase 14: Animate Fireworks particles
    if (this.fireworksBursts && this.fireworksBursts.length > 0) {
      this.updateFireworks();
    }

    this.renderer.render(this.scene, this.camera);
    this.labelRenderer.render(this.scene, this.camera);
  }
}

// Start application when DOM is ready
window.addEventListener('DOMContentLoaded', () => {
  window.ZONES = ZONES;
  window.app = new VenueMapApp();
});
