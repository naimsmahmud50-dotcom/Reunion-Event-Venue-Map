# Feature Specification: Sunvalley Grand Reunion 2026 Interactive 3D Digital Twin & Full-Day Event Guide

**Feature Directory:** `specs/001-reunion-venue-3d-map/`  
**Governing Methodology:** Spec-Driven Development (GitHub Spec Kit)  
**Geographic Ground Truth Anchor:** `23.790820° N, 90.441000° E` (Sunvalley Abashon, Block-C, Satarkul, Badda, Dhaka - 1212)  
**Scale Constraint:** 1 WebGL / Blender Unit = Exactly 1.0 Real-World Meter (1:1 Geodesic Accuracy)

---

## 1. Official Event Schedule (Master Specification)

Source Document: **রিইউনিয়ন (অফিসিয়াল সময় ও কর্মসূচি পরিকল্পনা)**

| স্লট ক্রম | সময় (BST) | সময় (মিনিট) | কার্যক্রম | ভেন্যু / ৩ডি জোন | স্ট্যাটাস / স্পেশাল ট্যাগ |
|:---:|:---:|:---:|:---|:---|:---:|
| **S01** | **সকাল ৭:৪৫** | 465 min | **রিপোর্টিং ও আগমন** | সেন্ট্রাল গেট ও এভিনিউ প্রমোনাড (`[35, 1, 0]`) | রেজিস্ট্রেশন কিট ও ব্যাজ বিতরণ |
| **S02** | **৮:০০ – ৮:৩০** | 480 – 510 min | **নাশতা বিতরণ ও স্বাগত বক্তব্য** | ডাইনিং প্যাভিলিয়ন ও ফুড কোর্ট (`[35, 1, 28]`) | 🔴 বিশেষ সাংগঠনিক স্লট |
| **S03** | **৮:৪৫ – ১:০০** | 525 – 780 min | **ফুটবল, ক্রিকেট, ইনডোর গেমস ও সেশন** | চীন ফিল্ড (`[105, 1, 20]`), মাদরাসা গ্রাউন্ড (`[-180, 1, 12]`), ব্যাচ তাঁবু | পৃথক ৩টি স্থানে সমান্তরাল ক্রীড়া উৎসব |
| **S04** | **১:০০ – ২:৩০** | 780 – 870 min | **নামাজ, মধ্যাহ্নভোজ ও বিরতি** | আস-সুন্নাহ কেন্দ্রীয় মসজিদ (`[0, 5, -35]`) ও কাচ্চি ডাইনিং (`[35, 1, 28]`) | জোহরের জামাত + ঐতিহ্যবাহী কাচ্চি ভোজ |
| **S05** | **২:৩০ – ৩:০০** | 870 – 900 min | **কুইজ প্রতিযোগিতা ও ফাইনাল খেলা** | মূল মঞ্চ (`[120, 2, 20]`) + চীন ফিল্ড (`[105, 1, 20]`) | ⚡ সমান্তরাল ট্র্যাক (Parallel Execution) |
| **S06** | **৩:০০ – ৪:৩০** | 900 – 990 min | **সাংস্কৃতিক অনুষ্ঠান** | গ্র্যান্ড রিইউনিয়ন মূল মঞ্চ (`[120, 2, 20]`) | নাশিদ, আবৃত্তি, স্মৃতিচারণ ও নাটক |
| **S07** | **৪:৩০ – ৪:৪৫** | 1020 – 1035 min | **আসরের নামাজ** | আস-সুন্নাহ কেন্দ্রীয় মসজিদ নামাজ হল (`[0, 5, -35]`) | ৪:১৫ আজান, ৪:৩০-এ জামাত শুরু |
| **S08** | **৪:৪৫ – ৫:১৫** | 1035 – 1065 min | **র‍্যাফেল ড্র ও পুরস্কার বিতরণী অনুষ্ঠান** | গ্র্যান্ড রিইউনিয়ন মূল মঞ্চ ও অডিটোরিয়াম (`[120, 2, 20]`) | মেগা র‍্যাফেল ড্র, ট্রফি ও সমাপনী মোনাজাত |

---

## 2. বিশেষ নির্দেশনা ও ব্যবসায়িক যুক্তি (Business Logic & Rules)

1. **Rule 1 (ক্রীড়া স্থানের পৃথকীকরণ):**  
   ফুটবল, ক্রিকেট ও ইনডোর গেমসের আয়োজন সম্পূর্ণ পৃথক স্থানে পরিচালিত হবে:
   - **ক্রিকেট:** চীন ফিল্ড ১১৫মি x ৮০মি প্রাকৃতিক ঘাসের পিচ।
   - **ফুটবল:** মাদরাসাতুস সুন্নাহ স্পোর্টস ফিল্ড / চীন ফিল্ড উত্তর প্রান্ত।
   - **ইনডোর গেমস:** মাদরাসাতুস সুন্নাহ মিলনায়তন ও সেন্ট্রাল প্যাভিলিয়ন।
