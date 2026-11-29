// NyayaVaani Frontend Interactive Engine

// Auto-redirect 0.0.0.0 to localhost so Chrome enables microphone permissions (getUserMedia)
if (window.location.hostname === '0.0.0.0') {
  window.location.hostname = 'localhost';
}

// =========================================================================
// FULL-SCREEN MULTILINGUAL PRELOADER (GREETINGS REVEAL BEFORE OPENING)
// =========================================================================
(function initGreetingsPreloader() {
  // 9 Distinct Regional Indic Scripts + English + Title Finale (Strictly 1 greeting per unique script)
  const greetings = [
    'Hello',            // 1. English
    'నమస్కారం',        // 2. Telugu (తెలుగు)
    'नमस्ते',           // 3. Hindi (हिन्दी - Devanagari)
    'வணக்கம்',          // 4. Tamil (தமிழ்)
    'ನಮಸ್ಕಾರ',         // 5. Kannada (ಕನ್ನಡ)
    'নমস্কার',          // 6. Bengali (বাংলা)
    'નમસ્તે',           // 7. Gujarati (ગુજરાતી)
    'ਸਤਿ ਸ਼੍ਰੀ ਅਕਾਲ',     // 8. Punjabi (ਪੰਜਾਬੀ - Gurmukhi)
    'നമസ്കാരം',        // 9. Malayalam (മലയാളം)
    'NyayaVaani • न्यायवाणी' // 10. Title Finale
  ];

  let index = 1; // Starts at 1 because 'Hello' is already shown on initial paint
  let intervalId = null;
  let isHiding = false;

  function dismissPreloader() {
    if (isHiding) return;
    isHiding = true;
    if (intervalId) clearInterval(intervalId);
    
    const container = document.getElementById('greetingsContainer');
    if (!container) return;

    container.classList.add('hide');
    container.addEventListener('animationend', () => {
      container.classList.add('hidden');
      document.body.style.overflow = '';
    }, { once: true });
  }

  function startSequence() {
    const textEl = document.getElementById('greetings-text');
    const container = document.getElementById('greetingsContainer');
    if (!textEl || !container) return;

    document.body.style.overflow = 'hidden';

    // Click anywhere on preloader screen to skip immediately
    container.addEventListener('click', dismissPreloader);

    function changeGreeting() {
      if (index >= greetings.length) {
        dismissPreloader();
        return;
      }
      textEl.style.opacity = '0';
      textEl.style.transform = 'translateY(4px)';
      setTimeout(() => {
        if (index < greetings.length) {
          textEl.textContent = greetings[index];
          textEl.style.opacity = '1';
          textEl.style.transform = 'translateY(0)';
          index++;
          if (index >= greetings.length) {
            // Once the final title displays, pause 350ms then slide up
            setTimeout(dismissPreloader, 350);
          }
        }
      }, 90);
    }

    // Start cycling through the Indian languages sequentially
    intervalId = setInterval(changeGreeting, 210);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', startSequence);
  } else {
    startSequence();
  }
})();

let isRecording = false;
let isLiveCall = false;
let mediaRecorder = null;
let speechRecognizer = null;
let liveCapturedSpeech = "";
let accumulatedDeposition = "";
let currentTurnSpeech = "";
let recordedAudioChunks = [];
let audioContext = null;
let currentComplaintId = "NV-BNS-2026-AP8921";
let activePreset = "case1_digital_arrest";
let waveformAnimId = null;
let liveClockInterval = null;
let recordingDurationSeconds = 0;
let recordingTimerInterval = null;
let currentSpeechLang = 'te-IN'; // Default Telugu speech recognition

window.setSpeechLang = function(langCode) {
  currentSpeechLang = langCode;
  document.querySelectorAll('.mic-lang-chip').forEach(btn => {
    btn.classList.toggle('active', btn.getAttribute('onclick')?.includes(langCode));
  });
  const label = document.getElementById('citizenMicLabel');
  if (label && !isRecording) {
    if (langCode === 'te-IN') label.innerText = "Tap & Speak (మాట్లాడండి)";
    else if (langCode === 'hi-IN') label.innerText = "Tap & Speak (माइक दबाएं)";
    else label.innerText = "Tap & Speak (Speak Issue)";
  }
};

// Forensic Indian Standard Time (IST) Formatters
function formatISTTime(date = new Date()) {
  return date.toLocaleTimeString('en-IN', {
    timeZone: 'Asia/Kolkata',
    hour12: false,
    hour: '2-digit',
    minute: '2-digit',
    second: '2-digit'
  });
}

function formatISTDateTime(date = new Date()) {
  const options = {
    timeZone: 'Asia/Kolkata',
    day: '2-digit',
    month: 'short',
    year: 'numeric',
    hour: '2-digit',
    minute: '2-digit',
    second: '2-digit',
    hour12: false
  };
  return date.toLocaleString('en-IN', options) + ' IST';
}

function initLiveClock() {
  const clockText = document.getElementById('liveClockText');
  if (!clockText) return;
  function tick() {
    clockText.innerText = `${formatISTTime()} IST`;
  }
  tick();
  if (liveClockInterval) clearInterval(liveClockInterval);
  liveClockInterval = setInterval(tick, 1000);
}

// Ensure initialization runs whether DOM is already ready or loading
function init() {
  console.log("NyayaVaani initializing...");
  try {
    if (window.lucide) {
      lucide.createIcons();
    }
  } catch (err) {
    console.warn("Lucide icons warning:", err);
  }
  
  initLiveClock();
  initWaveform();
  initMultilingualRotator();
  bindEvents();
  console.log("NyayaVaani events bound successfully.");
}

