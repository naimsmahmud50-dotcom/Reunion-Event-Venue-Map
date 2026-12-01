import re

with open('web/index.html', 'r', encoding='utf-8') as f:
    text = f.read()

# Remove all occurrences of the block first
block_pat = r'\s*<!-- Modal: North Parking & Real-Time EV Allocator -->[\s\S]*?<!-- Engineering GIS 3D Measurement Tool HUD -->[\s\S]*?</div>\s*</div>'
cleaned = re.sub(block_pat, '', text)

# Insert single clean block before '<!-- Interactive Event Schedule Timeline Dock -->'
target = '    <!-- Interactive Event Schedule Timeline Dock -->'

single_block = '''    <!-- Modal: North Parking & Real-Time EV Allocator -->
    <div class="app-modal" id="modal-parking">
      <div class="modal-card modal-lg">
        <div class="modal-header">
          <div class="modal-title-wrap">
            <span class="modal-icon">🅿️</span>
            <div>
              <h3>উত্তর পার্কিং চত্বর ও ইভি চার্জিং হাব</h3>
              <p class="modal-subtitle">সানভ্যালির প্রবেশমুখে ১২০+ গাড়ির সুব্যবস্থা ও লাইভ খালি স্লট ট্র্যাকার</p>
            </div>
          </div>
          <button class="modal-close" data-target="modal-parking">&times;</button>
        </div>
        <div class="modal-body">
          <div class="parking-stats-grid">
            <div class="parking-stat-card" data-type="microbus">
              <span class="stat-icon">🚐</span>
              <div class="stat-info">
                <h4>মাইক্রোবাস / এসইউভি</h4>
                <div class="slot-counter"><strong class="avail">৩৫</strong> / ৪০টি খালি</div>
                <div class="slot-bar"><div class="slot-fill" style="width: 87.5%"></div></div>
              </div>
            </div>
            <div class="parking-stat-card" data-type="sedan">
              <span class="stat-icon">🚗</span>
              <div class="stat-info">
                <h4>প্রাইভেট কার / সেডান</h4>
                <div class="slot-counter"><strong class="avail">৫২</strong> / ৬০টি খালি</div>
                <div class="slot-bar"><div class="slot-fill" style="width: 86.6%"></div></div>
              </div>
            </div>
            <div class="parking-stat-card" data-type="motorcycle">
              <span class="stat-icon">🏍️</span>
              <div class="stat-info">
                <h4>মোটরসাইকেল</h4>
                <div class="slot-counter"><strong class="avail">১৮</strong> / ২০টি খালি</div>
                <div class="slot-bar"><div class="slot-fill" style="width: 90%"></div></div>
              </div>
            </div>
            <div class="parking-stat-card highlight" data-type="ev">
              <span class="stat-icon">⚡</span>
              <div class="stat-info">
                <h4>ইভি ফাস্ট চার্জার (DC 60kW)</h4>
                <div class="slot-counter"><strong class="avail">৪</strong> / ৫টি খালি</div>
                <div class="slot-bar"><div class="slot-fill ev" style="width: 80%"></div></div>
              </div>
            </div>
          </div>
          <div class="parking-guidelines">
            <div class="gate-status-pill open">🟢 উত্তর প্রধান তোরণ: উন্মুক্ত (সাঁতারকুল লিঙ্ক রোড)</div>
            <div class="gate-status-pill open">🟢 ভিআইপি ও এম্বুলেন্স লেন: ক্লিয়ার</div>
            <div class="gate-status-pill">⏱️ ফ্রি পার্কিং ও ভ্যালেট সহায়তা সক্রিয়</div>
          </div>
          <button class="action-btn primary full-width" id="btn-focus-parking">
            🅿️ ৩ডি ম্যাপে পার্কিং চত্বরে চলুন
          </button>
        </div>
      </div>
    </div>

    <!-- Modal: 3D Stage Director & Live Performance Controller -->
    <div class="app-modal" id="modal-stage">
      <div class="modal-card modal-lg">
        <div class="modal-header">
          <div class="modal-title-wrap">
            <span class="modal-icon">🎭</span>
            <div>
              <h3>গ্র্যান্ড রিইউনিয়ন ৩ডি স্টেজ ডিরেক্টর</h3>
              <p class="modal-subtitle">মূল মঞ্চের কনসার্ট আলোকসজ্জা, লেজার শো ও ভিআইপি ক্যামেরা কন্ট্রোল</p>
            </div>
          </div>
          <button class="modal-close" data-target="modal-stage">&times;</button>
        </div>
        <div class="modal-body">
          <div class="stage-controls-grid">
            <div class="stage-ctrl-box">
              <h4>কনসার্ট আলোকসজ্জা সুইচ</h4>
              <div class="toggle-row">
                <span>মঞ্চ ফ্লাডলাইট (Floodlights)</span>
                <button class="toggle-switch active" id="btn-toggle-floodlights">চালু</button>
              </div>
              <div class="toggle-row">
                <span>স্পটলাইট ট্র্যাকার (Spotlight)</span>
                <button class="toggle-switch active" id="btn-toggle-spotlight">চালু</button>
              </div>
              <div class="toggle-row">
                <span>লেজার বিম স্ট্রোব (Laser FX)</span>
                <button class="toggle-switch" id="btn-toggle-lasers">বন্ধ</button>
              </div>
            </div>
            <div class="stage-ctrl-box">
              <h4>স্টেজ ক্যামেরা ডিরেকশন</h4>
              <button class="stage-cam-btn active" id="btn-stage-cam-front">🪑 ভিআইপি ফ্রন্ট-রো দর্শক ভিউ</button>
              <button class="stage-cam-btn" id="btn-stage-cam-podium">🎤 পোডিয়াম / স্পিকার আই-লেভেল</button>
              <button class="stage-cam-btn" id="btn-stage-cam-wide">🏟️ চীন ফিল্ড প্যানোরামিক এরিয়াল</button>
            </div>
          </div>
          <div class="stage-program-preview">
            <h4>চলমান মঞ্চ প্রোগ্রাম: <strong>জাতীয় স্মৃতিচারণ ও অ্যালামনাই সম্মাননা</strong></h4>
            <p>শব্দ ও আলো সমন্বয়ে পুরো চীন ফিল্ড জুড়ে উৎসবের আমেজ সঞ্চারিত হচ্ছে।</p>
          </div>
        </div>
      </div>
    </div>

    <!-- Modal: Emergency SOS Hub -->
    <div class="app-modal" id="modal-sos">
      <div class="modal-card">
        <div class="modal-header urgent-header">
          <div class="modal-title-wrap">
            <span class="modal-icon">🚨</span>
            <div>
              <h3 style="color:#ef4444;">জরুরি চিকিৎসা ও নিরাপত্তা SOS সেবা</h3>
              <p class="modal-subtitle">ইভেন্ট প্রাঙ্গণে তাত্ক্ষণিক ফার্স্ট এইড ও নিরাপত্তা রেসপন্স টিম</p>
            </div>
          </div>
          <button class="modal-close" data-target="modal-sos">&times;</button>
        </div>
        <div class="modal-body">
          <div class="sos-action-banner">
            <button class="sos-big-trigger" id="btn-trigger-sos-beacon">
              🚨 আমার লোকেশনে জরুরি রেসপন্স টিম পাঠান
            </button>
            <p class="sos-note">বাটনে ট্যাপ করলে আপনার ৩ডি অবস্থানে লাল ইমার্জেন্সি বিকন স্থাপন হবে এবং ভলান্টিয়ার টিমে সংকেত যাবে।</p>
          </div>
          <div class="sos-contacts-list">
            <a href="tel:999" class="sos-contact-item">
              <span class="sos-icon">🚓</span>
              <div>
                <strong>জাতীয় জরুরি সেবা (পুলিশ/অ্যাম্বুলেন্স)</strong>
                <span class="phone-link">কল করুন: ৯৯৯</span>
              </div>
            </a>
            <a href="tel:01711000111" class="sos-contact-item">
              <span class="sos-icon">🏥</span>
              <div>
                <strong>ইভেন্ট ফার্স্ট এইড বুথ ও অন-সাইট ডাক্তার</strong>
                <span class="phone-link">সেন্ট্রাল প্রমোনাড বুথ ৪ • ০১৭১১-০০০১১১</span>
              </div>
            </a>
            <a href="tel:01819222333" class="sos-contact-item">
              <span class="sos-icon">🛡️</span>
              <div>
                <strong>সানভ্যালি সিকিউরিটি কন্ট্রোল রুম</strong>
                <span class="phone-link">উত্তর গেট পোস্ট • ০১৮১৯-২২২৩৩৩</span>
              </div>
            </a>
          </div>
          <button class="action-btn secondary full-width" id="btn-focus-paramedic" style="margin-top:12px;">
            🏥 ৩ডি ম্যাপে ফার্স্ট এইড তাঁবু দেখুন
          </button>
        </div>
      </div>
    </div>

    <!-- Engineering GIS 3D Measurement Tool HUD -->
    <div class="measure-hud" id="measure-hud">
      <div class="measure-hud-header">
        <span class="measure-icon">📏</span>
        <span>ইঞ্জিনিয়ারিং GIS দূরত্ব পরিমাপক</span>
        <button class="measure-close" id="btn-measure-close">&times;</button>
      </div>
      <div class="measure-hud-body">
        <p class="measure-instructions" id="measure-instructions">৩ডি ভেন্যুতে প্রথম পয়েন্টে ক্লিক করুন...</p>
        <div class="measure-results" id="measure-results" style="display:none;">
          <div class="m-metric">
            <span class="m-label">বাস্তব দূরত্ব:</span>
            <strong class="m-val" id="measure-meters">০.০ মিটার</strong>
          </div>
          <div class="m-metric">
            <span class="m-label">কাঠায় পরিমাপ:</span>
            <strong class="m-val" id="measure-katha">০.০ কাঠা</strong>
          </div>
          <div class="m-metric">
            <span class="m-label">হাঁটার পদক্ষেপ:</span>
            <strong class="m-val" id="measure-steps">০ কদম</strong>
          </div>
        </div>
        <button class="action-btn secondary small" id="btn-measure-clear" style="display:none; margin-top:8px;">🔄 নতুন পরিমাপ</button>
      </div>
    </div>

'''

final_text = cleaned.replace(target, single_block + target)
with open('web/index.html', 'w', encoding='utf-8') as f:
    f.write(final_text)

print('Updated web/index.html successfully!')
