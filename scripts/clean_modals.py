import re

with open('web/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Remove all extra modal-floorplan, modal-transit, modal-selfie
block_pat = r'    <!-- As-Sunnah Mosque 5-Level Architectural Floor Cutaway Explorer -->[\s\S]*?<!-- Alumni Reunion 3D Postcard / Virtual Photo Booth -->[\s\S]*?</div>\s*</div>\s*</div>\s*</div>'
cleaned = re.sub(block_pat, '', content)

# Check how many remain
if 'modal-floorplan' in cleaned:
    # Just in case there are single fragments left
    cleaned = re.sub(r'    <!-- As-Sunnah Mosque 5-Level Architectural Floor Cutaway Explorer -->[\s\S]*?</div>\s*</div>\s*</div>\s*</div>', '', cleaned)
    cleaned = re.sub(r'    <!-- Real-World Google Maps Transit & Turn-by-Turn Navigator -->[\s\S]*?</div>\s*</div>\s*</div>\s*</div>', '', cleaned)
    cleaned = re.sub(r'    <!-- Alumni Reunion 3D Postcard / Virtual Photo Booth -->[\s\S]*?</div>\s*</div>\s*</div>\s*</div>', '', cleaned)

target = '''            <button class="action-btn primary" id="btn-push-broadcast">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <line x1="22" y1="2" x2="11" y2="13"></line>
                <polygon points="22 2 15 22 11 13 2 9 22 2"></polygon>
              </svg>
              এখনই ব্রডকাস্ট করুন
            </button>
          </div>
        </div>
      </div>
    </div>'''

modals_block = '''            <button class="action-btn primary" id="btn-push-broadcast">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <line x1="22" y1="2" x2="11" y2="13"></line>
                <polygon points="22 2 15 22 11 13 2 9 22 2"></polygon>
              </svg>
              এখনই ব্রডকাস্ট করুন
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- As-Sunnah Mosque 5-Level Architectural Floor Cutaway Explorer -->
    <div class="app-modal" id="modal-floorplan">
      <div class="modal-backdrop"></div>
      <div class="modal-card wide">
        <div class="modal-header">
          <div class="modal-title-row">
            <span class="modal-icon">🕌</span>
            <div>
              <h3>আস-সুন্নাহ কেন্দ্রীয় মসজিদ কমপ্লেক্স (৩২ কাঠা প্রকল্প)</h3>
              <p>৫-স্তরের স্থাপত্যিক ফ্লোর প্ল্যান, ধারণক্ষমতা ও সুবিধা গাইড</p>
            </div>
          </div>
          <button class="modal-close-btn">&times;</button>
        </div>
        <div class="modal-body">
          <div class="floorplan-layout">
            <div class="floor-nav-pills">
              <button class="floor-pill active" data-level="1">
                <span class="floor-badge">L1</span>
                <div class="floor-pill-info">
                  <strong>নিচতলা (Ground Floor)</strong>
                  <small>অজুখানা, জুতা লকার ও প্রধান প্রবেশ</small>
                </div>
              </button>
              <button class="floor-pill" data-level="2">
                <span class="floor-badge">L2</span>
                <div class="floor-pill-info">
                  <strong>১ম তলা (1st Floor)</strong>
                  <small>মূল জামাত নামাজ হল (২,৫০০+ পুরুষ)</small>
                </div>
              </button>
              <button class="floor-pill" data-level="3">
                <span class="floor-badge">L3</span>
                <div class="floor-pill-info">
                  <strong>২য় তলা (2nd Floor)</strong>
                  <small>মহিলা নামাজ কর্নার ও মেজানাইন (১,০০০+)</small>
                </div>
              </button>
              <button class="floor-pill" data-level="4">
                <span class="floor-badge">L4</span>
                <div class="floor-pill-info">
                  <strong>৩য় তলা (3rd Floor)</strong>
                  <small>রিসার্চ লাইব্রেরি ও মিডিয়া স্টুডিও</small>
                </div>
              </button>
              <button class="floor-pill" data-level="5">
                <span class="floor-badge">L5</span>
                <div class="floor-pill-info">
                  <strong>৪র্থ তলা (Rooftop Pavilion)</strong>
                  <small>গ্লাস প্যাভিলিয়ন ও সানভ্যালি গার্ডেন ডেক</small>
                </div>
              </button>
            </div>
            <div class="floor-detail-card" id="floor-detail-content">
              <!-- Dynamically populated floor detail -->
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Real-World Google Maps Transit & Turn-by-Turn Navigator -->
    <div class="app-modal" id="modal-transit">
      <div class="modal-backdrop"></div>
      <div class="modal-card wide">
        <div class="modal-header">
          <div class="modal-title-row">
            <span class="modal-icon">🚗</span>
            <div>
              <h3>ঢাকা সিটির প্রধান হাব থেকে সানভ্যালির ট্রানজিট রুট</h3>
              <p>গুগল ম্যাপস নেভিগেশন, দূরত্ব, আনুমানিক সময় ও টার্ন-বাই-টার্ন পথনির্দেশ</p>
            </div>
          </div>
          <button class="modal-close-btn">&times;</button>
        </div>
        <div class="modal-body transit-body">
          <div class="transit-hub-grid" id="transit-hub-container">
            <!-- Dynamically populated 5 hubs -->
          </div>
          <div class="transit-gmaps-footer">
            <div class="gmaps-coords-box">
              <span class="coord-tag">📍 ভেন্যু স্থানাঙ্ক:</span>
              <code>23.790820° N, 90.441000° E</code>
              <span class="address-tag">স্বদেশ সানভ্যালি আবাসন, ব্লক-সি, সাঁতারকুল, বাড্ডা, ঢাকা</span>
            </div>
            <a href="https://www.google.com/maps/dir/?api=1&destination=23.790820,90.441000" target="_blank" rel="noopener" class="action-btn primary gmaps-launch-btn">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <polygon points="3 11 22 2 13 21 11 13 3 11"></polygon>
              </svg>
              গুগল ম্যাপস অ্যাপে লাইভ GPS নেভিগেশন চালু করুন
            </a>
          </div>
        </div>
      </div>
    </div>

    <!-- Alumni Reunion 3D Postcard / Virtual Photo Booth -->
    <div class="app-modal" id="modal-selfie">
      <div class="modal-backdrop"></div>
      <div class="modal-card selfie-card">
        <div class="modal-header">
          <div class="modal-title-row">
            <span class="modal-icon">📸</span>
            <div>
              <h3>গ্র্যান্ড রিইউনিয়ন ২০২৬ স্মারক ফটো বুথ</h3>
              <p>৩ডি ভেন্যুর আস-সুন্নাহ মসজিদ ও কাশবনের সাথে আপনার স্মারক পোস্টকার্ড তৈরি করুন</p>
            </div>
          </div>
          <button class="modal-close-btn">&times;</button>
        </div>
        <div class="modal-body selfie-body">
          <div class="postcard-preview-wrap">
            <canvas id="postcard-canvas" width="960" height="600"></canvas>
          </div>
          <div class="postcard-controls">
            <div class="control-group">
              <label>আপনার ব্যাচ নির্বাচন করুন:</label>
              <select id="selfie-batch-select" class="form-select">
                <option value="Batch '04">অ্যালামনাই ব্যাচ '০৪ (Alumni Batch '04)</option>
                <option value="Batch '98">অ্যালামনাই ব্যাচ '৯৮ (Alumni Batch '98)</option>
                <option value="Batch '00">অ্যালামনাই ব্যাচ '০০ (Alumni Batch '00)</option>
                <option value="Batch '08">অ্যালামনাই ব্যাচ '০৮ (Alumni Batch '08)</option>
                <option value="Batch '12">অ্যালামনাই ব্যাচ '১২ (Alumni Batch '12)</option>
                <option value="Batch '16">অ্যালামনাই ব্যাচ '১৬ (Alumni Batch '16)</option>
                <option value="Batch '20">অ্যালামনাই ব্যাচ '২০ (Alumni Batch '20)</option>
                <option value="Batch '24">অ্যালামনাই ব্যাচ '২৪ (Alumni Batch '24)</option>
                <option value="Grand Reunion 2026">সকল ব্যাচ ও শুভাকাঙ্ক্ষী (Grand Reunion 2026)</option>
              </select>
            </div>
            <div class="control-group">
              <label>পোস্টকার্ড ফ্রেম থিম:</label>
              <div class="frame-style-pills">
                <button class="frame-pill active" data-frame="golden">✨ গোল্ডেন প্রিমিয়াম</button>
                <button class="frame-pill" data-frame="islamic">🕌 ইসলামিক গ্রিন</button>
                <button class="frame-pill" data-frame="autumn">🌾 কাশবন শরৎ</button>
              </div>
            </div>
            <div class="selfie-btn-row">
              <button class="action-btn secondary" id="btn-snap-viewport">
                🔄 ৩ডি ভিউ ক্যাপচার করুন
              </button>
              <button class="action-btn primary" id="btn-download-postcard">
                💾 স্মারক পোস্টকার্ড ডাউনলোড (HD)
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>'''

if target in cleaned:
    final = cleaned.replace(target, modals_block, 1)
    with open('web/index.html', 'w', encoding='utf-8') as f:
        f.write(final)
    print('Clean replacement successful!')
else:
    print('Target not found!')