// View Mode Switching: Citizen View vs Police Thana & AI Backend
window.switchView = function(mode) {
  const citizenSection = document.getElementById('citizenViewSection');
  const backendSection = document.getElementById('backendViewSection');
  const headerBadges = document.getElementById('backendHeaderBadges');
  const emergencyPill = document.getElementById('citizenEmergencyPill');
  const btnCitizen = document.getElementById('btnCitizenView');
  const btnBackend = document.getElementById('btnBackendView');

  if (mode === 'citizen') {
    if (citizenSection) citizenSection.classList.remove('hidden');
    if (backendSection) backendSection.classList.add('hidden');
    if (headerBadges) headerBadges.classList.add('hidden');
    if (emergencyPill) emergencyPill.classList.remove('hidden');
    if (btnCitizen) btnCitizen.classList.add('active');
    if (btnBackend) btnBackend.classList.remove('active');
  } else {
    if (citizenSection) citizenSection.classList.add('hidden');
    if (backendSection) backendSection.classList.remove('hidden');
    if (headerBadges) headerBadges.classList.remove('hidden');
    if (emergencyPill) emergencyPill.classList.add('hidden');
    if (btnCitizen) btnCitizen.classList.remove('active');
    if (btnBackend) btnBackend.classList.add('active');
  }
  try {
    if (window.lucide) lucide.createIcons();
  } catch (e) {}
};

// Multilingual Fast-Skipping Citizen Welcome Rotator
const WELCOME_GREETINGS = [
  {
    lang: "English",
    code: "en",
    tag: "ENGLISH",
    headline: "Welcome to NyayaVaani — Speak your emergency complaint in your mother tongue.",
    subline: "Zero typing, zero legal jargon. Just speak as you would to a neighbor, and let AI protect you under BNS 2023."
  },
  {
    lang: "తెలుగు (Telugu)",
    code: "te",
    tag: "TELUGU • తెలుగు",
    headline: "న్యాయవాణికి స్వాగతం — మీ సమస్యను మీ మాతృభాషలోనే నేరుగా చెప్పండి.",
    subline: "టైప్ చేయాల్సిన అవసరం లేదు. మీ ప్రాంతీయ భాషలోనే ధైర్యంగా మాట్లాడండి, BNS 2023 చట్ట ప్రకారం తక్షణ న్యాయం పొందండి."
  },
  {
    lang: "हिन्दी (Hindi)",
    code: "hi",
    tag: "HINDI • हिन्दी",
    headline: "न्यायवाणी में आपका स्वागत है — अपनी आपातकालीन शिकायत अपनी मातृभाषा में दर्ज करें।",
    subline: "बिना किसी कानूनी झंझट या टाइपिंग के, सीधे अपनी बोली में बोलें। BNS 2023 के तहत तुरंत FIR और सहायता पाएं।"
  },
  {
    lang: "मराठी (Marathi)",
    code: "mr",
    tag: "MARATHI • मराठी",
    headline: "न्यायवाणीमध्ये आपले स्वागत आहे — आपली तक्रार आपल्या स्वतःच्या भाषेत थेट सांगा.",
    subline: "कोणतेही टायपिंग नाही. साध्या सोप्या भाषेत बोला, BNS 2023 अंतर्गत त्वरित कायदेशीर संरक्षण आणि FIR मिळवा."
  },
  {
    lang: "தமிழ் (Tamil)",
    code: "ta",
    tag: "TAMIL • தமிழ்",
    headline: "நியாயவாணிக்கு நல்வரவு — உங்கள் அவசர புகாரை உங்கள் தாய்மொழியிலேயே பேசுங்கள்.",
    subline: "எழுத்துப் பதிவு தேவையில்லை. உங்கள் இயல்பான மொழியில் பேசுங்கள், BNS 2023 சட்டப்படி உடனடி தீர்வு பெறுங்கள்."
  },
  {
    lang: "ಕನ್ನಡ (Kannada)",
    code: "kn",
    tag: "KANNADA • ಕನ್ನಡ",
    headline: "ನ್ಯಾಯವಾಣಿಗೆ ಸುಸ್ವಾಗತ — ನಿಮ್ಮ ತುರ್ತು ದೂರನ್ನು ನಿಮ್ಮ ಮಾತೃಭಾಷೆಯಲ್ಲೇ ಧ್ವನಿಯ ಮೂಲಕ ತಿಳಿಸಿ.",
    subline: "ಟೈಪಿಂಗ್ ಅಗತ್ಯವಿಲ್ಲ. ಸಾಮಾನ್ಯ ಭಾಷೆಯಲ್ಲಿ ಮಾತನಾಡಿ, BNS 2023 ರ ಅಡಿಯಲ್ಲಿ ತಕ್ಷಣದ ರಕ್ಷಣೆ ಮತ್ತು FIR ಪಡೆಯಿರಿ."
  },
  {
    lang: "বাংলা (Bengali)",
    code: "bn",
    tag: "BENGALI • বাংলা",
    headline: "ন্যায়বাণীতে আপনাকে স্বাগতম — আপনার অভিযোগ সরাসরি নিজের মাতৃভাষায় জানান।",
    subline: "কোনো টাইপিং বা জটিলতা ছাড়াই সরাসরি কথা বলুন, এবং BNS 2023 এর আওতায় তাৎক্ষণিক আইনি সুরক্ষা পান।"
  },
  {
    lang: "ગુજરાતી (Gujarati)",
    code: "gu",
    tag: "GUJARATI • ગુજરાતી",
    headline: "ન્યાયવાણીમાં આપનું હાર્દિક સ્વાગત છે — તમારી ફરિયાદ તમારી માતૃભાષામાં મુક્તપણે જણાવો.",
    subline: "કોઈ જટિલ કાગળકામ નહીં. સહજ રીતે વાત કરો અને BNS 2023 કાયદા હેઠળ તુરંત જ FIR અને સુરક્ષા મેળવો."
  }
];

