-- ============================================================================
-- Supabase Schema & Row Level Security (RLS) Policies
-- Grand Reunion 2026 - Live Event Schedule & Real-Time Sync
-- Methodology: Spec-Driven Development & Strix Supabase Security Playbook
-- ============================================================================

-- 1. Create reunion_schedule Table
CREATE TABLE IF NOT EXISTS public.reunion_schedule (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    slot_code VARCHAR(10) UNIQUE NOT NULL,      -- 'S01' through 'S08'
    start_time_bst VARCHAR(10) NOT NULL,        -- '07:45', '08:00', '08:45', etc.
    end_time_bst VARCHAR(10) NOT NULL,          -- '08:00', '08:30', '13:00', etc.
    start_minutes INT NOT NULL,                 -- Minutes from 00:00 BST (e.g. 465, 480)
    end_minutes INT NOT NULL,                   -- Minutes from 00:00 BST (e.g. 510, 780)
    title_bn TEXT NOT NULL,                     -- Bengali title
    title_en TEXT NOT NULL,                     -- English title
    zone_id VARCHAR(50) NOT NULL,               -- Foreign key to 3D zones ('stage', 'mosque', 'chinafield')
    zone_name_bn TEXT NOT NULL,                 -- 3D venue location name
    coords_3d JSONB NOT NULL,                   -- [x, y, z] spatial coordinates
    camera_pos JSONB NOT NULL,                  -- [camX, camY, camZ]
    camera_target JSONB NOT NULL,               -- [tarX, tarY, tarZ]
    status VARCHAR(20) DEFAULT 'upcoming',      -- 'upcoming', 'active', 'completed'
    is_highlighted BOOLEAN DEFAULT FALSE,       -- True for red-highlighted Breakfast slot
    is_parallel BOOLEAN DEFAULT FALSE,          -- True for 2:30-3:00 PM parallel finals/quiz
    parallel_tracks JSONB DEFAULT '[]'::jsonb,  -- List of parallel activity sub-objects
    special_notes TEXT,                         -- Official special instructions
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- 2. Enable Row Level Security (RLS) - Mandatory Strix Rule
ALTER TABLE public.reunion_schedule ENABLE ROW LEVEL SECURITY;

-- 3. Public Read Policy (Anon Key Safe)
-- Allows any reunion attendee on mobile web to stream schedule data without credentials
CREATE POLICY "Allow public read access to reunion schedule"
ON public.reunion_schedule
FOR SELECT
TO anon, authenticated
USING (true);

-- 4. Organizer-Only Update Policy
-- Blocks public attendees from modifying schedule; strictly verifies JWT claims
CREATE POLICY "Allow only authenticated organizers to update schedule"
ON public.reunion_schedule
FOR UPDATE
TO authenticated
USING (
    (auth.jwt() ->> 'role') = 'organizer' 
    OR (auth.jwt() -> 'app_metadata' ->> 'is_organizer')::boolean = true
)
WITH CHECK (
    (auth.jwt() ->> 'role') = 'organizer' 
    OR (auth.jwt() -> 'app_metadata' ->> 'is_organizer')::boolean = true
);

-- 5. Enable Supabase Realtime Publication for Table
ALTER PUBLICATION supabase_realtime ADD TABLE public.reunion_schedule;

-- 6. Insert Official 8-Slot Schedule Data
INSERT INTO public.reunion_schedule 
(slot_code, start_time_bst, end_time_bst, start_minutes, end_minutes, title_bn, title_en, zone_id, zone_name_bn, coords_3d, camera_pos, camera_target, status, is_highlighted, is_parallel, parallel_tracks, special_notes)
VALUES
('S01', '07:45', '08:00', 465, 480, 'রিপোর্টিং ও আগমন', 'Reporting & Arrival', 'registration', 'সেন্ট্রাল গেট ও প্রমোনাড এন্ট্রি', '[35, 1, 0]', '[35, 20, -15]', '[35, 2, 0]', 'completed', FALSE, FALSE, '[]', 'প্রাক্তন শিক্ষার্থীদের আগমন ও কিট বিতরণ'),
('S02', '08:00', '08:30', 480, 510, 'নাশতা বিতরণ ও স্বাগত বক্তব্য', 'Breakfast Distribution & Welcome Speech', 'kacchi', 'ডাইনিং প্যাভিলিয়ন ও ফুড ভ্যান', '[35, 1, 28]', '[50, 22, 5]', '[35, 2, 28]', 'active', TRUE, FALSE, '[]', 'বিশেষ ফোকাস স্লট: নাশতা বিতরণ ও আনুষ্ঠানিক স্বাগত বক্তব্য'),
('S03', '08:45', '13:00', 525, 780, 'ফুটবল, ক্রিকেট, ইনডোর গেমস ও সেশন', 'Football, Cricket, Indoor Games & Sessions', 'chinafield', 'চীন ফিল্ড ও মাদরাসাতুস সুন্নাহ চত্বর', '[105, 1, 20]', '[70, 45, -25]', '[105, 5, 20]', 'upcoming', FALSE, FALSE, '[]', 'ফুটবল, ক্রিকেট ও ইনডোর গেমসের আয়োজন সম্পূর্ণ পৃথক স্থানে পরিচালিত হবে'),
('S04', '13:00', '14:30', 780, 870, 'নামাজ, মধ্যাহ্নভোজ ও বিরতি', 'Prayer, Lunch & Break', 'mosque', 'আস-সুন্নাহ কেন্দ্রীয় মসজিদ ও কাচ্চি ডাইনিং', '[0, 5, -35]', '[15, 30, -55]', '[0, 8, -35]', 'upcoming', FALSE, FALSE, '[]', 'জোহরের নামাজ ও ঐতিহ্যবাহী গ্র্যান্ড কাচ্চি ভোজ'),
('S05', '14:30', '15:00', 870, 900, 'কুইজ প্রতিযোগিতা ও ফাইনাল খেলা', 'Quiz Competition & Final Matches', 'stage', 'মূল মঞ্চ (কুইজ) || চীন ফিল্ড (ফাইনাল খেলা)', '[120, 2, 20]', '[100, 25, -10]', '[120, 5, 20]', 'upcoming', FALSE, TRUE, '[{"name": "কুইজ প্রতিযোগিতা", "zone": "stage"}, {"name": "ক্রিকেট ফাইনাল", "zone": "chinafield"}, {"name": "ফুটবল ফাইনাল", "zone": "madrasa"}]', 'দুপুর ২:৩০-৩:০০টার মধ্যে কুইজ প্রতিযোগিতার পাশাপাশি ফুটবল ও ক্রিকেট ফাইনাল সমান্তরালভাবে চলবে'),
('S06', '15:00', '16:30', 900, 990, 'সাংস্কৃতিক অনুষ্ঠান', 'Cultural Program', 'stage', 'গ্র্যান্ড রিইউনিয়ন মূল মঞ্চ', '[120, 2, 20]', '[95, 25, -15]', '[120, 5, 20]', 'upcoming', FALSE, FALSE, '[]', 'স্মৃতিচারণ, ইসলামী নাশিদ ও সাংস্কৃতিক পরিবেশনা'),
('S07', '16:30', '16:45', 1020, 1035, 'আসরের নামাজ (আজান ১৬:১৫)', 'Asr Prayer', 'mosque', 'আস-সুন্নাহ কেন্দ্রীয় মসজিদ নামাজ হল', '[0, 5, -35]', '[15, 28, -50]', '[0, 8, -35]', 'upcoming', FALSE, FALSE, '[]', 'বিকেল ৪:১৫টায় আজানের পর ৪:৩০টার মধ্যে নামাজ সম্পন্ন করার পরিকল্পনা'),
('S08', '16:45', '17:15', 1035, 1065, 'র‍্যাফেল ড্র ও পুরস্কার বিতরণী অনুষ্ঠান', 'Raffle Draw & Prize Giving Ceremony', 'stage', 'গ্র্যান্ড রিইউনিয়ন মূল মঞ্চ ও অডিটোরিয়াম', '[120, 2, 20]', '[85, 32, -20]', '[120, 5, 20]', 'upcoming', FALSE, FALSE, '[]', 'র‍্যাফেল ড্র ও পুরস্কার বিতরণী বিকেল ৪:৩০/৪:৪৫ থেকে ৫:০০/৫:১৫-এর মধ্যে সম্পন্ন হবে');
