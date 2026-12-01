with open('web/index.html', 'r', encoding='utf-8') as f:
    text = f.read()

target = '    <!-- Interactive Event Schedule Timeline Dock -->'

modals_p14 = '''    <!-- Modal: China Field Cricket Scoreboard & Tournament Bracket -->
    <div class="app-modal" id="modal-cricket">
      <div class="modal-card modal-lg">
        <div class="modal-header">
          <div class="modal-title-wrap">
            <span class="modal-icon">🏏</span>
            <div>
              <h3>চীন ফিল্ড ক্রিকেট টুর্নামেন্ট লাইভ স্কোরবোর্ড</h3>
              <p class="modal-subtitle">১১৫মি x ৮০মি স্পোর্টস অ্যারিনায় ব্যাচ বনাম ব্যাচ মেগা ফাইনাল ম্যাচ</p>
            </div>
          </div>
          <button class="modal-close" data-target="modal-cricket">&times;</button>
        </div>
        <div class="modal-body">
          <div class="cricket-score-banner">
            <div class="match-teams-title">ব্যাচ '০৪ বনাম ব্যাচ '০৮ (গ্র্যান্ড ফাইনাল)</div>
            <div class="cricket-main-score">
              <span class="score-runs">৭৮/৩</span>
              <span class="score-overs">(৫.২ / ৬.০ ওভার)</span>
            </div>
            <div class="cricket-target">টার্গেট: ৯৫ রান • জয়ের জন্য ৪ বলে ১৭ রান প্রয়োজন</div>
            <div class="recent-balls-row">
              <span class="ball dot">১</span>
              <span class="ball four">৪</span>
              <span class="ball wicket">W</span>
              <span class="ball six">৬</span>
              <span class="ball two">২</span>
              <span class="ball current">১</span>
            </div>
          </div>
          <div class="cricket-players-grid">
            <div class="player-card">
              <span class="p-role">স্ট্রাইকার</span>
              <strong>তৌফিক এলাহী ('০৪)</strong>
              <span>৩২* (১২ বল, ৪x৪, ২x৬)</span>
            </div>
            <div class="player-card">
              <span class="p-role">নন-স্ট্রাইকার</span>
              <strong>ইমরান আহমেদ ('০৪)</strong>
              <span>১৯* (৮ বল, ১x৪, ২x৬)</span>
            </div>
            <div class="player-card">
              <span class="p-role">বোলার</span>
              <strong>ডা. তানভীর ('০৮)</strong>
              <span>১.২ ওভার, ১৮/১</span>
            </div>
          </div>
          <div class="tournament-bracket-box">
            <h4>টুর্নামেন্ট ফিক্সচার ও রেজাল্ট</h4>
            <div class="fixture-row">
              <span>সেমিফাইনাল ১: ব্যাচ '০৪ জয়ী (৫ উইকেটে) বনাম ব্যাচ '১২</span>
            </div>
            <div class="fixture-row">
              <span>সেমিফাইনাল ২: ব্যাচ '০৮ জয়ী (১২ রানে) বনাম ব্যাচ '১৬</span>
            </div>
          </div>
          <button class="action-btn primary full-width" id="btn-focus-cricket-pitch" style="margin-top: 14px;">
            🏏 ৩ডি ক্রিকেট মাঠে চলুন
          </button>
        </div>
      </div>
    </div>

    <!-- Modal: Bengali Voice Narrator Audio Guide -->
    <div class="app-modal" id="modal-audioguide">
      <div class="modal-card">
        <div class="modal-header">
          <div class="modal-title-wrap">
            <span class="modal-icon">🎧</span>
            <div>
              <h3>বাংলা ভয়েস অডিও গাইড</h3>
              <p class="modal-subtitle">ভেন্যুর স্থাপত্য ও ইতিহাস শুনুন লাইভ অডিও বর্ণনায়</p>
            </div>
          </div>
          <button class="modal-close" data-target="modal-audioguide">&times;</button>
        </div>
        <div class="modal-body">
          <div class="audioguide-player-box">
            <div class="ag-current-stop-title" id="ag-current-stop-title">স্টপ ১: আস-সুন্নাহ কেন্দ্রীয় মসজিদ কমপ্লেক্স</div>
            <p class="ag-current-text" id="ag-current-text">স্বদেশ সানভ্যালি আবাসন ব্লক-সি তে প্রতিষ্ঠিত আস-সুন্নাহ ফাউন্ডেশনের ৩২ কাঠার ড্রিম প্রজেক্ট। এতে রয়েছে ৪টি ঐতিহ্যবাহী পয়েন্টেড আর্চ, মার্বেল মিহরাব এবং ৪২ মিটার সুউচ্চ মিনার।</p>
            <div class="ag-controls-row">
              <button class="ag-btn" id="btn-ag-prev" title="পূর্ববর্তী স্টপ">⏮️ পূর্ববর্তী</button>
              <button class="ag-btn play" id="btn-ag-play" title="প্লে / পজ">🔊 শুনুন</button>
              <button class="ag-btn" id="btn-ag-next" title="পরবর্তী স্টপ">পরবর্তী ⏭️</button>
            </div>
          </div>
          <div class="ag-stops-list">
            <div class="ag-stop-item active" data-stop="0">১. আস-সুন্নাহ কেন্দ্রীয় মসজিদ ও ৩২ কাঠা প্রকল্প</div>
            <div class="ag-stop-item" data-stop="1">২. মাদরাসাতুস সুন্নাহ ও ইসলামিক গবেষণা কমপ্লেক্স</div>
            <div class="ag-stop-item" data-stop="2">৩. ঐতিহ্যবাহী প্রমোনাড ও কাচ্চি ডাইনিং ভ্যান</div>
            <div class="ag-stop-item" data-stop="3">৪. চীন ফিল্ড ১১৫মি x ৮০মি স্পোর্টস অ্যারিনা</div>
            <div class="ag-stop-item" data-stop="4">৫. উত্তর-পূর্ব শুভ্র কাশবন চত্বর</div>
          </div>
        </div>
      </div>
    </div>

'''

new_text = text.replace(target, modals_p14 + target)
with open('web/index.html', 'w', encoding='utf-8') as f:
    f.write(new_text)

print('Phase 14 modals inserted cleanly!')