let currentLangIdx = 0;
let rotatorTimer = null;

function setGreeting(idx, animate = true) {
  currentLangIdx = (idx + WELCOME_GREETINGS.length) % WELCOME_GREETINGS.length;
  const item = WELCOME_GREETINGS[currentLangIdx];
  const headlineEl = document.getElementById('welcomeHeadline');
  const sublineEl = document.getElementById('welcomeSubline');
  const langTagEl = document.getElementById('currentLangTag');
  
  if (!headlineEl || !sublineEl) return;

  if (animate) {
    headlineEl.classList.add('fade-out');
    sublineEl.style.opacity = '0.3';
    setTimeout(() => {
      headlineEl.textContent = item.headline;
      sublineEl.textContent = item.subline;
      if (langTagEl) langTagEl.textContent = item.tag;
      
      headlineEl.classList.remove('fade-out');
      headlineEl.classList.add('fade-in');
      sublineEl.style.opacity = '1';
      setTimeout(() => headlineEl.classList.remove('fade-in'), 250);
    }, 200);
  } else {
    headlineEl.textContent = item.headline;
    sublineEl.textContent = item.subline;
    if (langTagEl) langTagEl.textContent = item.tag;
  }

  // Update mini pill active state
  document.querySelectorAll('.lang-mini-pill').forEach((pill, i) => {
    if (i === currentLangIdx) {
      pill.classList.add('active');
    } else {
      pill.classList.remove('active');
    }
  });
}

function nextGreeting() {
  setGreeting(currentLangIdx + 1, true);
}

function initMultilingualRotator() {
  const banner = document.getElementById('welcomeHeroBanner');
  if (!banner) return;

  // Auto-skip every 1.8 seconds (fast skipping across Indian languages)
  if (rotatorTimer) clearInterval(rotatorTimer);
  rotatorTimer = setInterval(nextGreeting, 1800);

  // Click on language pill to immediately select that language and reset interval
  document.querySelectorAll('.lang-mini-pill').forEach(pill => {
    pill.addEventListener('click', (e) => {
      e.stopPropagation();
      const idx = parseInt(pill.getAttribute('data-lang-idx') || '0', 10);
      setGreeting(idx, true);
      clearInterval(rotatorTimer);
      rotatorTimer = setInterval(nextGreeting, 2500); // give 2.5s pause after manual click
    });
  });

  // Clicking on banner rotates to next
  banner.addEventListener('click', (e) => {
    if (e.target.closest('.lang-mini-pill')) return;
    nextGreeting();
    clearInterval(rotatorTimer);
    rotatorTimer = setInterval(nextGreeting, 1800);
  });
}

if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', init);
} else {
  // DOM already loaded (common on fast local servers)
  init();
}

// Canvas Waveform Animation
function initWaveform() {
  const canvas = document.getElementById('waveformCanvas');
  const canvasCitizen = document.getElementById('waveformCanvasCitizen');
  if (!canvas && !canvasCitizen) return;
  
  const ctx = canvas ? canvas.getContext('2d') : null;
  const ctxCitizen = canvasCitizen ? canvasCitizen.getContext('2d') : null;
  let phase = 0;

  function renderWave() {
    if (ctx && canvas) {
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      ctx.lineWidth = 2;
      ctx.strokeStyle = '#38bdf8';
      ctx.beginPath();

      const midY = canvas.height / 2;
      const points = 60;
      const step = canvas.width / points;

      for (let i = 0; i <= points; i++) {
        const x = i * step;
        const amp = isRecording ? 18 : 6;
        const noise = (Math.sin(phase + i * 0.4) + Math.cos(phase * 1.5 + i * 0.2)) * amp;
        const y = midY + noise * (Math.sin(i / points * Math.PI));

        if (i === 0) ctx.moveTo(x, y);
        else ctx.lineTo(x, y);
      }
      ctx.stroke();
    }

    if (ctxCitizen && canvasCitizen) {
      ctxCitizen.clearRect(0, 0, canvasCitizen.width, canvasCitizen.height);
      ctxCitizen.lineWidth = 2;
      ctxCitizen.strokeStyle = isRecording ? '#DC2626' : '#B45309';
      ctxCitizen.beginPath();

      const midY2 = canvasCitizen.height / 2;
      const points2 = 40;
      const step2 = canvasCitizen.width / points2;

      for (let i = 0; i <= points2; i++) {
        const x = i * step2;
        const amp2 = isRecording ? 14 : 4;
        const noise2 = (Math.sin(phase + i * 0.4) + Math.cos(phase * 1.5 + i * 0.2)) * amp2;
        const y = midY2 + noise2 * (Math.sin(i / points2 * Math.PI));

        if (i === 0) ctxCitizen.moveTo(x, y);
        else ctxCitizen.lineTo(x, y);
      }
      ctxCitizen.stroke();
    }

    phase += 0.12;
    waveformAnimId = requestAnimationFrame(renderWave);
  }
  renderWave();
}

function bindEvents() {
  // Citizen View Mic Button
  const btnCitizenMic = document.getElementById('btnCitizenMic');
  if (btnCitizenMic) {
    btnCitizenMic.addEventListener('click', (e) => {
      e.preventDefault();
      if (!isRecording) {
        startMicRecording();
      } else {
        stopMicRecording();
      }
    });
  }

  // Live Mic Recording (Backend View)
  const btnRecordMic = document.getElementById('btnRecordMic');
  const btnStopRecord = document.getElementById('btnStopRecord');

  if (btnRecordMic) {
    btnRecordMic.addEventListener('click', (e) => {
      e.preventDefault();
      startMicRecording();
    });
  }
  
  if (btnStopRecord) {
    btnStopRecord.addEventListener('click', (e) => {
      e.preventDefault();
      stopMicRecording();
    });
  }

  // Play TTS guidance
  const btnPlayTTS = document.getElementById('btnPlayTTS');
  if (btnPlayTTS) {
    btnPlayTTS.addEventListener('click', (e) => {
      e.preventDefault();
      playTTSGuidance();
    });
  }
}