2. **Rule 2 (সমান্তরাল ফাইনাল ও কুইজ ট্র্যাক):**  
   দুপুর ২:৩০ থেকে ৩:০০টার স্লটে কুইজ প্রতিযোগিতার পাশাপাশি ফুটবল ও ক্রিকেট খেলার ফাইনাল খেলা সমান্তরালভাবে (Parallel Tracks) চলবে।
3. **Rule 3 (ফাইনাল খেলার প্রি-টার্মিনেশন ফলব্যাক):**  
   ফাইনাল খেলা যদি ২:৩০-এর আগেই শেষ হয়ে যায়, তবে ২:৩০-৩:০০ স্লটে শুধু মূল মঞ্চে মেগা কুইজ প্রতিযোগিতা পরিচালিত হবে।
4. **Rule 4 (আসরের আজান ও নামাজ পরিকল্পনা):**  
   বিকেল ৪:১৫টায় আসরের আজানের পর ৪:৩০টার মধ্যে সকল প্রস্তুতি সম্পন্ন করে ৪:৩০ থেকে ৪:৪৫-এর মধ্যে জামাত সম্পন্ন করার সুস্পষ্ট নির্দেশনা।
5. **Rule 5 (সমাপনী পুরস্কার ও ড্র টাইমিং বাফার):**  
   টেবিলে উল্লিখিত ৪:৪৫–৫:১৫ এবং নির্দেশনায় উল্লিখিত ৪:৩০–৫:০০ বাফারের মধ্যে মূল মঞ্চে দ্রুত ও সুশৃঙ্খলভাবে র‍্যাফেল ড্র ও পুরস্কার বিতরণী সম্পন্ন হবে।
6. **Rule 6 (লাল চিহ্নিত স্লট - নাশতা ও স্বাগত বক্তব্য):**  
   ৮:০০-৮:৩০ স্লটে নাশতা বিতরণের সময়সূচি কঠোরভাবে অনুসরণ করা হবে যেন ৮:৪৫-এর সেশন ও খেলার পূর্বে সকল অংশগ্রহণকারী প্রস্তুত থাকেন।

---

## 3. Supabase Real-Time Backend Architecture & Security (strix-supabase)

### 3.1 ডেটাবেস স্কিমা (`reunion_schedule` টেবিল)
```sql
CREATE TABLE public.reunion_schedule (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    slot_code VARCHAR(10) UNIQUE NOT NULL,      -- 'S01', 'S02', etc.
    start_time_bst TIME NOT NULL,               -- '07:45:00', '08:00:00'
    end_time_bst TIME NOT NULL,                 -- '08:30:00', etc.
    start_minutes INT NOT NULL,                 -- Minutes from midnight (e.g., 465, 480)
    end_minutes INT NOT NULL,
    title_bn TEXT NOT NULL,                     -- 'নাশতা বিতরণ ও স্বাগত বক্তব্য'
    title_en TEXT NOT NULL,                     -- 'Breakfast & Welcome Speech'
    zone_id VARCHAR(50) NOT NULL,               -- 'dining', 'stage', 'china_field', 'mosque'
    zone_coords JSONB NOT NULL,                 -- [X, Y, Z] 3D coordinates
    status VARCHAR(20) DEFAULT 'upcoming',      -- 'upcoming', 'active', 'completed'
    is_parallel BOOLEAN DEFAULT FALSE,          -- True for 2:30-3:00 quiz/finals
    parallel_tracks JSONB DEFAULT '[]'::jsonb,  -- Array of sub-events
    notes TEXT,
    updated_at TIMESTAMPTZ DEFAULT NOW()
);
```

### 3.2 Row Level Security (RLS) ও অ্যাক্সেস কন্ট্রোল (Security Hardening)
- **পাবলিক রিড অ্যাক্সেস (`anon` role):**  
  সাধারণ রিইউনিয়ন অংশগ্রহণকারী ও মোবাইল ব্রাউজার শুধুমাত্র `SELECT` করতে পারবে।
  ```sql
  ALTER TABLE public.reunion_schedule ENABLE ROW LEVEL SECURITY;
  
  CREATE POLICY "Public attendees can read reunion schedule"
  ON public.reunion_schedule
  FOR SELECT
  TO anon, authenticated
  USING (true);
  ```
- **অর্গানাইজার রাইট অ্যাক্সেস (`admin` / `organizer` role only):**  
  শুধুমাত্র ভেরিফায়েড ইভেন্ট ডিরেক্টররা লাইভ স্ট্যাটাস `upcoming` থেকে `active` বা `completed`-এ পরিবর্তন করতে পারবেন।
  ```sql
  CREATE POLICY "Only organizers can update live schedule state"
  ON public.reunion_schedule
  FOR UPDATE
  TO authenticated
  USING (auth.jwt() ->> 'role' = 'organizer')
  WITH CHECK (auth.jwt() ->> 'role' = 'organizer');
  ```
