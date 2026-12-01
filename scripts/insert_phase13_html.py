with open('web/index.html', 'r', encoding='utf-8') as f:
    text = f.read()

target = '    <!-- Interactive Event Schedule Timeline Dock -->'

modals_p13 = '''    <!-- Modal: Dining Token & Live Food Court Queue Tracker -->
    <div class="app-modal" id="modal-dining">
      <div class="modal-card modal-lg">
        <div class="modal-header">
          <div class="modal-title-wrap">
            <span class="modal-icon">🍛</span>
            <div>
              <h3>গ্র্যান্ড কাচ্চি ভোজ ও ডাইনিং টোকেন</h3>
              <p class="modal-subtitle">ঐতিহ্যবাহী কাচ্চি বিরিয়ানি পরিবেশন, ডিজিটাল টোকেন ও লাইভ কিউ ট্র্যাকার</p>
            </div>
          </div>
          <button class="modal-close" data-target="modal-dining">&times;</button>
        </div>
        <div class="modal-body">
          <div class="dining-token-box">
            <div class="token-badge">ডিজিটাল মিল টোকেন</div>
            <div class="token-code-row">
              <span class="token-code" id="dining-token-code">SUN-KACCHI-2026-X08</span>
              <button class="btn-copy-token" id="btn-copy-token">কপি করুন</button>
            </div>
            <p class="token-note">ডাইনিং বুথে এই কোড বা স্ক্রিনশট দেখিয়ে গরম কাচ্চি ও বোরহানি সংগ্রহ করুন।</p>
          </div>
          <div class="queue-status-grid">
            <div class="queue-card open">
              <div class="queue-header">
                <strong>কাচ্চি কাউন্টার ১</strong>
                <span class="q-badge">উন্মুক্ত</span>
              </div>
              <div class="q-time">⏱️ ৩ মিনিট অপেক্ষার সময়</div>
              <div class="q-menu">খাসির কাচ্চি • ডিম • আলু • বোরহানি</div>
            </div>
            <div class="queue-card open">
              <div class="queue-header">
                <strong>কাচ্চি কাউন্টার ২</strong>
                <span class="q-badge">উন্মুক্ত</span>
              </div>
              <div class="q-time">⏱️ ৪ মিনিট অপেক্ষার সময়</div>
              <div class="q-menu">খাসির কাচ্চি • ডিম • আলু • বোরহানি</div>
            </div>
            <div class="queue-card open">
              <div class="queue-header">
                <strong>ডায়েট ও স্পেশাল মিল</strong>
                <span class="q-badge">উন্মুক্ত</span>
              </div>
              <div class="q-time">⏱️ ২ মিনিট অপেক্ষার সময়</div>
              <div class="q-menu">চিকেন রোস্ট • পোলাও • ফ্রেশ সালাদ</div>
            </div>
            <div class="queue-card open">
              <div class="queue-header">
                <strong>ঐতিহ্যবাহী চা ও মিষ্টি কর্নার</strong>
                <span class="q-badge">উন্মুক্ত</span>
              </div>
              <div class="q-time">⏱️ তাৎক্ষণিক পরিবেশন</div>
              <div class="q-menu">মালাই চা • প্রিমিয়াম ফিরনি • জিলাপি</div>
            </div>
          </div>
          <button class="action-btn primary full-width" id="btn-focus-dining" style="margin-top: 14px;">
            🍛 ৩ডি ডাইনিং প্যাভিলিয়নে চলুন
          </button>
        </div>
      </div>
    </div>

    <!-- Modal: Sunvalley Block-C Microclimate & Solar Angle HUD -->
    <div class="app-modal" id="modal-weather">
      <div class="modal-card">
        <div class="modal-header">
          <div class="modal-title-wrap">
            <span class="modal-icon">☀️</span>
            <div>
              <h3>সানভ্যালি আবহাওয়া ও সোলার ট্র্যাক</h3>
              <p class="modal-subtitle">সাঁতারকুল ব্লক-সি মাইক্রোক্লাইমেট ও বাস্তব সূর্য কোণ পরিমাপক</p>
            </div>
          </div>
          <button class="modal-close" data-target="modal-weather">&times;</button>
        </div>
        <div class="modal-body">
          <div class="weather-metrics-grid">
            <div class="weather-box">
              <span class="w-icon">🌡️</span>
              <span class="w-val">২৬°C</span>
              <span class="w-label">বর্তমান তাপমাত্রা (সুখকর)</span>
            </div>
            <div class="weather-box">
              <span class="w-icon">💧</span>
              <span class="w-val">৫৮%</span>
              <span class="w-label">বাতাসের আর্দ্রতা</span>
            </div>
            <div class="weather-box">
              <span class="w-icon">🍃</span>
              <span class="w-val">১৪ কিমি/ঘণ্টা</span>
              <span class="w-label">বাতাসের বেগ (উত্তর-পূর্ব)</span>
            </div>
            <div class="weather-box">
              <span class="w-icon">🌤️</span>
              <span class="w-val">AQI ৮৫</span>
              <span class="w-label">বাতাসের মান (সহনীয়)</span>
            </div>
          </div>
          <div class="solar-track-box">
            <h4>সৌর ট্র্যাকিং ও গোধূলি ক্যালকুলেটর</h4>
            <div class="solar-row">
              <span>সূর্যোদয়: <strong>০৬:০৮ AM</strong></span>
              <span>সূর্যাস্ত (গোল্ডেন আওয়ার): <strong style="color:#f59e0b;">০৫:১৮ PM</strong></span>
            </div>
            <div class="solar-row">
              <span>সোলার অ্যাজিমুথ: <strong>১৯৫° (দক্ষিণ-পশ্চিম)</strong></span>
              <span>ইউভি ইনডেক্স: <strong>৩ (মৃদু)</strong></span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Modal: Geo-Tagged Lost & Found Notice Board -->
    <div class="app-modal" id="modal-lostfound">
      <div class="modal-card modal-lg">
        <div class="modal-header">
          <div class="modal-title-wrap">
            <span class="modal-icon">🔍</span>
            <div>
              <h3>হারানো ও প্রাপ্তি ৩ডি নোটিশ বোর্ড</h3>
              <p class="modal-subtitle">ইভেন্টে হারানো বা কুড়িয়ে পাওয়া জিনিসপত্রের তাৎক্ষণিক অনুসন্ধান</p>
            </div>
          </div>
          <button class="modal-close" data-target="modal-lostfound">&times;</button>
        </div>
        <div class="modal-body">
          <div class="lostfound-layout">
            <div class="lostfound-form-box">
              <h4>নতুন নোটিশ দিন</h4>
              <form id="lostfound-form">
                <div class="form-group">
                  <label>ধরন:</label>
                  <select id="lf-type">
                    <option value="lost">❌ হারিয়ে গেছে (Lost)</option>
                    <option value="found">✅ কুড়িয়ে পাওয়া গেছে (Found)</option>
                  </select>
                </div>
                <div class="form-group">
                  <label>জিনিসের বিবরণ:</label>
                  <input type="text" id="lf-title" required placeholder="উদা: গাড়ির চাবি / কালো রোদচশমা">
                </div>
                <div class="form-group">
                  <label>সম্ভাব্য স্থান:</label>
                  <select id="lf-zone">
                    <option value="kashful">কাশফুল ফটোশুট চত্বর</option>
                    <option value="china_field">চীন ফিল্ড গ্যালারি</option>
                    <option value="dining">ডাইনিং প্যাভিলিয়ন</option>
                    <option value="mosque">আস-সুন্নাহ ওজুখানা</option>
                    <option value="parking">উত্তর পার্কিং</option>
                  </select>
                </div>
                <div class="form-group">
                  <label>যোগাযোগের নম্বর:</label>
                  <input type="text" id="lf-contact" required placeholder="০১৭১১-xxxxxx">
                </div>
                <button type="submit" class="action-btn primary full-width">📢 নোটিশ পোস্ট করুন</button>
              </form>
            </div>
            <div class="lostfound-feed-box">
              <h4>সাম্প্রতিক নোটিশসমূহ (<span id="lf-count">৪</span>টি)</h4>
              <div class="lostfound-items-stream" id="lf-items-stream">
                <!-- Dynamically populated via app.js -->
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

'''

new_text = text.replace(target, modals_p13 + target)
with open('web/index.html', 'w', encoding='utf-8') as f:
    f.write(new_text)

print('Phase 13 modals inserted cleanly!')