// Toggle Preset Selection (Select if inactive, Deselect if already active)
window.togglePreset = function(presetKey) {
  if (activePreset === presetKey) {
    deselectPreset();
  } else {
    selectPreset(presetKey, true);
  }
};

// Deselect Preset / Return to Empty Ready State
window.deselectPreset = function() {
  activePreset = null;
  isLiveCall = false;

  // Remove active styling from all cards
  document.querySelectorAll('.preset-card').forEach(c => c.classList.remove('active'));
  document.querySelectorAll('.citizen-case-card').forEach(c => c.classList.remove('active'));

  // Reset Citizen View to awaiting state
  const awaitingCard = document.getElementById('citizenAwaitingCard');
  const resultCard = document.getElementById('citizenResultCard');
  if (awaitingCard) awaitingCard.classList.remove('hidden');
  if (resultCard) resultCard.classList.add('hidden');

  // Reset Backend View status
  const statusBanner = document.getElementById('callStatusBanner');
  const statusText = document.getElementById('callStatusText');
  const callerName = document.getElementById('displayCallerName');
  const noiseLevel = document.getElementById('callNoiseLevel');

  if (statusText) statusText.innerText = "Ready for Telephonic Distress Call";
  if (statusBanner) statusBanner.style.color = "var(--text-muted)";
  if (callerName) callerName.innerText = "Citizen Telephonic Line Idle";
  if (noiseLevel) noiseLevel.innerText = "0 dB (Clean)";
};

// Preset selection & processing
window.selectPreset = async function(presetKey, runExecution = true) {
  isLiveCall = false;
  activePreset = presetKey;
  
  // Sync active states across both views
  document.querySelectorAll('.preset-card').forEach(c => c.classList.remove('active'));
  document.querySelectorAll('.citizen-case-card').forEach(c => c.classList.remove('active'));
  
  const activeBackendCard = document.querySelector(`.preset-card[data-preset="${presetKey}"]`);
  if (activeBackendCard) activeBackendCard.classList.add('active');

  const activeCitizenCard = document.querySelector(`.citizen-case-card[data-preset="${presetKey}"]`);
  if (activeCitizenCard) activeCitizenCard.classList.add('active');

  const statusBanner = document.getElementById('callStatusBanner');
  const statusText = document.getElementById('callStatusText');
  const callerName = document.getElementById('displayCallerName');
  const noiseLevel = document.getElementById('callNoiseLevel');

  if (presetKey === "case1_digital_arrest") {
    if (callerName) callerName.innerText = "Ramesh Kumar (Citizen)";
    if (noiseLevel) noiseLevel.innerText = "8.4 dB Noise (Traffic/Phone Static)";
  } else if (presetKey === "case2_telugu_land_extortion") {
    if (callerName) callerName.innerText = "Ramayya (Farmer, Warangal)";
    if (noiseLevel) noiseLevel.innerText = "11.2 dB Noise (Tractor/Wind)";
  } else {
    if (callerName) callerName.innerText = "Rahul Verma (Student)";
    if (noiseLevel) noiseLevel.innerText = "14.5 dB Noise (Cellular Handset)";
  }

  if (runExecution) {
    if (statusText) statusText.innerText = "Connecting telephonic line & analyzing with Prisma v3.0...";
    if (statusBanner) statusBanner.style.color = "#fbbf24";

    try {
      const response = await fetch('/api/call/process-preset', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ preset_key: presetKey })
      });
      const data = await response.json();
      if (data.success) {
        updateDashboard(data);
        if (statusText) statusText.innerText = "Incident Triaged & Official FIR Ready";
        if (statusBanner) statusBanner.style.color = "#34d399";
      }
    } catch (e) {
      console.error("Error processing preset:", e);
      if (statusText) statusText.innerText = "Error processing call";
      if (statusBanner) statusBanner.style.color = "#f87171";
    }
  }
};

