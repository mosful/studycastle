# -*- coding: utf-8 -*-
"""
產出 115 上國小翰林社會 6 上全冊互動學習頁面 (social6_curriculum.html)
整合 social6_full_curriculum_database.json（4 單元、10 課、60 題真題）、
4 座公民人文互動台、36 題洗牌不重複快答街機與期中／期末段考模擬。
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DB_PATH = os.path.join(BASE_DIR, "social6_full_curriculum_database.json")
OUT_PATH = os.path.join(BASE_DIR, "social6_curriculum.html")

with open(DB_PATH, "r", encoding="utf-8") as f:
    CURRICULUM_DATA = json.load(f)

INLINE_JSON = json.dumps(CURRICULUM_DATA, ensure_ascii=False)

HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<title>6上社會 115上翰林全冊學習城堡 (第1~4單元) | 學習城堡</title>
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<link rel="apple-touch-icon" href="favicon.svg">
<meta name="description" content="115上國小翰林社會六年級上學期全冊互動城堡！完整彙整作業簿、8K評量單與小無敵學習卷：涵蓋消費理財、戰後經濟轉型與十大建設、資訊／能源／生物科技挑戰、憲法與民主運作4大單元10課、4座互動台、36題快答街機與60題真題！">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@600;700&family=Noto+Sans+TC:wght@400;500;700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="study-castle-ui.css">
<script src="study-castle-ui.js" defer></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/canvas-confetti/1.9.2/confetti.browser.min.js"></script>
<style>
  :root {
    --primary: #0F766E;
    --primary-light: #14B8A6;
    --primary-dark: #115E59;
    --secondary: #0369A1;
    --accent: #D97706;
    --bg-gradient: linear-gradient(135deg, #F0FDFA 0%, #F0F9FF 55%, #FFFBEB 100%);
    --card-bg: rgba(255, 255, 255, 0.96);
    --border-color: #99F6E4;
    --text-main: #0F172A;
    --text-muted: #475569;
    --radius-lg: 22px;
    --radius-md: 14px;
    --shadow-card: 0 12px 28px -6px rgba(15, 118, 110, 0.14);
  }

  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    font-family: 'Noto Sans TC', sans-serif;
    background: var(--bg-gradient);
    color: var(--text-main);
    line-height: 1.65;
    min-height: 100vh;
    padding-bottom: 64px;
  }

  .top-navbar {
    background: rgba(255, 255, 255, 0.94);
    backdrop-filter: blur(12px);
    border-bottom: 2px solid var(--border-color);
    position: sticky;
    top: 0;
    z-index: 100;
    padding: 10px 20px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 10px;
  }
  .nav-left, .nav-right { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }
  .back-btn {
    text-decoration: none;
    background: #F1F5F9;
    color: var(--text-main);
    padding: 8px 14px;
    border-radius: var(--radius-md);
    font-weight: 700;
    font-size: 0.92rem;
    border: 1.5px solid #CBD5E1;
    transition: all 0.2s;
    display: inline-flex;
    align-items: center;
    gap: 6px;
    cursor: pointer;
  }
  .back-btn:hover { background: #E2E8F0; transform: translateX(-2px); }
  .nav-brand {
    font-family: 'Fredoka', 'Noto Sans TC', sans-serif;
    font-size: 1.2rem;
    font-weight: 800;
    color: var(--primary-dark);
    display: flex;
    align-items: center;
    gap: 8px;
  }
  .badge-tag {
    background: #CCFBF1;
    color: var(--primary-dark);
    padding: 3px 10px;
    border-radius: 999px;
    font-size: 0.8rem;
    font-weight: 800;
    border: 1px solid #5EEAD4;
  }
  .stat-pill {
    background: #FFFBEB;
    border: 1.5px solid #FDE68A;
    color: #92400E;
    padding: 5px 12px;
    border-radius: 999px;
    font-weight: 800;
    font-size: 0.88rem;
    display: inline-flex;
    align-items: center;
    gap: 5px;
  }
  .btn-icon {
    background: #F8FAFC;
    border: 1.5px solid #CBD5E1;
    border-radius: 50%;
    width: 38px;
    height: 38px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    font-size: 1.1rem;
  }

  .container { max-width: 1060px; margin: 0 auto; padding: 0 16px; }

  .hero-banner {
    margin: 20px auto 16px;
    background: linear-gradient(135deg, #115E59 0%, #0F766E 55%, #0369A1 100%);
    color: #FFFFFF;
    border-radius: var(--radius-lg);
    padding: 28px 26px;
    box-shadow: 0 14px 32px rgba(15, 118, 110, 0.25);
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 18px;
  }
  .hero-content { max-width: 630px; }
  .hero-content h1 { font-size: clamp(1.55rem, 3.8vw, 2.15rem); font-weight: 900; margin-bottom: 8px; }
  .hero-content p { font-size: 1rem; color: #CCFBF1; line-height: 1.6; }
  .hero-mascot {
    display: flex;
    align-items: center;
    gap: 12px;
    background: rgba(255, 255, 255, 0.16);
    backdrop-filter: blur(8px);
    padding: 12px 16px;
    border-radius: 18px;
    border: 1.5px solid rgba(255, 255, 255, 0.28);
    max-width: 340px;
  }
  .mascot-svg { width: 66px; height: 66px; flex-shrink: 0; animation: floatMascot 3s ease-in-out infinite; }
  @keyframes floatMascot { 0%,100%{transform:translateY(0);} 50%{transform:translateY(-6px);} }
  .mascot-bubble { font-size: 0.9rem; font-weight: 700; color: #FFFFFF; line-height: 1.45; }

  /* 街機快答區塊 */
  .arcade-box {
    margin: 16px auto 20px;
    background: linear-gradient(135deg, #0F172A 0%, #134E4A 100%);
    border: 3px solid #2DD4BF;
    border-radius: var(--radius-lg);
    padding: 20px 24px;
    color: #FFFFFF;
    box-shadow: 0 12px 26px rgba(15, 23, 42, 0.28);
  }
  .arcade-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 10px;
    border-bottom: 1.5px solid rgba(255, 255, 255, 0.15);
    padding-bottom: 10px;
    margin-bottom: 14px;
  }
  .arcade-title { font-size: 1.25rem; font-weight: 900; color: #5EEAD4; display: flex; align-items: center; gap: 8px; }
  .arcade-stage {
    background: rgba(15, 23, 42, 0.65);
    border: 2px dashed #2DD4BF;
    border-radius: 16px;
    padding: 18px;
    text-align: center;
  }
  .arcade-q { font-size: 1.12rem; font-weight: 800; color: #FEF08A; margin-bottom: 14px; line-height: 1.55; }
  .arcade-opts { display: grid; grid-template-columns: repeat(2, 1fr); gap: 10px; }
  .btn-arcade {
    background: rgba(255, 255, 255, 0.1);
    color: #FFFFFF;
    border: 2px solid rgba(94, 234, 212, 0.5);
    border-radius: 12px;
    padding: 12px 14px;
    font-size: 0.98rem;
    font-weight: 800;
    cursor: pointer;
    transition: all 0.18s;
    font-family: inherit;
  }
  .btn-arcade:hover { background: rgba(45, 212, 191, 0.25); transform: translateY(-2px); }

  /* 單元導覽頁籤 */
  .unit-nav {
    display: grid;
    grid-template-columns: repeat(5, 1fr);
    gap: 8px;
    margin: 16px 0;
  }
  .unit-tab {
    background: #FFFFFF;
    border: 2px solid #CBD5E1;
    border-radius: 14px;
    padding: 11px 8px;
    text-align: center;
    cursor: pointer;
    transition: all 0.2s;
    font-family: inherit;
  }
  .unit-tab:hover { border-color: var(--primary-light); transform: translateY(-2px); }
  .unit-tab.active {
    background: #F0FDFA;
    border-color: var(--primary);
    box-shadow: 0 5px 14px rgba(15, 118, 110, 0.18);
  }
  .unit-tab-num { display: block; font-size: 0.74rem; font-weight: 800; color: var(--primary-dark); }
  .unit-tab-title { display: block; font-size: 0.88rem; font-weight: 800; color: var(--text-main); margin-top: 2px; }

  .section-card {
    background: var(--card-bg);
    border: 1.5px solid var(--border-color);
    border-radius: var(--radius-lg);
    padding: 24px;
    box-shadow: var(--shadow-card);
    margin-bottom: 22px;
    animation: fadeIn 0.28s ease;
  }
  @keyframes fadeIn { from{opacity:0;transform:translateY(8px);} to{opacity:1;transform:translateY(0);} }

  .card-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 10px;
    border-bottom: 2px solid #CCFBF1;
    padding-bottom: 12px;
    margin-bottom: 18px;
  }
  .card-title { font-size: 1.38rem; font-weight: 900; color: var(--primary-dark); display: flex; align-items: center; gap: 10px; }

  .topic-grid { display: grid; grid-template-columns: 1fr; gap: 14px; margin-bottom: 20px; }
  .topic-card {
    background: #F8FAFC;
    border: 1.5px solid #E2E8F0;
    border-left: 6px solid var(--primary);
    border-radius: 14px;
    padding: 16px 18px;
  }
  .topic-card h3 { font-size: 1.1rem; font-weight: 900; color: var(--primary-dark); margin-bottom: 6px; }
  .topic-summary { font-size: 0.96rem; color: #334155; margin-bottom: 10px; }
  .kp-list { list-style: none; display: flex; flex-direction: column; gap: 6px; }
  .kp-list li {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 10px;
    padding: 8px 12px;
    font-size: 0.92rem;
    color: #1E293B;
  }

  /* 互動學習台 */
  .lab-box {
    background: linear-gradient(180deg, #FFFFFF 0%, #F0FDFA 100%);
    border: 2px dashed #14B8A6;
    border-radius: 18px;
    padding: 20px;
    margin: 20px 0;
  }
  .lab-title { font-size: 1.18rem; font-weight: 900; color: var(--primary-dark); margin-bottom: 6px; display: flex; align-items: center; gap: 8px; }
  .lab-desc { font-size: 0.92rem; color: var(--text-muted); margin-bottom: 14px; }
  .lab-btn-grid { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 14px; }
  .lab-btn {
    background: #FFFFFF;
    border: 2px solid #5EEAD4;
    color: #115E59;
    border-radius: 12px;
    padding: 8px 14px;
    font-weight: 800;
    font-size: 0.92rem;
    cursor: pointer;
    transition: all 0.16s;
    font-family: inherit;
  }
  .lab-btn:hover, .lab-btn.active { background: #0F766E; color: #FFFFFF; border-color: #115E59; }
  .lab-stage {
    background: #FFFFFF;
    border: 1.5px solid #99F6E4;
    border-radius: 14px;
    padding: 16px;
    line-height: 1.7;
  }

  /* 名詞卡 */
  .vocab-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
    gap: 10px;
    margin: 14px 0 22px;
  }
  .vocab-card {
    background: #FFFBEB;
    border: 1.5px solid #FDE68A;
    border-radius: 12px;
    padding: 12px 14px;
  }
  .vocab-word { font-weight: 900; color: #B45309; font-size: 1rem; margin-bottom: 4px; }
  .vocab-meaning { font-size: 0.9rem; color: #334155; }

  /* 測驗題目 */
  .quiz-list { display: flex; flex-direction: column; gap: 14px; }
  .quiz-item {
    background: #FFFFFF;
    border: 2px solid #E2E8F0;
    border-radius: 16px;
    padding: 18px;
    transition: all 0.2s;
  }
  .quiz-item.correct-item { border-color: #10B981; background: #F0FDF4; }
  .quiz-item.wrong-item { border-color: #F87171; background: #FEF2F2; }
  .quiz-header { display: flex; gap: 12px; align-items: flex-start; margin-bottom: 12px; }
  .quiz-badge {
    width: 40px;
    height: 40px;
    border-radius: 12px;
    background: #CCFBF1;
    border: 1.5px solid #5EEAD4;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.35rem;
    flex-shrink: 0;
  }
  .quiz-qnum { background: #E2E8F0; color: #334155; padding: 2px 8px; border-radius: 6px; font-size: 0.8rem; font-weight: 800; }
  .quiz-text { font-size: 1.02rem; font-weight: 800; color: #0F172A; margin-top: 5px; }
  .quiz-options { display: grid; grid-template-columns: repeat(2, 1fr); gap: 10px; }
  .quiz-opt-btn {
    background: #F8FAFC;
    border: 2px solid #CBD5E1;
    border-radius: 12px;
    padding: 11px 13px;
    text-align: left;
    font-size: 0.96rem;
    font-weight: 700;
    color: #334155;
    cursor: pointer;
    display: flex;
    align-items: center;
    gap: 8px;
    transition: all 0.16s;
    font-family: inherit;
  }
  .quiz-opt-btn:hover:not(:disabled) { background: #F0FDFA; border-color: var(--primary-light); }
  .quiz-opt-letter {
    width: 24px;
    height: 24px;
    border-radius: 50%;
    background: #CCFBF1;
    color: #115E59;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-size: 0.8rem;
    font-weight: 900;
    flex-shrink: 0;
  }
  .quiz-opt-btn.correct-opt { background: #10B981 !important; border-color: #059669 !important; color: #FFFFFF !important; }
  .quiz-opt-btn.wrong-opt { background: #EF4444 !important; border-color: #DC2626 !important; color: #FFFFFF !important; }
  .quiz-opt-btn.correct-opt .quiz-opt-letter, .quiz-opt-btn.wrong-opt .quiz-opt-letter { background: rgba(255, 255, 255, 0.3); color: #FFFFFF; }
  .quiz-explain {
    display: none;
    margin-top: 12px;
    background: #EFF6FF;
    border-left: 4px solid #3B82F6;
    border-radius: 0 10px 10px 0;
    padding: 11px 14px;
    font-size: 0.92rem;
    color: #1E3A8A;
  }

  .btn-primary {
    background: linear-gradient(135deg, #0F766E, #115E59);
    color: #FFFFFF;
    border: none;
    border-radius: 12px;
    padding: 11px 22px;
    font-size: 1rem;
    font-weight: 800;
    cursor: pointer;
    font-family: inherit;
    box-shadow: 0 4px 12px rgba(15, 118, 110, 0.25);
  }
  .btn-primary:hover { transform: translateY(-2px); }

  @media (max-width: 768px) {
    .unit-nav { grid-template-columns: repeat(2, 1fr); }
    .arcade-opts, .quiz-options { grid-template-columns: 1fr; }
    .section-card { padding: 16px; }
  }
</style>
</head>
<body>

<header class="top-navbar">
  <div class="nav-left">
    <a href="portal.html" class="back-btn">🏰 返回學習城堡</a>
    <div class="nav-brand">
      <span>🌏 6上社會人文學習城堡</span>
      <span class="badge-tag">115上翰林全冊</span>
    </div>
  </div>
  <div class="nav-right">
    <div class="stat-pill">⭐ 得分：<span id="scoreText">0</span></div>
    <div class="stat-pill" style="background:#ECFDF5; border-color:#A7F3D0; color:#065F46;">🔥 連擊：<span id="comboText">0</span></div>
    <button type="button" class="btn-icon" id="soundBtn" onclick="toggleSound()" title="切換音效">🔊</button>
  </div>
</header>

<div class="container">
  <section class="hero-banner">
    <div class="hero-content">
      <h1>115上 翰林社會 6上全冊學習城堡</h1>
      <p>完整彙整翰林作業簿、8K 學習評量單與小無敵學習卷！涵蓋【消費理財】、【戰後經濟轉型與科技島】、【科技發展新挑戰】、【規範與民主運作】4 大單元、10 課、4 座公民互動台與 60 題素養真題！</p>
    </div>
    <div class="hero-mascot">
      <div class="mascot-svg" id="heroMascotSvg" aria-hidden="true"></div>
      <div class="mascot-bubble" id="mascotMsg">嗨！我是地球探險家小翰 🌏 一起精通理財、臺灣科技島與民主憲法吧！</div>
    </div>
  </section>

  <!-- 全冊快答街機 -->
  <section class="arcade-box">
    <div class="arcade-header">
      <div class="arcade-title"><span>⚡</span><span>社會公民極速快答挑戰（36 題洗牌不重複）</span></div>
      <div style="display:flex; gap:10px; font-weight:800; font-size:0.92rem;">
        <span style="background:rgba(255,255,255,0.14); padding:4px 12px; border-radius:999px;">過關：<span id="arcadeHits" style="color:#34D399;">0</span> 題</span>
        <span style="background:rgba(255,255,255,0.14); padding:4px 12px; border-radius:999px;">能量：<span id="arcadeScore" style="color:#FBBF24;">0</span></span>
      </div>
    </div>
    <div class="arcade-stage">
      <div class="arcade-q" id="arcadeQuestion">載入社會挑戰中...</div>
      <div class="arcade-opts" id="arcadeOptions"></div>
    </div>
  </section>

  <!-- 5 大分頁導覽 -->
  <nav class="unit-nav" id="unitTabs">
    <button type="button" class="unit-tab active" onclick="switchTab(0)">
      <span class="unit-tab-num">第一單元</span>
      <span class="unit-tab-title">💳 消費與理財</span>
    </button>
    <button type="button" class="unit-tab" onclick="switchTab(1)">
      <span class="unit-tab-num">第二單元</span>
      <span class="unit-tab-title">🏭 戰後經濟轉型</span>
    </button>
    <button type="button" class="unit-tab" onclick="switchTab(2)">
      <span class="unit-tab-num">第三單元</span>
      <span class="unit-tab-title">🤖 科技發展挑戰</span>
    </button>
    <button type="button" class="unit-tab" onclick="switchTab(3)">
      <span class="unit-tab-num">第四單元</span>
      <span class="unit-tab-title">🏛️ 規範與民主</span>
    </button>
    <button type="button" class="unit-tab" onclick="switchTab(4)">
      <span class="unit-tab-num">段考模擬</span>
      <span class="unit-tab-title">🏆 期中／期末考</span>
    </button>
  </nav>

  <main id="mainStage"></main>
</div>

<script>
const INLINE_CURRICULUM = __INLINE_JSON__;

let audioCtx = null;
let soundEnabled = true;
let userScore = 0;
let userCombo = 0;
let activeTab = 0;

function playSound(type) {
  if (!soundEnabled) return;
  try {
    if (!audioCtx) audioCtx = new (window.AudioContext || window.webkitAudioContext)();
    if (audioCtx.state === 'suspended') audioCtx.resume();
    const osc = audioCtx.createOscillator();
    const gain = audioCtx.createGain();
    osc.connect(gain);
    gain.connect(audioCtx.destination);
    const now = audioCtx.currentTime;
    if (type === 'correct') {
      osc.type = 'triangle';
      osc.frequency.setValueAtTime(523.25, now);
      osc.frequency.setValueAtTime(659.25, now + 0.08);
      osc.frequency.setValueAtTime(783.99, now + 0.16);
      gain.gain.setValueAtTime(0.2, now);
      gain.gain.exponentialRampToValueAtTime(0.01, now + 0.34);
      osc.start(now); osc.stop(now + 0.34);
    } else if (type === 'wrong') {
      osc.type = 'sawtooth';
      osc.frequency.setValueAtTime(240, now);
      osc.frequency.setValueAtTime(185, now + 0.12);
      gain.gain.setValueAtTime(0.2, now);
      gain.gain.exponentialRampToValueAtTime(0.01, now + 0.3);
      osc.start(now); osc.stop(now + 0.3);
    } else {
      osc.type = 'sine';
      osc.frequency.setValueAtTime(440, now);
      gain.gain.setValueAtTime(0.1, now);
      gain.gain.exponentialRampToValueAtTime(0.01, now + 0.07);
      osc.start(now); osc.stop(now + 0.07);
    }
  } catch (e) {}
}

function toggleSound() {
  soundEnabled = !soundEnabled;
  document.getElementById('soundBtn').textContent = soundEnabled ? '🔊' : '🔇';
}

function shuffleArr(arr) {
  const res = [...arr];
  for (let i = res.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [res[i], res[j]] = [res[j], res[i]];
  }
  return res;
}

function renderGlobeMascot(mood = 'happy') {
  const eyes = mood === 'cheer'
    ? `<path d="M23 38 Q27 33 31 38" stroke="#0F172A" stroke-width="2.5" fill="none" stroke-linecap="round"/>
       <path d="M41 38 Q45 33 49 38" stroke="#0F172A" stroke-width="2.5" fill="none" stroke-linecap="round"/>`
    : `<circle cx="27" cy="38" r="3.2" fill="#0F172A"/><circle cx="28" cy="37" r="1.1" fill="#FFF"/>
       <circle cx="45" cy="38" r="3.2" fill="#0F172A"/><circle cx="46" cy="37" r="1.1" fill="#FFF"/>`;
  const mouth = mood === 'cheer'
    ? `<path d="M30 46 Q36 52 42 46 Z" fill="#F43F5E"/>`
    : mood === 'encourage'
      ? `<path d="M32 48 Q36 45 40 48" stroke="#0F172A" stroke-width="2.3" fill="none" stroke-linecap="round"/>`
      : `<path d="M31 46 Q36 51 41 46" stroke="#0F172A" stroke-width="2.3" fill="none" stroke-linecap="round"/>`;
  return `
    <svg viewBox="0 0 72 72" width="100%" height="100%" role="img" aria-label="地球探險家小翰">
      <circle cx="36" cy="38" r="27" fill="#38BDF8" stroke="#FFFFFF" stroke-width="3"/>
      <path d="M16 32 Q24 22 33 27 Q31 37 22 41 Z" fill="#34D399" opacity="0.85"/>
      <path d="M42 20 Q55 24 56 36 Q46 38 43 29 Z" fill="#10B981" opacity="0.85"/>
      <path d="M35 50 Q48 48 53 56 Q40 62 31 58 Z" fill="#34D399" opacity="0.85"/>
      <circle cx="36" cy="39" r="19" fill="#FFFFFF" opacity="0.92"/>
      ${eyes}
      <ellipse cx="22" cy="43" rx="3.2" ry="1.9" fill="#FDA4AF" opacity="0.85"/>
      <ellipse cx="50" cy="43" rx="3.2" ry="1.9" fill="#FDA4AF" opacity="0.85"/>
      ${mouth}
    </svg>
  `;
}

function updateMascot(msg, mood = 'happy') {
  const m = document.getElementById('mascotMsg');
  const s = document.getElementById('heroMascotSvg');
  if (m) m.textContent = msg;
  if (s) s.innerHTML = renderGlobeMascot(mood);
}

function addScore(pts = 10) {
  userCombo++;
  userScore += pts;
  document.getElementById('scoreText').textContent = userScore;
  document.getElementById('comboText').textContent = userCombo;
}

function resetCombo() {
  userCombo = 0;
  document.getElementById('comboText').textContent = 0;
}

// --- ⚡ 全冊 36 題公民快答街機（洗牌不重複牌庫） ---
const SOCIAL6_ARCADE_BANK = [
  { q: "💳 發生消費糾紛時，應該撥打哪一支消費者服務專線？", a: "1950", wrongs: ["165", "113", "119"] },
  { q: "💳 沒帶現金只帶手機到超商結帳，最可能使用哪種支付方式？", a: "行動支付", wrongs: ["支票", "健保卡", "駕照"] },
  { q: "💳 網路購物超商取貨遇到空箱詐騙，可到超商的哪裡申請退款？", a: "詐騙案件申訴平臺", wrongs: ["立法院", "消防局", "高等法院"] },
  { q: "💳 生產者想提升工廠「生產效率」，最有直接幫助的是？", a: "採用自動化設備", wrongs: ["不改良商品", "拒用新機器", "減少品管"] },
  { q: "💳 存滿約定時間可領較高利息、風險較低的理財方式是？", a: "定期存款", wrongs: ["買賣股票", "買彩券", "放抽屜"] },
  { q: "💳 骨折需要龐大醫療費用時，哪種理財工具能提供給付金分擔？", a: "保險", wrongs: ["股票", "發票", "電子票證"] },
  { q: "💳 買賣股票理財的主要特色是？", a: "有機會獲較高收益，但也伴隨虧損風險", wrongs: ["保證穩賺不賠", "領銀行固定利息", "會理賠醫療費"] },
  { q: "💳 下列哪一項屬於「投資自己、增進能力」的支出？", a: "英文課或才藝學費", wrongs: ["每週看電影", "最新款名牌服飾", "大量買零食"] },
  { q: "💳 關於快時尚大量廢棄衣物，下列哪項敘述正確？", a: "掩埋含化學染劑衣物難分解恐汙染土壤", wrongs: ["幾天內就完全分解", "二手捐贈會讓環境更差", "越便宜應買越多"] },
  { q: "🏭 戰後為減輕農民租金負擔，政府首先推動的土地改革政策是？", a: "三七五減租", wrongs: ["設立科學園區", "興建高鐵", "發行月票"] },
  { q: "🏭 戰後提供麵粉物資、技術貸款並協助興建石門水庫的是哪國？", a: "美國（美援）", wrongs: ["日本", "法國", "德國"] },
  { q: "🏭 連接彰化與雲林的戰後重要交通要道是哪一座橋樑？", a: "西螺大橋", wrongs: ["淡江大橋", "金門大橋", "澎湖跨海大橋"] },
  { q: "🏭 臺灣第一座「加工出口區」設在哪裡，並提升女性社會地位？", a: "高雄", wrongs: ["花蓮", "宜蘭", "澎湖"] },
  { q: "🏭 民國 60 年代因發生什麼國際事件，政府推動「十大建設」？", a: "能源危機", wrongs: ["第一次世界大戰", "手機問世", "冰河時期"] },
  { q: "🏭 下列哪一項「不屬於」民國 60 年代的十大建設？", a: "高速鐵路（高鐵）與新竹科學園區", wrongs: ["中山高速公路", "桃園國際機場", "高雄鋼鐵與石化廠"] },
  { q: "🏭 民國 69 年設立、鄰近工研院、清大、陽明交大的園區是？", a: "新竹科學園區", wrongs: ["高雄加工出口區", "臺北信義區", "墾丁國家公園"] },
  { q: "🏭 目前臺灣外銷的主力產業是什麼？", a: "資訊電子產業", wrongs: ["傳統稻米農業", "遠洋捕魚", "製糖業"] },
  { q: "🏭 臺灣生產全球領先的高階晶圓，在現今哪個產業鏈扮關鍵角色？", a: "AI（人工智慧）", wrongs: ["傳統馬車", "手工製鞋", "煤炭開採"] },
  { q: "🤖 面對 AI 假訊息與假影片，轉傳前最應該做什麼？", a: "先查證內容真偽", wrongs: ["立刻全部轉傳", "當作醫療診斷", "冒名參賽"] },
  { q: "🤖 隨意下載他人網路文章、圖片與影片公開使用會違反什麼法？", a: "著作權法", wrongs: ["交通法規", "消防法", "兵役法"] },
  { q: "🤖 關於具有 AI 功能的智慧手錶，下列哪一項說法正確？", a: "可記錄身體數據，但無法提供準確醫療診斷", wrongs: ["能完全取代醫師開藥", "會讓紙本書全部絕跡", "可免費訂高鐵票"] },
  { q: "🤖 臺灣目前用電比例最高的產業與最主要的電力來源分別是？", a: "工業；火力發電", wrongs: ["農業；核能發電", "漁業；風力發電", "住宅；太陽能"] },
  { q: "🤖 下列哪一項「不屬於」再生能源？", a: "天然氣與核能", wrongs: ["太陽能", "風力", "水力"] },
  { q: "🤖 臺灣哪一帶風力穩定適合風力發電？居民反對主因通常是？", a: "西部沿海；運轉產生噪音", wrongs: ["東部高山；排放黑煙", "中央山脈；核廢料", "蘭嶼；資源耗竭"] },
  { q: "🤖 關於「基因改造（GMO）」農作物，下列哪一項正確？", a: "可抗病蟲害並減少化肥，但須依法清楚標示", wrongs: ["需大量增加化學肥料", "完全無須標示原料", "一定對人體完全無疑慮"] },
  { q: "🤖 關於「施打流感疫苗」，下列哪一項敘述正確？", a: "能降低感染與死亡風險，並搭配勤洗手戴口罩", wrongs: ["是唯一治療方式", "保證完全沒有副作用", "與適用年齡完全無關"] },
  { q: "🤖 科學家研究「生物複製技術」引發哪些重大爭議？", a: "健康風險責任、生命被挑選與商品化", wrongs: ["只擔心電費太貴", "完全沒有倫理問題", "無法複製任何生物"] },
  { q: "🏛️ 現代社會中，缺一不可、相輔相成的兩大規範是？", a: "道德與法律", wrongs: ["只要法律不用道德", "只要風俗不用法律", "廣告與抽獎"] },
  { q: "🏛️ 四大社會規範中，哪一個是「唯一具有強制力」的規範？", a: "法律", wrongs: ["道德", "風俗習慣", "宗教信仰"] },
  { q: "🏛️ 禁止賣菸酒給兒少、保障博物館兒童優惠的是哪一部法律？", a: "兒童及少年福利與權益保障法", wrongs: ["著作權法", "能源管理法", "銀行法"] },
  { q: "🏛️ 斑馬線有行人時，汽車駕駛人不禮讓最高可罰多少元？", a: "6,000 元", wrongs: ["300 元", "500 元", "不用罰款"] },
  { q: "🏛️ 依我國憲法規定，哪一項「既是權利，也是義務」？", a: "接受國民教育", wrongs: ["納稅", "服兵役", "選舉投票"] },
  { q: "🏛️ 依憲法對男性服兵役的規定，至少年滿幾歲即屆役齡？", a: "18 歲", wrongs: ["12 歲", "15 歲", "16 歲"] },
  { q: "🏛️ 在維護行人路權中，提出政策與通過法規的中央機關分別是？", a: "行政院（提政策）、立法院（定法規）", wrongs: ["司法院與縣市議會", "總統府與地方法院", "立法院與工友"] },
  { q: "🏛️ 地方政府由誰領導執行？並由哪個機關負責監督？", a: "縣市長領導；縣市議會監督", wrongs: ["總統領導；立法院監督", "行政院長領導；司法院監督", "里長領導；警察局監督"] },
  { q: "🏛️ 學校設無障礙設施與教育部推華語補救教學，是為保障什麼？", a: "依不同需求提供協助的受教平等權", wrongs: ["方便運送午餐餐桶", "依性別分班", "限制請假次數"] }
];

let arcadeDeck = [];
let arcadeRecent = [];
let arcadeHits = 0;
let arcadeScore = 0;
let arcadeLocked = false;
let currentArcadeAns = '';

function nextArcadeRound() {
  arcadeLocked = false;
  if (arcadeDeck.length === 0) {
    arcadeDeck = shuffleArr(SOCIAL6_ARCADE_BANK);
    const recentSet = new Set(arcadeRecent.slice(-10));
    arcadeDeck.sort((a, b) => (recentSet.has(a.q) ? 0 : 1) - (recentSet.has(b.q) ? 0 : 1));
  }
  const m = arcadeDeck.pop();
  arcadeRecent.push(m.q);
  if (arcadeRecent.length > 20) arcadeRecent.shift();
  currentArcadeAns = m.a;

  document.getElementById('arcadeQuestion').textContent = m.q;
  const opts = shuffleArr([m.a, ...m.wrongs]);
  const box = document.getElementById('arcadeOptions');
  box.innerHTML = '';
  opts.forEach((opt, idx) => {
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'btn-arcade';
    btn.textContent = `${['A', 'B', 'C', 'D'][idx]}. ${opt}`;
    btn.onclick = () => checkArcade(opt === currentArcadeAns, btn);
    box.appendChild(btn);
  });
}

function checkArcade(isRight, btn) {
  if (arcadeLocked) return;
  if (isRight) {
    arcadeLocked = true;
    playSound('correct');
    arcadeHits++;
    arcadeScore += 100;
    document.getElementById('arcadeHits').textContent = arcadeHits;
    document.getElementById('arcadeScore').textContent = arcadeScore;
    btn.style.background = '#10B981';
    btn.style.borderColor = '#34D399';
    updateMascot('🌟 太強了！六年級公民素養滿分！', 'cheer');
    setTimeout(() => nextArcadeRound(), 380);
  } else {
    playSound('wrong');
    btn.style.background = '#EF4444';
    btn.style.borderColor = '#F87171';
    updateMascot('🌏 再想想看喔！注意法規與歷史年代細節！', 'encourage');
    setTimeout(() => { btn.style.background = ''; btn.style.borderColor = ''; }, 420);
  }
}

// --- 四座公民人文互動台 ---
function getUnitLabHtml(labType) {
  if (labType === 'finance') {
    return `
      <div class="lab-box">
        <div class="lab-title"><span>💳</span><span>互動學習台 1：理財工具風險比較 ＆ 消費維權專線速查</span></div>
        <div class="lab-desc">點選下方卡片比較活存、定存、保險、股票的特性，並牢記 1950／165／113 專線！</div>
        <div class="lab-btn-grid">
          <button type="button" class="lab-btn active" onclick="showSocial6Lab('fin_deposit', this)">🏦 活存 vs 定存</button>
          <button type="button" class="lab-btn" onclick="showSocial6Lab('fin_stock', this)">📈 股票 vs 保險</button>
          <button type="button" class="lab-btn" onclick="showSocial6Lab('fin_pay', this)">📱 多元支付與消費</button>
          <button type="button" class="lab-btn" onclick="showSocial6Lab('fin_hotline', this)">📞 1950／165／113 專線</button>
        </div>
        <div class="lab-stage" id="social6LabOut"></div>
      </div>
    `;
  }
  if (labType === 'tw_history') {
    return `
      <div class="lab-box">
        <div class="lab-title"><span>🏭</span><span>互動學習台 2：戰後臺灣經濟奇蹟時光軸（民國 40 年代 ➔ 現代 AI 科技島）</span></div>
        <div class="lab-desc">沿著時間軸點選每個階段，徹底搞懂土地改革、美援、加工出口區、十大建設與竹科的脈絡！</div>
        <div class="lab-btn-grid">
          <button type="button" class="lab-btn active" onclick="showSocial6Lab('tw_40', this)">🌾 戰後初期：土地改革＆美援</button>
          <button type="button" class="lab-btn" onclick="showSocial6Lab('tw_50', this)">🚢 50年代：高雄加工出口區</button>
          <button type="button" class="lab-btn" onclick="showSocial6Lab('tw_60', this)">🛣️ 60年代：十大建設與高雄</button>
          <button type="button" class="lab-btn" onclick="showSocial6Lab('tw_69', this)">💻 69年～現代：竹科與 AI 晶圓</button>
        </div>
        <div class="lab-stage" id="social6LabOut"></div>
      </div>
    `;
  }
  if (labType === 'tech_ethics') {
    return `
      <div class="lab-box">
        <div class="lab-title"><span>🤖</span><span>互動學習台 3：資訊防詐・能源發電比較・生技規範儀表板</span></div>
        <div class="lab-desc">點擊比較四大科技議題的利與弊，破解考試最愛考的「核能非再生能源」、「AI 不能做醫療診斷」陷阱！</div>
        <div class="lab-btn-grid">
          <button type="button" class="lab-btn active" onclick="showSocial6Lab('tech_ai', this)">📱 資訊科技、AI 與著作權</button>
          <button type="button" class="lab-btn" onclick="showSocial6Lab('tech_energy', this)">⚡ 臺灣發電方式大比較</button>
          <button type="button" class="lab-btn" onclick="showSocial6Lab('tech_bio', this)">🧬 疫苗與基因改造標示</button>
          <button type="button" class="lab-btn" onclick="showSocial6Lab('tech_clone', this)">🐑 生物複製倫理爭議</button>
        </div>
        <div class="lab-stage" id="social6LabOut"></div>
      </div>
    `;
  }
  return `
    <div class="lab-box">
      <div class="lab-title"><span>🏛️</span><span>互動學習台 4：社會規範・憲法權利義務・中央與地方政府分工</span></div>
      <div class="lab-desc">點選下方主題，一次搞懂四大規範、受教權雙重身分，以及維護行人路權時五院與地方怎麼分工！</div>
      <div class="lab-btn-grid">
        <button type="button" class="lab-btn active" onclick="showSocial6Lab('dem_norm', this)">⚖️ 四大社會規範比較</button>
        <button type="button" class="lab-btn" onclick="showSocial6Lab('dem_const', this)">📜 憲法權利與義務</button>
        <button type="button" class="lab-btn" onclick="showSocial6Lab('dem_gov', this)">🏛️ 中央五院 vs 地方政府</button>
        <button type="button" class="lab-btn" onclick="showSocial6Lab('dem_right', this)">🚸 兒少法與行人路權</button>
      </div>
      <div class="lab-stage" id="social6LabOut"></div>
    </div>
  `;
}

function showSocial6Lab(key, btn) {
  if (btn) { btn.parentElement.querySelectorAll('.lab-btn').forEach(b => b.classList.remove('active')); btn.classList.add('active'); }
  const map = {
    fin_deposit: '<strong>🏦 活期存款 vs 定期存款：</strong><br>• <strong>活期存款</strong>：可隨時存取，適合當作日常開銷帳戶。<br>• <strong>定期存款</strong>：存滿約定時間可領較高利息，銀行存款承擔風險較低。<br>• 小學生可在「家人陪同」下到郵局或銀行開戶存款，也能先「投資自己」學習知識與專長！',
    fin_stock: '<strong>📈 買賣股票 vs 投保保險：</strong><br>• <strong>買賣股票</strong>：股價上漲有機會賣出獲得較高收益，但也伴隨<strong>虧損風險</strong>（沒有穩賺不賠的理財！）。<br>• <strong>保險</strong>：當骨折、生病或意外發生時提供保險金分擔龐大醫療費用。',
    fin_pay: '<strong>📱 多元支付工具與綠色消費：</strong><br>• 包含現金、電子票證（悠遊卡）、信用卡、行動支付；便利但易衝動超支，仍無法完全取代現金；去日本用日圓不可刷悠遊卡。<br>• 快時尚年丟 8.2 萬公噸衣物，含化學染劑掩埋恐汙染土壤，應優先選友善環境商品並捐贈二手衣。',
    fin_hotline: '<strong>📞 三大必背專線：</strong><br>• <strong>1950</strong>：全國消費者服務專線（消費糾紛諮詢申訴）。<br>• <strong>165</strong>：反詐騙專線（網購超商取貨空箱可至超商「詐騙案件申訴平臺」申請退款）。<br>• <strong>113</strong>：婦幼／家暴保護專線。',
    tw_40: '<strong>🌾 戰後初期（民國 40 年代）：土地改革 ＆ 美援</strong><br>• 先推「<strong>三七五減租</strong>」降租金，再推「<strong>耕者有其田</strong>」（給地主補償金，部分地主轉投資工商業）。<br>• <strong>美援</strong>提供麵粉物資、技術與貸款，協助興建「<strong>石門水庫</strong>」與「<strong>西螺大橋</strong>（連彰化、雲林）」，普及乳製品。',
    tw_50: '<strong>🚢 民國 50 年代：高雄加工出口區</strong><br>• 於「<strong>高雄</strong>」設立臺灣第一座加工出口區（鄰近港口利進出口），外商來臺設「家電」等工廠，開啟 Made in Taiwan 時代。<br>• 大量女性外出工作，顯著提升「<strong>女性家庭與社會地位</strong>」，農村人口逐漸往都市移動。',
    tw_60: '<strong>🛣️ 民國 60 年代：能源危機 ➔ 十大建設</strong><br>• 包含「<strong>中山高速公路</strong>（民國 67 年基隆直達高雄）」、「<strong>桃園國際機場</strong>」、高雄鋼鐵與石化廠、核能發電廠。<br>• <strong>必考陷阱</strong>：「<strong>高鐵</strong>」與「<strong>新竹科學園區</strong>」都<strong>不是</strong>十大建設！建設集中都市也埋下「城鄉差距」隱憂。',
    tw_69: '<strong>💻 民國 69 年～現代：世界科技島與 AI</strong><br>• 民國 69 年設「<strong>新竹科學園區</strong>」，鄰近工研院、清大、陽明交大提供研發與人才。<br>• 臺灣目前外銷主力是「<strong>資訊電子產業</strong>」，兼具高階晶圓製造與晶片設計能力，在全球「<strong>AI</strong>」產業鏈占關鍵地位（輝達等外商設研發據點）。',
    tech_ai: '<strong>📱 資訊科技、AI 與著作權：</strong><br>• AI 可協助互動學語言、記錄身體數據，但<strong>無法提供準確的醫療診斷</strong>！<br>• 轉傳影片前先查證真偽；收到中獎簡訊向公信力單位求證；不把出生日期當帳號；做報告不可隨意下載他人文章圖片以免違反「<strong>著作權法</strong>」。',
    tech_energy: '<strong>⚡ 臺灣發電方式比較（必考！）：</strong><br>• <strong>火力發電</strong>：臺灣目前最主要電力來源（工業用電最高），會排碳造成空汙暖化。<br>• <strong>核能發電</strong>：<strong>不是再生能源</strong>！優點只需少量原料，爭議在核廢料儲放。<br>• <strong>再生能源</strong>：太陽能（南部日照充足，注意山坡地生態與板子回收）、風力（<strong>西部沿海</strong>風力穩定，無廢氣但有噪音與生態影響）、水力。',
    tech_bio: '<strong>🧬 疫苗與基因改造（GMO）：</strong><br>• <strong>疫苗</strong>：經長時間試驗審查與主管機關許可，能降低感染與死亡風險（非唯一治療方式，須依適用年齡），搭配勤洗手、戴口罩、正常作息。<br>• <strong>基改食品</strong>：可抗病蟲害、<strong>減少化肥</strong>、穩定產量（豆腐／玉米罐頭原料可能來自基改），因健康疑慮須依法清楚標示！',
    tech_clone: '<strong>🐑 生物複製技術倫理：</strong><br>• 雖嘗試複製瀕危動物協助保育，但也面臨三大倫理疑問：① 健康問題由誰承擔風險？② 生命會不會變成可被挑選的對象？③ 生命是否會淪為量產商品？',
    dem_norm: '<strong>⚖️ 四大社會規範：</strong><br>• <strong>風俗習慣</strong>：受自然環境與文化長時間流傳形成。<br>• <strong>宗教信仰</strong>：如「舉頭三尺有神明」勸人自律；現今已有線上法會、線上祭祖。<br>• <strong>道德</strong>：約束與鼓勵良善行為，違反道德<strong>不會</strong>由法院判決。<br>• <strong>法律</strong>：<strong>唯一具強制力</strong>的規範，與道德相輔相成、缺一不可！',
    dem_const: '<strong>📜 憲法保障的權利與義務：</strong><br>• <strong>憲法</strong>是各種法律的最高依據。<br>• <strong>基本權利</strong>：平等權（無障礙設施、華語補救教學）、自由權（居住、宗教、言論自由但不含暴力與不實傷害）、參政權（選舉、罷免、考試服公職）。<br>• <strong>基本義務</strong>：納稅、男性年滿 <strong>18 歲</strong>服兵役；「<strong>接受國民教育</strong>」則<strong>既是權利也是義務</strong>！',
    dem_gov: '<strong>🏛️ 中央政府（總統府與五院）vs 地方政府（以行人路權為例）：</strong><br>• <strong>行政院</strong>：召集各部會研擬提出「行人優先交通安全」政策。<br>• <strong>立法院</strong>：審議通過「行人優先交通安全」相關法規。<br>• <strong>司法院</strong>：所屬各級地方法院依法審判交通傷害案件。<br>• <strong>縣市政府（縣市長領導）</strong>：配合中央政策設置行人優先區。<br>• <strong>縣市議會</strong>：監督地方政府推動行人路權的執行狀況。',
    dem_right: '<strong>🚸 兒少法與行人路權：</strong><br>• 「<strong>兒童及少年福利與權益保障法</strong>」：禁止店家販售菸酒給兒少、規範博物館與大眾運輸提供兒少優惠。<br>• 斑馬線有行人時，汽車駕駛人不禮讓最高可罰 <strong>6,000 元</strong>；小學生騎腳踏車亦須遵守紅綠燈！'
  };
  const out = document.getElementById('social6LabOut');
  if (out) out.innerHTML = map[key] || '';
}

// --- 單元與段考渲染 ---
let mockState = { questions: [], index: 0, score: 0, correct: 0, answered: false, label: '期中成績考查（第1~2單元）' };

function switchTab(idx) {
  playSound('click');
  activeTab = idx;
  document.querySelectorAll('.unit-tab').forEach((t, i) => t.classList.toggle('active', i === idx));
  if (idx < 4) {
    renderUnit(idx);
  } else {
    startMockExam('midterm');
  }
}

function renderUnit(uIdx) {
  const unit = INLINE_CURRICULUM[uIdx];
  const stage = document.getElementById('mainStage');
  const letters = ['A', 'B', 'C', 'D'];

  let html = `
    <div class="section-card">
      <div class="card-header">
        <h2 class="card-title"><span>${unit.icon}</span><span>${unit.title}</span></h2>
        <span class="badge-tag">${unit.topics.length} 課重點 ＋ 互動學習台 ＋ ${unit.quiz.length} 題真題</span>
      </div>
      <p style="color:var(--text-muted); margin-bottom:16px; font-size:0.98rem;">${unit.subtitle}</p>

      <div class="topic-grid">
        ${unit.topics.map(t => `
          <div class="topic-card">
            <h3>📘 ${t.name}</h3>
            <p class="topic-summary">${t.summary}</p>
            <ul class="kp-list">
              ${t.key_points.map(kp => `<li>✅ ${kp}</li>`).join('')}
            </ul>
          </div>
        `).join('')}
      </div>

      ${getUnitLabHtml(unit.labType)}

      <h3 style="margin:18px 0 8px; color:var(--primary-dark); font-size:1.15rem;">🗂️ 核心社會名詞速查卡</h3>
      <div class="vocab-grid">
        ${unit.vocab.map(v => `
          <div class="vocab-card">
            <div class="vocab-word">📌 ${v.word}</div>
            <div class="vocab-meaning">${v.meaning}</div>
          </div>
        `).join('')}
      </div>

      <h3 style="margin:22px 0 12px; color:var(--text-main); font-size:1.18rem;">✏️ 翰林作業簿、8K 評量單與小無敵真題闖關（選項自動隨機化）</h3>
      <div class="quiz-list">
        ${unit.quiz.map((q, qIdx) => {
          const opts = shuffleArr(q.options);
          return `
            <div class="quiz-item" id="uQuiz_${uIdx}_${qIdx}">
              <div class="quiz-header">
                <div class="quiz-badge">${unit.icon}</div>
                <div style="flex:1;">
                  <span class="quiz-qnum">第 ${qIdx + 1} 題</span>
                  <div class="quiz-text">${q.q}</div>
                </div>
              </div>
              <div class="quiz-options">
                ${opts.map((opt, oIdx) => `
                  <button type="button" class="quiz-opt-btn" data-opt="${encodeURIComponent(opt)}" onclick="checkUnitQuiz(${uIdx}, ${qIdx}, this, '${encodeURIComponent(opt)}', '${encodeURIComponent(q.ans)}')">
                    <span class="quiz-opt-letter">${letters[oIdx]}</span>
                    <span>${opt}</span>
                  </button>
                `).join('')}
              </div>
              <div class="quiz-explain" id="uExp_${uIdx}_${qIdx}">
                <strong>🌏 小翰解析：</strong>${q.steps}
              </div>
            </div>
          `;
        }).join('')}
      </div>
    </div>
  `;

  stage.innerHTML = html;
  const defaultKeys = { finance: 'fin_deposit', tw_history: 'tw_40', tech_ethics: 'tech_ai', democracy: 'dem_norm' };
  showSocial6Lab(defaultKeys[unit.labType]);
}

function checkUnitQuiz(uIdx, qIdx, btn, encSel, encAns) {
  const sel = decodeURIComponent(encSel);
  const ans = decodeURIComponent(encAns);
  const card = document.getElementById(`uQuiz_${uIdx}_${qIdx}`);
  const exp = document.getElementById(`uExp_${uIdx}_${qIdx}`);
  card.querySelectorAll('.quiz-opt-btn').forEach(b => {
    b.disabled = true;
    if (decodeURIComponent(b.dataset.opt) === ans) b.classList.add('correct-opt');
  });
  if (sel === ans) {
    card.classList.add('correct-item');
    playSound('correct');
    addScore(10);
    updateMascot('🎯 答對了！這個六年級社會觀念完全拿捏！', 'cheer');
  } else {
    btn.classList.add('wrong-opt');
    card.classList.add('wrong-item');
    playSound('wrong');
    resetCombo();
    updateMascot('🌏 沒關係，看看小翰解析，下次穩拿滿分！', 'encourage');
  }
  exp.style.display = 'block';
}

function startMockExam(scope) {
  let pool = [];
  if (scope === 'midterm') {
    pool = [...INLINE_CURRICULUM[0].quiz, ...INLINE_CURRICULUM[1].quiz];
    mockState.label = '期中成績考查模擬（第 1～2 單元：理財與戰後經濟）';
  } else if (scope === 'final') {
    pool = [...INLINE_CURRICULUM[2].quiz, ...INLINE_CURRICULUM[3].quiz];
    mockState.label = '期末成績考查模擬（第 3～4 單元：科技挑戰與民主規範）';
  } else {
    pool = INLINE_CURRICULUM.flatMap(u => u.quiz);
    mockState.label = '6上社會全冊總挑戰（第 1～4 單元綜合）';
  }
  const count = scope === 'all' ? 20 : 15;
  mockState.questions = shuffleArr(pool).slice(0, count);
  mockState.index = 0;
  mockState.score = 0;
  mockState.correct = 0;
  mockState.answered = false;
  renderMockQuestion();
}

function renderMockQuestion() {
  const stage = document.getElementById('mainStage');
  const q = mockState.questions[mockState.index];
  const letters = ['A', 'B', 'C', 'D'];
  const opts = shuffleArr(q.options);

  stage.innerHTML = `
    <div class="section-card">
      <div class="card-header">
        <h2 class="card-title"><span>🏆</span><span>${mockState.label}</span></h2>
        <span class="badge-tag">第 ${mockState.index + 1} / ${mockState.questions.length} 題</span>
      </div>
      <div class="lab-btn-grid" style="margin-bottom:16px;">
        <button type="button" class="lab-btn" onclick="startMockExam('midterm')">📘 期中評量（1~2單元 15題）</button>
        <button type="button" class="lab-btn" onclick="startMockExam('final')">📗 期末評量（3~4單元 15題）</button>
        <button type="button" class="lab-btn" onclick="startMockExam('all')">🏆 全冊總挑戰（1~4單元 20題）</button>
      </div>
      <div class="quiz-item" id="mockCard">
        <div class="quiz-header">
          <div class="quiz-badge">📝</div>
          <div style="flex:1;">
            <span class="quiz-qnum">段考模擬第 ${mockState.index + 1} 題</span>
            <div class="quiz-text">${q.q}</div>
          </div>
        </div>
        <div class="quiz-options">
          ${opts.map((opt, idx) => `
            <button type="button" class="quiz-opt-btn" data-opt="${encodeURIComponent(opt)}" onclick="checkMockAns(this, '${encodeURIComponent(opt)}', '${encodeURIComponent(q.ans)}')">
              <span class="quiz-opt-letter">${letters[idx]}</span>
              <span>${opt}</span>
            </button>
          `).join('')}
        </div>
        <div class="quiz-explain" id="mockExp"><strong>🌏 小翰解析：</strong>${q.steps}</div>
      </div>
      <div style="margin-top:16px; display:flex; justify-content:flex-end;">
        <button type="button" class="btn-primary" id="mockNextBtn" style="display:none;" onclick="nextMockQuestion()">
          ${mockState.index === mockState.questions.length - 1 ? '查看模擬考成績 🏆 (Enter)' : '下一題 ➡️ (Enter)'}
        </button>
      </div>
    </div>
  `;
}

function checkMockAns(btn, encSel, encAns) {
  if (mockState.answered) return;
  mockState.answered = true;
  const sel = decodeURIComponent(encSel);
  const ans = decodeURIComponent(encAns);
  const card = document.getElementById('mockCard');
  card.querySelectorAll('.quiz-opt-btn').forEach(b => {
    b.disabled = true;
    if (decodeURIComponent(b.dataset.opt) === ans) b.classList.add('correct-opt');
  });
  if (sel === ans) {
    card.classList.add('correct-item');
    mockState.correct++;
    mockState.score += Math.round(100 / mockState.questions.length);
    playSound('correct');
    addScore(10);
  } else {
    btn.classList.add('wrong-opt');
    card.classList.add('wrong-item');
    playSound('wrong');
    resetCombo();
  }
  document.getElementById('mockExp').style.display = 'block';
  document.getElementById('mockNextBtn').style.display = 'inline-block';
}

function nextMockQuestion() {
  mockState.index++;
  mockState.answered = false;
  if (mockState.index >= mockState.questions.length) {
    const pct = Math.round((mockState.correct / mockState.questions.length) * 100);
    if (pct >= 80 && typeof confetti === 'function') {
      confetti({ particleCount: 110, spread: 80, origin: { y: 0.6 } });
    }
    document.getElementById('mainStage').innerHTML = `
      <div class="section-card" style="text-align:center; padding:32px 20px;">
        <div style="font-size:4.2rem; margin-bottom:10px;">${pct >= 80 ? '🏆' : '🌏'}</div>
        <h2 style="font-size:1.8rem; font-weight:900; color:var(--primary-dark); margin-bottom:8px;">${mockState.label} 完成！</h2>
        <div style="font-size:2.8rem; font-weight:900; color:#D97706; margin:12px 0;">${pct} 分</div>
        <p style="color:var(--text-muted); margin-bottom:20px;">共答對 ${mockState.correct} / ${mockState.questions.length} 題</p>
        <div style="display:flex; justify-content:center; gap:10px; flex-wrap:wrap;">
          <button type="button" class="btn-primary" onclick="startMockExam('midterm')">📘 重考期中評量</button>
          <button type="button" class="btn-primary" onclick="startMockExam('final')">📗 重考期末評量</button>
          <button type="button" class="btn-primary" onclick="startMockExam('all')">🏆 挑戰全冊 20 題</button>
        </div>
      </div>
    `;
  } else {
    renderMockQuestion();
  }
}

document.addEventListener('keydown', (e) => {
  if (e.isComposing) return;
  if (activeTab === 4 && e.key === 'Enter' && mockState.answered) {
    e.preventDefault();
    nextMockQuestion();
  }
});

document.addEventListener('DOMContentLoaded', () => {
  updateMascot('嗨！我是地球探險家小翰 🌏 一起精通理財、臺灣科技島與民主憲法吧！', 'happy');
  nextArcadeRound();
  renderUnit(0);
});
</script>
</body>
</html>
"""

html_output = HTML_TEMPLATE.replace("__INLINE_JSON__", INLINE_JSON)
with open(OUT_PATH, "w", encoding="utf-8") as f:
    f.write(html_output)

print(f"Generated {OUT_PATH} ({len(html_output):,} chars)")