- **রিয়েল-টাইম ব্রডকাস্ট সিকিউরিটি:**  
  Supabase Realtime Channel `reunion_live_events` শুধু ইভেন্ট স্ট্যাটাস ব্রডকাস্ট করবে, কোনো সার্ভিস রোল কি ক্লায়েন্ট সাইডে এক্সপোজ হবে না।

---

## 4. ৩ডি ডিজিটাল টুইন ও মোবাইল ইন্টারফেস ইন্টিগ্রেশন

1. **4D Time-Travel Slider:** স্লাইডার সকাল ৭:৪৫ থেকে বিকেল ৫:১৫ পর্যন্ত টানা যাবে; সাথে সাথে আস-সুন্নাহ ভেন্যুর সূর্যের আলোর কোণ (সকালের মিষ্টি আলো $\rightarrow$ দুপুরের খাড়া রোদ $\rightarrow$ গোধূলি $\rightarrow$ সূর্যাস্তের ছায়া) পরিবর্তিত হবে।
2. **লাইভ বিকন (Active Zone Beacon):** যে সময়ে যে ইভেন্ট চলছে, ৩ডি ম্যাপে স্বয়ংক্রিয়ভাবে সেই স্থাপনার ওপর আকাশচুম্বী পালসিং বিকন জ্বলবে।
3. **স্মার্ট বটম শিট (Google Maps Style):** যে কোনো ইভেন্ট স্লটে ট্যাপ করলে বটম শিট ওপেন হবে এবং নীল বাটনে চাপ দিলে ক্যামেরা উড়ে গিয়ে সেই স্থানে ল্যান্ড করবে।
4. **সমান্তরাল ইভেন্ট ডক (Parallel Mode):** দুপুর ২:৩০-৩:০০ টায় একসাথে মঞ্চ (কুইজ), চীন ফিল্ড (ক্রিকেট) এবং ফুটবল গ্রাউন্ডের ৩টি স্প্লিট অপশন স্ক্রিনে ভিজিবল থাকবে।

---

## 5. Phase 29: Real-World Google Maps Satellite Alignment & Four-Tier Ground Truth

### 5.1 Problem Statement & Visual Ground Truth Audit
Comparing the real Google Maps satellite captures (`media_1794186898249_2b7b26f0.png` and `media_1794184592226_a804abfd.jpg`), the previous 3D layout had an architectural inversion:
- **Inversion:** The `Mosjid Complex` was placed south of Central Avenue (`Y = -28.0m`), directly where the Central Angled Tower and Golphagriho belong.
- **Ground Truth Reality:** As-Sunnah Foundation Mosque Complex and Madrasatus Sunnah are **BOTH on the NORTH side** of Central Avenue, forming a continuous educational and religious spine.
- **Opposite Side (South of Central Avenue):** The Middle Tier contains **GOLPHAGRIHO** (West) and the **Central Angled High-Rise Tower** (East, rotated -28° facing the Madrasa/Mosque corridor).

### 5.2 Four-Tier Ground-Truth Hierarchy
1. **Tier 1 (North of Central Avenue, Y = +28m):**
   - West: Swadesh Eidgah & Khelar Math (`X = -125.0m`)
   - Center: Madrasatus Sunnah (`X = -45.0m`)
   - East: As-Sunnah Foundation Mosjid Complex (`X = +25.0m`, Grand steps facing South to Central Ave)
   - Far East: As-Sunnah Eastern Campus Courtyard Building (`X = +85.0m`)
2. **Central Avenue Spine (Y = 0m):**
   - 40-ft wide main road, sidewalks, streetlights, grand gantry, and south-facing pedestrian zebra crossings.
3. **Tier 2 (South of Central Avenue, Y = -30m to -35m):**
   - West: GOLPHAGRIHO Pavilion & Putting Lawn (`X = -65.0m, Y = -30.0m`)
   - Center: Central Angled Tower (`X = +5.0m, Y = -35.0m`, rotated -28.0°)
   - East: Sector connector road (`X = +65.0m`) heading south.
4. **Tier 3 (Between Middle Sector Road Y = -60m and South Avenue Y = -120m):**
   - West: Prime Tower under construction (`X = -120.0m, Y = -85.0m`)
   - Center/East: Demarcated residential plots.
5. **Tier 4 (South of South Avenue, Y = -155m):**
   - West: Rehana Pravin Plot (`X = -115.0m, Y = -155.0m`)
   - Center: As-Sunnah Central Kitchen & Catering Compound (`X = -55.0m, Y = -155.0m`)
   - East: Chinese Sports Club Football Pitch & Indoor Shed (`X = +45.0m, Y = -155.0m`)