// Update dashboard with real backend data
function updateDashboard(data) {
  currentComplaintId = data.complaint_id;

  // 1. STT Transcript & Translation (Backend)
  const sttTranscript = document.getElementById('sttTranscript');
  const sttTranslation = document.getElementById('sttTranslation');
  const dialectBadge = document.getElementById('dialectBadge');

  if (sttTranscript) sttTranscript.innerText = `"${data.prisma_stt.transcript_codemix}"`;
  if (sttTranslation) sttTranslation.innerHTML = `<b>Certified Thana Translation:</b> "${data.prisma_stt.transcript_en}"`;
  if (dialectBadge) dialectBadge.innerText = data.call_telemetry.detected_lang;

  // 2. Evon Reasoning (Backend)
  const evon = data.evon_reasoning;
  const crimeType = document.getElementById('crimeType');
  const amountAtStake = document.getElementById('amountAtStake');
  const jurisdictionVal = document.getElementById('jurisdictionVal');
  const emergencyTier = document.getElementById('emergencyTier');

  if (crimeType) crimeType.innerText = evon.incident_type;
  if (amountAtStake) amountAtStake.innerText = evon.extracted_facts.amount_at_stake || "N/A";
  if (jurisdictionVal) jurisdictionVal.innerText = evon.extracted_facts.jurisdiction_type;
  if (emergencyTier) emergencyTier.innerText = evon.emergency_tier;

  // Legal Sections List, Retrieval Source & Confidence Badges
  const confRaw = typeof evon.confidence === 'number' ? evon.confidence : 0.95;
  const confPct = Math.round(confRaw > 1 ? confRaw : confRaw * 100);
  const isRetrieved = (evon.source === 'statutory_retrieval');

  const legalSourceBadge = document.getElementById('legalSourceBadge');
  if (legalSourceBadge) {
    legalSourceBadge.className = `source-badge ${isRetrieved ? 'verified' : 'indicative'}`;
    legalSourceBadge.innerHTML = isRetrieved
      ? `<i data-lucide="database"></i> Verified BNS Statutory Retrieval`
      : `<i data-lucide="tag"></i> Indicative (Rule-Based Triage)`;
  }

  const legalConfidenceBadge = document.getElementById('legalConfidenceBadge');
  if (legalConfidenceBadge) {
    const isHigh = confPct >= 88;
    legalConfidenceBadge.className = `confidence-badge ${isHigh ? 'high' : 'indicative'}`;
    legalConfidenceBadge.innerHTML = `<i data-lucide="${isHigh ? 'shield-check' : 'alert-circle'}"></i> ${confPct}% Confidence`;
  }

  const disclaimerText = document.getElementById('disclaimerText');
  if (disclaimerText && evon.disclaimer) {
    disclaimerText.innerText = evon.disclaimer;
  }

  const sectionsList = document.getElementById('sectionsList');
  if (sectionsList) {
    sectionsList.innerHTML = '';
    evon.legal_sections.forEach(sec => {
      const isSecGrounded = sec.source === 'retrieved_statutory_text' || isRetrieved;
      const groundingPill = isSecGrounded
        ? `<span class="sec-grounding-pill retrieved"><i data-lucide="check"></i> Statutory Grounded</span>`
        : `<span class="sec-grounding-pill indicative">Indicative Match</span>`;

      let quoteHtml = '';
      if (sec.statutory_text) {
        quoteHtml = `<div class="sec-statutory-quote">"${sec.statutory_text}"</div>`;
      }

      const item = document.createElement('div');
      item.className = 'section-item';
      item.innerHTML = `
        <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:4px;">
          <div class="sec-badge">${sec.section} ${groundingPill}</div>
          <span style="font-size:0.68rem;color:#64748b;font-weight:600;">${sec.penalty || ''}</span>
        </div>
        <div class="sec-desc"><b>${sec.title}</b> - ${sec.relevance}</div>
        ${quoteHtml}
      `;
      sectionsList.appendChild(item);
    });
  }

  // 3. Timbre TTS (Backend)
  const ttsPreviewText = document.getElementById('ttsPreviewText');
  const voicePersonaTag = document.getElementById('voicePersonaTag');

  if (ttsPreviewText) ttsPreviewText.innerText = `"${evon.timbre_voice_script}"`;
  if (voicePersonaTag) {
    voicePersonaTag.innerText = activePreset.includes('telugu') 
      ? "Voice: Kavya (Telugu Regional)" 
      : "Voice: Nalini (Hindi Regional)";
  }

  // 4. FIR Download (Backend)
  const complaintCode = document.getElementById('complaintCode');
  const btnDownload = document.getElementById('btnDownloadPDF');

  if (complaintCode) complaintCode.innerText = `#${currentComplaintId}`;
  if (btnDownload) btnDownload.href = data.pdf_download_url;

  const displayCallerName = document.getElementById('displayCallerName');
  if (displayCallerName && isLiveCall) {
    displayCallerName.innerText = "Live Citizen Caller (Verified Line)";
  }

  // 5. Update Citizen View UI
  const awaitingCard = document.getElementById('citizenAwaitingCard');
  const resultCard = document.getElementById('citizenResultCard');
  if (awaitingCard) awaitingCard.classList.add('hidden');
  if (resultCard) resultCard.classList.remove('hidden');

  const citizenIncidentTitle = document.getElementById('citizenIncidentTitle');
  const citizenThanaInfo = document.getElementById('citizenThanaInfo');
  const citizenActionTaken = document.getElementById('citizenActionTaken');
  const citizenCallerId = document.getElementById('citizenCallerId');
  const citizenReportTimestamp = document.getElementById('citizenReportTimestamp');
  const citizenSpokenSummary = document.getElementById('citizenSpokenSummary');
  const citizenAudioQuote = document.getElementById('citizenAudioQuote');
  const btnCitizenDownloadPDF = document.getElementById('btnCitizenDownloadPDF');

  const citizenResultBadge = document.getElementById('citizenResultBadge');
  if (citizenResultBadge) {
    if (evon.emergency_tier && evon.emergency_tier.includes('INFO')) {
      citizenResultBadge.innerHTML = '<i data-lucide="info"></i> General Voice Query / Non-Emergency';
      citizenResultBadge.style.background = '#FEF3C7';
      citizenResultBadge.style.color = '#92400E';
      citizenResultBadge.style.border = '1px solid #FCD34D';
    } else {
      citizenResultBadge.innerHTML = '<i data-lucide="shield-check"></i> Official Police FIR Ready';
      citizenResultBadge.style.background = '';
      citizenResultBadge.style.color = '';
      citizenResultBadge.style.border = '';
    }
  }

  const citizenConfidenceBadge = document.getElementById('citizenConfidenceBadge');
  if (citizenConfidenceBadge) {
    const isHigh = confPct >= 88;
    citizenConfidenceBadge.className = `result-badge-confidence ${isHigh ? '' : 'indicative'}`;
    citizenConfidenceBadge.innerHTML = `<i data-lucide="${isHigh ? 'check-circle-2' : 'alert-circle'}"></i> ${confPct}% Confidence (${isRetrieved ? 'Verified BNS' : 'Indicative'})`;
  }

  if (citizenIncidentTitle) citizenIncidentTitle.innerText = evon.incident_type;
  if (citizenThanaInfo) {
    citizenThanaInfo.innerText = `${evon.extracted_facts.jurisdiction_type} • Docket #${currentComplaintId}`;
  }
  if (citizenActionTaken) {
    if (evon.emergency_tier === 'CRITICAL') {
      citizenActionTaken.innerText = 'Golden Hour Account Freezing Notice Prepared';
    } else if (evon.emergency_tier && evon.emergency_tier.includes('INFO')) {
      citizenActionTaken.innerText = 'Line Verified • Ready for Citizen Statement';
    } else {
      citizenActionTaken.innerText = 'Immediate Jurisdictional Police Dispatch Initiated';
    }
  }
  if (citizenCallerId) {
    if (isLiveCall) {
      citizenCallerId.innerText = "+91 98765 11223 (Live Caller - Verified)";
    } else {
      citizenCallerId.innerText = activePreset.includes('telugu')
        ? "+91 94401 23456 (Ramayya, Warangal)"
        : (activePreset.includes('upi') ? "+91 98200 11223 (Rahul Verma)" : "+91 99887 76655 (Ramesh Kumar)");
    }
  }
  if (citizenReportTimestamp) {
    if (data.call_telemetry && data.call_telemetry.timestamp) {
      citizenReportTimestamp.innerText = data.call_telemetry.timestamp;
    } else {
      citizenReportTimestamp.innerText = formatISTDateTime();
    }
  }
  if (citizenSpokenSummary) {
    citizenSpokenSummary.innerText = data.prisma_stt.transcript_en || data.prisma_stt.transcript_codemix;
  }
  if (citizenAudioQuote) {
    citizenAudioQuote.innerText = evon.timbre_voice_script;
  }
  if (btnCitizenDownloadPDF) {
    btnCitizenDownloadPDF.href = data.pdf_download_url;
  }

  try {
    if (window.lucide) {
      lucide.createIcons();
    }
  } catch (err) {}
}

// Mic Recording Handling
async function startMicRecording() {
  if (window.location.hostname === '0.0.0.0') {
    window.location.hostname = 'localhost';
    return;
  }

  if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
    alert("Microphone is blocked by Chrome on 0.0.0.0. Please open http://localhost:8000 or https://nyayavaani-mify.onrender.com (Redirecting now...)");
    window.location.hostname = 'localhost';
    return;
  }

  try {
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    mediaRecorder = new MediaRecorder(stream);
    recordedAudioChunks = [];

    mediaRecorder.ondataavailable = e => {
      if (e.data.size > 0) recordedAudioChunks.push(e.data);
    };

    mediaRecorder.onstop = uploadRecordedAudio;
    mediaRecorder.start();

    // Start live speech recognizer in browser to transcribe user's actual words
    currentTurnSpeech = "";
    if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {
      try {
        const SpeechRec = window.SpeechRecognition || window.webkitSpeechRecognition;
        speechRecognizer = new SpeechRec();
        speechRecognizer.continuous = true;
        speechRecognizer.interimResults = true;
        speechRecognizer.lang = currentSpeechLang; // te-IN (Telugu), hi-IN (Hindi), or en-IN (English)
        speechRecognizer.onresult = (ev) => {
          let str = "";
          for (let i = 0; i < ev.results.length; i++) {
            str += ev.results[i][0].transcript + " ";
          }
          currentTurnSpeech = str.trim();
          liveCapturedSpeech = accumulatedDeposition ? `${accumulatedDeposition} • ${currentTurnSpeech}` : currentTurnSpeech;
          console.log("Real-time spoken words:", currentTurnSpeech);
          const citizenMicLabel = document.getElementById('citizenMicLabel');
          if (citizenMicLabel && currentTurnSpeech) {
            citizenMicLabel.innerText = `"${currentTurnSpeech.slice(-25)}" (Tap to Stop)`;
          }
        };
        speechRecognizer.onerror = (err) => console.log("SpeechRec notice:", err);
        speechRecognizer.start();
      } catch (recErr) {
        console.warn("Speech recognition notice:", recErr);
      }
    }

    isRecording = true;

    // Start Live Recording Elapsed Duration Timer
    recordingDurationSeconds = 0;
    if (recordingTimerInterval) clearInterval(recordingTimerInterval);
    recordingTimerInterval = setInterval(() => {
      recordingDurationSeconds++;
      const m = String(Math.floor(recordingDurationSeconds / 60)).padStart(2, '0');
      const s = String(recordingDurationSeconds % 60).padStart(2, '0');
      
      const citizenRecStatus = document.getElementById('citizenRecStatus');
      if (citizenRecStatus) {
        citizenRecStatus.innerHTML = `<span class="rec-dot"></span><span class="rec-text">Recording Live: ${m}:${s} (IST) • Tap to Stop</span>`;
      }
      const callDuration = document.getElementById('callDuration');
      if (callDuration) {
        callDuration.innerText = `${m}:${s}`;
      }
    }, 1000);

    // Backend controls
    const btnRecord = document.getElementById('btnRecordMic');
    const btnStop = document.getElementById('btnStopRecord');
    if (btnRecord) btnRecord.classList.add('hidden');
    if (btnStop) btnStop.classList.remove('hidden');

    // Citizen controls
    const btnCitizenMic = document.getElementById('btnCitizenMic');
    const citizenRecStatus = document.getElementById('citizenRecStatus');
    const citizenMicLabel = document.getElementById('citizenMicLabel');
    if (btnCitizenMic) btnCitizenMic.classList.add('recording');
    if (citizenRecStatus) {
      citizenRecStatus.classList.remove('hidden');
      citizenRecStatus.innerHTML = `<span class="rec-dot"></span><span class="rec-text">Recording Live: 00:00 (IST) • Tap to Stop</span>`;
    }
    if (citizenMicLabel && !liveCapturedSpeech) citizenMicLabel.innerText = "Listening... Tap to End";

    const callStatusText = document.getElementById('callStatusText');
    const callStatusBanner = document.getElementById('callStatusBanner');
    if (callStatusText) callStatusText.innerText = "Streaming live telephonic audio to Prisma v3.0...";
    if (callStatusBanner) callStatusBanner.style.color = "#ef4444";
  } catch (err) {
    alert("Microphone access denied or unavailable: " + err.message);
  }
}

function stopMicRecording() {
  if (recordingTimerInterval) {
    clearInterval(recordingTimerInterval);
    recordingTimerInterval = null;
  }

  if (mediaRecorder && mediaRecorder.state !== 'inactive') {
    mediaRecorder.stop();
  }
  if (speechRecognizer) {
    try { speechRecognizer.stop(); } catch (e) {}
  }
  isRecording = false;

  // Backend controls
  const btnRecord = document.getElementById('btnRecordMic');
  const btnStop = document.getElementById('btnStopRecord');
  if (btnRecord) btnRecord.classList.remove('hidden');
  if (btnStop) btnStop.classList.add('hidden');

  // Citizen controls
  const btnCitizenMic = document.getElementById('btnCitizenMic');
  const citizenRecStatus = document.getElementById('citizenRecStatus');
  const citizenMicLabel = document.getElementById('citizenMicLabel');
  if (btnCitizenMic) btnCitizenMic.classList.remove('recording');
  if (citizenRecStatus) citizenRecStatus.classList.add('hidden');
  if (citizenMicLabel) citizenMicLabel.innerText = "Analyzing Your Statement with AI...";

  const callStatusText = document.getElementById('callStatusText');
  const callStatusBanner = document.getElementById('callStatusBanner');
  if (callStatusText) callStatusText.innerText = "Analyzing live call with Gemini 2.5 Flash...";
  if (callStatusBanner) callStatusBanner.style.color = "#fbbf24";
}

async function uploadRecordedAudio() {
  const audioBlob = new Blob(recordedAudioChunks, { type: 'audio/wav' });
  const formData = new FormData();
  formData.append('audio', audioBlob, 'live_telephonic_call.wav');
  formData.append('caller_name', 'Live Citizen Caller');
  formData.append('caller_phone', '+91 99887 76655');
  formData.append('selected_lang', currentSpeechLang);

  // Attach the current turn speech and previous history to preserve all deposition facts
  const textToSend = currentTurnSpeech || liveCapturedSpeech;
  if (textToSend && textToSend.trim()) {
    formData.append('spoken_text', textToSend.trim());
  }
  if (accumulatedDeposition && accumulatedDeposition.trim()) {
    formData.append('history', accumulatedDeposition.trim());
  }

  isLiveCall = true;
  try {
    const response = await fetch('/api/call/process-audio', {
      method: 'POST',
      body: formData
    });
    const data = await response.json();
    if (data.success) {
      if (data.full_history) {
        accumulatedDeposition = data.full_history;
      }
      updateDashboard(data);

      const citizenMicLabel = document.getElementById('citizenMicLabel');
      const citizenRecStatus = document.getElementById('citizenRecStatus');

      if (data.status === 'asking_followup' && data.follow_up_question) {
        if (citizenRecStatus) {
          citizenRecStatus.classList.remove('hidden');
          citizenRecStatus.innerHTML = `<span class="rec-dot" style="background:#f59e0b"></span><span class="rec-text" style="color:#d97706;font-weight:600">AI Officer Follow-Up: Tap Mic & Answer</span>`;
        }
        if (citizenMicLabel) {
          citizenMicLabel.innerText = "Tap & Answer Question (జవాబు చెప్పండి / जवाब दें)";
        }
        document.getElementById('callStatusText').innerText = "Follow-up question asked by AI Officer";
        document.getElementById('callStatusBanner').style.color = "#f59e0b";
        // Speak follow-up question directly using Google Gemini Studio Voice
        playGeminiSpeechDirectly(data.follow_up_question);
      } else {
        if (citizenMicLabel) {
          citizenMicLabel.innerText = "Tap & Speak to Add More (లేదా కొత్త కేసు)";
        }
        document.getElementById('callStatusText').innerText = "Live Call Analyzed & FIR Generated!";
        document.getElementById('callStatusBanner').style.color = "#34d399";
      }
    }
  } catch (err) {
    console.error(err);
    document.getElementById('callStatusText').innerText = "Live processing error";
  }
}

async function playGeminiSpeechDirectly(text) {
  if (!text) return;
  try {
    const res = await fetch('/api/audio/gemini-tts', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ text: text, voice: 'Aoede' })
    });
    if (res.ok) {
      const blob = await res.blob();
      const audioUrl = URL.createObjectURL(blob);
      const audio = new Audio(audioUrl);
      activeGeminiAudio = audio;
      audio.onplay = () => updateGuidanceBtn(true, "AI Officer Speaking Question...");
      audio.onended = () => {
        updateGuidanceBtn(false);
        activeGeminiAudio = null;
        URL.revokeObjectURL(audioUrl);
      };
      await audio.play();
    }
  } catch (e) {
    console.warn("Direct Gemini TTS speech notice:", e);
  }
}

// Play synthesized natural voice guidance in citizen's native language (Telugu / Hindi / English)
let activeGeminiAudio = null;

window.playTTSGuidance = async function() {
  // If already playing audio, toggle pause
  if (activeGeminiAudio && !activeGeminiAudio.paused) {
    activeGeminiAudio.pause();
    activeGeminiAudio = null;
    updateGuidanceBtn(false);
    return;
  }
  if (window.speechSynthesis && window.speechSynthesis.speaking) {
    window.speechSynthesis.cancel();
    updateGuidanceBtn(false);
    return;
  }

  const citizenQuote = document.getElementById('citizenAudioQuote');
  const previewEl = document.getElementById('ttsPreviewText');
  let textToSpeak = "";

  if (citizenQuote && citizenQuote.innerText.trim()) {
    textToSpeak = citizenQuote.innerText.trim();
  } else if (previewEl && previewEl.innerText.trim()) {
    textToSpeak = previewEl.innerText.trim();
  }

  textToSpeak = textToSpeak.replace(/"/g, '').replace(/<[^>]+>/g, '').trim();
  if (!textToSpeak || textToSpeak === 'Waiting for call analysis...') {
    if (currentSpeechLang === 'hi-IN') {
      textToSpeak = "आपकी शिकायत दर्ज कर ली गई है। कृपया शांत रहें, हम आपको तुरंत सहायता प्रदान कर रहे हैं।";
    } else if (currentSpeechLang === 'te-IN') {
      textToSpeak = "మీ ఫిర్యాదు నమోదు చేయబడింది. దయచేసి ప్రశాంతంగా ఉండండి, మేము మీకు తక్షణ న్యాయ సహాయం అందిస్తాము.";
    } else {
      textToSpeak = "Your complaint has been registered. Please stay calm, we are assisting you immediately.";
    }
  }

  // 1. Primary: Generate authentic Google Gemini Studio Voice (Aoede - Gemini Live Voice)
  updateGuidanceBtn(true, "Connecting Gemini Voice...");
  try {
    const res = await fetch('/api/audio/gemini-tts', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ text: textToSpeak, voice: 'Aoede' })
    });
    if (res.ok) {
      const cType = res.headers.get('content-type') || '';
      if (cType.includes('audio')) {
        const blob = await res.blob();
        const audioUrl = URL.createObjectURL(blob);
        const audio = new Audio(audioUrl);
        activeGeminiAudio = audio;

        audio.onplay = () => updateGuidanceBtn(true, "Speaking (Google Gemini Voice)...");
        audio.onended = () => {
          updateGuidanceBtn(false);
          activeGeminiAudio = null;
          URL.revokeObjectURL(audioUrl);
        };
        audio.onerror = () => {
          activeGeminiAudio = null;
          fallbackBrowserSpeech(textToSpeak);
        };

        await audio.play();
        return;
      }
    }
  } catch (err) {
    console.warn("Gemini TTS server call failed, using fallback browser voice:", err);
  }

  // 2. Resilient Fallback: Browser Neural Speech
  fallbackBrowserSpeech(textToSpeak);
};

function fallbackBrowserSpeech(textToSpeak) {
  window.speechSynthesis.cancel();
  const utter = new SpeechSynthesisUtterance(textToSpeak);

  if (/[\u0C00-\u0C7F]/.test(textToSpeak)) {
    utter.lang = 'te-IN';
  } else if (/[\u0900-\u097F]/.test(textToSpeak)) {
    utter.lang = 'hi-IN';
  } else if (/[\u0B80-\u0BFF]/.test(textToSpeak)) {
    utter.lang = 'ta-IN';
  } else {
    utter.lang = 'en-IN';
  }

  const voices = window.speechSynthesis.getVoices();
  const langPrefix = utter.lang.split('-')[0].toLowerCase();
  const candidates = voices.filter(v => (v.lang || '').replace('_', '-').toLowerCase().startsWith(langPrefix));

  candidates.sort((a, b) => {
    const score = v => {
      const name = (v.name || '').toLowerCase();
      if (name.includes('google') || name.includes('natural')) return 10;
      if (name.includes('enhanced') || name.includes('premium')) return 8;
      if (name.includes('geeta') || name.includes('lekha') || name.includes('rishi') || name.includes('tara')) return 6;
      if (!v.localService) return 5;
      return 1;
    };
    return score(b) - score(a);
  });

  if (candidates.length > 0) utter.voice = candidates[0];
  utter.rate = 1.12;
  utter.pitch = 1.04;

  utter.onstart = () => updateGuidanceBtn(true, "Speaking Guidance...");
  utter.onend = () => updateGuidanceBtn(false);
  utter.onerror = () => updateGuidanceBtn(false);

  window.speechSynthesis.speak(utter);
}

function updateGuidanceBtn(isSpeaking, customText) {
  const btns = document.querySelectorAll('.btn-listen-guidance, .btn-audio-play');
  btns.forEach(b => {
    if (isSpeaking) {
      b.innerHTML = `<i data-lucide="volume-2"></i> ${customText || 'Speaking Guidance... (Tap to Pause)'}`;
      b.style.borderColor = '#047857';
    } else {
      b.innerHTML = '<i data-lucide="play"></i> Listen to Guidance';
      b.style.borderColor = '';
    }
  });
  try { if (window.lucide) lucide.createIcons(); } catch (e) {}
}

// Pre-warm and cache speech synthesis voices to avoid robotic default fallback
if (typeof window !== 'undefined' && window.speechSynthesis) {
  window.speechSynthesis.getVoices();
  if (window.speechSynthesis.onvoiceschanged !== undefined) {
    window.speechSynthesis.onvoiceschanged = () => {
      window.speechSynthesis.getVoices();
    };
  }
}
