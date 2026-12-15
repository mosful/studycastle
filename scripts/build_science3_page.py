# -*- coding: utf-8 -*-
"""
產出 115 上國小康軒自然科學 3 上全冊互動學習頁面 (science3_curriculum.html)
整合 science3_full_curriculum_database.json（4 單元、12 活動、60 題真題）、
四大單元專屬互動實驗室、36 題洗牌不重複快答街機與期中／期末段考模擬。
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DB_PATH = os.path.join(BASE_DIR, "science3_full_curriculum_database.json")
OUT_PATH = os.path.join(BASE_DIR, "science3_curriculum.html")

with open(DB_PATH, "r", encoding="utf-8") as f:
    CURRICULUM_DATA = json.load(f)

INLINE_JSON = json.dumps(CURRICULUM_DATA, ensure_ascii=False)

HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<title>3上自然科學 115上康軒全冊探險城堡 (第1~4單元) | 學習城堡</title>
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<link rel="apple-touch-icon" href="favicon.svg">
<meta name="description" content="115上國小康軒自然科學三年級上學期全冊互動城堡！完整涵蓋多采多姿的植物、生活中的力、奇妙的空氣、廚房裡的科學4大單元12活動、4座互動實驗室、36題快答街機與60題練習簿及素養校卷真題！">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@600;700&family=Noto+Sans+TC:wght@400;500;700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="study-castle-ui.css">
<script src="study-castle-ui.js" defer></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/canvas-confetti/1.9.2/confetti.browser.min.js"></script>
<style>
  :root {
    --primary: #059669;
    --primary-light: #34D399;
    --primary-dark: #047857;
    --secondary: #0284C7;
    --accent: #F59E0B;
    --bg-gradient: linear-gradient(135deg, #ECFDF5 0%, #F0F9FF 50%, #FEFCE8 100%);
    --card-bg: rgba(255, 255, 255, 0.96);
    --border-color: #A7F3D0;
    --text-main: #0F172A;
    --text-muted: #475569;
    --radius-lg: 22px;
    --radius-md: 14px;
    --shadow-card: 0 12px 28px -6px rgba(5, 150, 105, 0.14);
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
    background: #D1FAE5;
    color: var(--primary-dark);
    padding: 3px 10px;
    border-radius: 999px;
    font-size: 0.8rem;
    font-weight: 800;
    border: 1px solid #6EE7B7;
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
    background: linear-gradient(135deg, #047857 0%, #059669 55%, #0284C7 100%);
    color: #FFFFFF;
    border-radius: var(--radius-lg);
    padding: 28px 26px;
    box-shadow: 0 14px 32px rgba(5, 150, 105, 0.24);
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 18px;
    position: relative;
    overflow: hidden;
  }
  .hero-content { max-width: 630px; }
  .hero-content h1 { font-size: clamp(1.55rem, 3.8vw, 2.15rem); font-weight: 900; margin-bottom: 8px; }
  .hero-content p { font-size: 1rem; color: #D1FAE5; line-height: 1.6; }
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
    background: linear-gradient(135deg, #0F172A 0%, #1E293B 100%);
    border: 3px solid #34D399;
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
  .arcade-title { font-size: 1.25rem; font-weight: 900; color: #6EE7B7; display: flex; align-items: center; gap: 8px; }
  .arcade-stage {
    background: rgba(15, 23, 42, 0.65);
    border: 2px dashed #34D399;
    border-radius: 16px;
    padding: 18px;
    text-align: center;
  }
  .arcade-q { font-size: 1.12rem; font-weight: 800; color: #FEF08A; margin-bottom: 14px; line-height: 1.55; }
  .arcade-opts { display: grid; grid-template-columns: repeat(2, 1fr); gap: 10px; }
  .btn-arcade {
    background: rgba(255, 255, 255, 0.1);
    color: #FFFFFF;
    border: 2px solid rgba(110, 231, 183, 0.5);
    border-radius: 12px;
    padding: 12px 14px;
    font-size: 0.98rem;
    font-weight: 800;
    cursor: pointer;
    transition: all 0.18s;
    font-family: inherit;
  }
  .btn-arcade:hover { background: rgba(52, 211, 153, 0.25); transform: translateY(-2px); }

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
    background: #ECFDF5;
    border-color: var(--primary);
    box-shadow: 0 5px 14px rgba(5, 150, 105, 0.18);
  }
  .unit-tab-num { display: block; font-size: 0.74rem; font-weight: 800; color: var(--primary-dark); }
  .unit-tab-title { display: block; font-size: 0.9rem; font-weight: 800; color: var(--text-main); margin-top: 2px; }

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
    border-bottom: 2px solid #ECFDF5;
    padding-bottom: 12px;
    margin-bottom: 18px;
  }
  .card-title { font-size: 1.38rem; font-weight: 900; color: var(--primary-dark); display: flex; align-items: center; gap: 10px; }

  /* 活動重點卡片 */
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

  /* 互動實驗室 */
  .lab-box {
    background: linear-gradient(180deg, #FFFFFF 0%, #F0FDF4 100%);
    border: 2px dashed #34D399;
    border-radius: 18px;
    padding: 20px;
    margin: 20px 0;
  }
  .lab-title { font-size: 1.18rem; font-weight: 900; color: var(--primary-dark); margin-bottom: 6px; display: flex; align-items: center; gap: 8px; }
  .lab-desc { font-size: 0.92rem; color: var(--text-muted); margin-bottom: 14px; }
  .lab-btn-grid { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 14px; }
  .lab-btn {
    background: #FFFFFF;
    border: 2px solid #A7F3D0;
    color: #065F46;
    border-radius: 12px;
    padding: 8px 14px;
    font-weight: 800;
    font-size: 0.92rem;
    cursor: pointer;
    transition: all 0.16s;
    font-family: inherit;
  }
  .lab-btn:hover, .lab-btn.active { background: #059669; color: #FFFFFF; border-color: #047857; }
  .lab-stage {
    background: #FFFFFF;
    border: 1.5px solid #CBD5E1;
    border-radius: 14px;
    padding: 16px;
  }

  /* 磁鐵實驗視覺 */
  .magnet-arena {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 28px;
    padding: 22px 10px;
    transition: gap 0.45s ease;
    flex-wrap: wrap;
  }
  .magnet-arena.attract { gap: 4px; }
  .magnet-arena.repel { gap: 90px; }
  .bar-magnet {
    display: inline-flex;
    border-radius: 10px;
    overflow: hidden;
    border: 2px solid #334155;
    box-shadow: 0 5px 12px rgba(15, 23, 42, 0.18);
    font-weight: 900;
    color: #FFFFFF;
  }
  .pole-n { background: #EF4444; padding: 12px 22px; }
  .pole-s { background: #2563EB; padding: 12px 22px; }

  /* 針筒空氣壓縮實驗 */
  .syringe-wrap {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 12px;
  }
  .syringe-body {
    width: 100%;
    max-width: 440px;
    height: 54px;
    border: 3px solid #334155;
    border-radius: 10px;
    position: relative;
    background: #F8FAFC;
    overflow: hidden;
    display: flex;
    align-items: center;
  }
  .syringe-plunger {
    height: 100%;
    background: linear-gradient(90deg, #94A3B8, #475569);
    transition: width 0.3s ease;
    display: flex;
    align-items: center;
    justify-content: flex-end;
    padding-right: 8px;
    color: #FFFFFF;
    font-weight: 900;
    font-size: 0.85rem;
  }
  .syringe-air {
    flex: 1;
    height: 100%;
    background: linear-gradient(90deg, #BAE6FD, #38BDF8);
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 900;
    color: #0C4A6E;
    font-size: 0.9rem;
    transition: all 0.3s ease;
  }

  /* 酸鹼試管實驗 */
  .tube-row {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 24px;
    flex-wrap: wrap;
    padding: 12px;
  }
  .test-tube {
    width: 82px;
    height: 146px;
    border: 4px solid #475569;
    border-top: none;
    border-radius: 0 0 42px 42px;
    position: relative;
    overflow: hidden;
    background: #F8FAFC;
  }
  .tube-liquid {
    position: absolute;
    bottom: 0;
    left: 0;
    right: 0;
    height: 68%;
    background: #9333EA;
    transition: background-color 0.5s ease;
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
  .vocab-meaning { font-size: 0.9rem; color: #475569; }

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
    background: #ECFDF5;
    border: 1.5px solid #A7F3D0;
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
  .quiz-opt-btn:hover:not(:disabled) { background: #ECFDF5; border-color: var(--primary-light); }
  .quiz-opt-letter {
    width: 24px;
    height: 24px;
    border-radius: 50%;
    background: #D1FAE5;
    color: #065F46;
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
    background: linear-gradient(135deg, #059669, #047857);
    color: #FFFFFF;
    border: none;
    border-radius: 12px;
    padding: 11px 22px;
    font-size: 1rem;
    font-weight: 800;
    cursor: pointer;
    font-family: inherit;
    box-shadow: 0 4px 12px rgba(5, 150, 105, 0.25);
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
      <span>🔬 3上自然科學探險城堡</span>
      <span class="badge-tag">115上康軒全冊</span>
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
      <h1>115上 康軒自然科學 3上全冊城堡</h1>
      <p>完整彙整康軒練習簿與素養校卷！涵蓋【多采多姿的植物】、【生活中的力】、【奇妙的空氣】、【廚房裡的科學】4 大單元、12 活動重點、4 座互動實驗室與 60 題精選真題！</p>
    </div>
    <div class="hero-mascot">
      <div class="mascot-svg" id="heroMascotSvg" aria-hidden="true"></div>
      <div class="mascot-bubble" id="mascotMsg">嗨！我是阿芽博士 🌱 一起動手做實驗、破解自然考題吧！</div>
    </div>
  </section>

  <!-- 全冊快答街機 -->
  <section class="arcade-box">
    <div class="arcade-header">
      <div class="arcade-title"><span>⚡</span><span>小小科學家・極速觀念快答（36 題洗牌不重複）</span></div>
      <div style="display:flex; gap:10px; font-weight:800; font-size:0.92rem;">
        <span style="background:rgba(255,255,255,0.14); padding:4px 12px; border-radius:999px;">過關：<span id="arcadeHits" style="color:#34D399;">0</span> 題</span>
        <span style="background:rgba(255,255,255,0.14); padding:4px 12px; border-radius:999px;">能量：<span id="arcadeScore" style="color:#FBBF24;">0</span></span>
      </div>
    </div>
    <div class="arcade-stage">
      <div class="arcade-q" id="arcadeQuestion">載入科學任務中...</div>
      <div class="arcade-opts" id="arcadeOptions"></div>
    </div>
  </section>

  <!-- 5 大分頁導覽 -->
  <nav class="unit-nav" id="unitTabs">
    <button type="button" class="unit-tab active" onclick="switchTab(0)">
      <span class="unit-tab-num">第一單元</span>
      <span class="unit-tab-title">🌿 多采多姿的植物</span>
    </button>
    <button type="button" class="unit-tab" onclick="switchTab(1)">
      <span class="unit-tab-num">第二單元</span>
      <span class="unit-tab-title">🧲 生活中的力</span>
    </button>
    <button type="button" class="unit-tab" onclick="switchTab(2)">
      <span class="unit-tab-num">第三單元</span>
      <span class="unit-tab-title">💨 奇妙的空氣</span>
    </button>
    <button type="button" class="unit-tab" onclick="switchTab(3)">
      <span class="unit-tab-num">第四單元</span>
      <span class="unit-tab-title">🧪 廚房裡的科學</span>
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

function renderSproutMascot(mood = 'happy') {
  const eyes = mood === 'cheer'
    ? `<path d="M23 39 Q27 34 31 39" stroke="#0F172A" stroke-width="2.5" fill="none" stroke-linecap="round"/>
       <path d="M41 39 Q45 34 49 39" stroke="#0F172A" stroke-width="2.5" fill="none" stroke-linecap="round"/>`
    : `<circle cx="27" cy="39" r="3.2" fill="#0F172A"/><circle cx="28" cy="38" r="1.1" fill="#FFF"/>
       <circle cx="45" cy="39" r="3.2" fill="#0F172A"/><circle cx="46" cy="38" r="1.1" fill="#FFF"/>`;
  const mouth = mood === 'cheer'
    ? `<path d="M30 47 Q36 53 42 47 Z" fill="#F43F5E"/>`
    : mood === 'encourage'
      ? `<path d="M32 49 Q36 46 40 49" stroke="#0F172A" stroke-width="2.4" fill="none" stroke-linecap="round"/>`
      : `<path d="M31 47 Q36 52 41 47" stroke="#0F172A" stroke-width="2.4" fill="none" stroke-linecap="round"/>`;
  return `
    <svg viewBox="0 0 72 72" width="100%" height="100%" role="img" aria-label="阿芽博士">
      <circle cx="36" cy="41" r="25" fill="#ECFDF5" stroke="#FFFFFF" stroke-width="3"/>
      <path d="M36 16 Q36 7 26 9 Q28 17 36 16 Z" fill="#34D399" stroke="#047857" stroke-width="1.8"/>
      <path d="M36 16 Q36 6 47 8 Q45 17 36 16 Z" fill="#10B981" stroke="#047857" stroke-width="1.8"/>
      <rect x="19" y="25" width="34" height="10" rx="5" fill="#38BDF8" stroke="#0369A1" stroke-width="2"/>
      <circle cx="28" cy="30" r="4" fill="#E0F2FE" stroke="#0369A1" stroke-width="1.6"/>
      <circle cx="44" cy="30" r="4" fill="#E0F2FE" stroke="#0369A1" stroke-width="1.6"/>
      ${eyes}
      <ellipse cx="21" cy="45" rx="3.4" ry="2" fill="#FDA4AF" opacity="0.85"/>
      <ellipse cx="51" cy="45" rx="3.4" ry="2" fill="#FDA4AF" opacity="0.85"/>
      ${mouth}
    </svg>
  `;
}

function updateMascot(msg, mood = 'happy') {
  const m = document.getElementById('mascotMsg');
  const s = document.getElementById('heroMascotSvg');
  if (m) m.textContent = msg;
  if (s) s.innerHTML = renderSproutMascot(mood);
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

// --- ⚡ 全冊 36 題快答街機（洗牌不重複牌庫） ---
const SCIENCE_ARCADE_BANK = [
  { q: "🌿 石頭、石桌和石椅都是由石頭製成，它們屬於生物還是非生物？", a: "非生物", wrongs: ["生物", "植物", "動物"] },
  { q: "🌿 榕樹和仙丹花不會移動，但會慢慢長大，所以它們是？", a: "生物（植物）", wrongs: ["非生物", "動物", "礦物"] },
  { q: "🌿 觀察不知名校園植物時，哪一個動作絕對「不可以」做？", a: "把果實放進嘴裡嘗味道", wrongs: ["用眼睛看花朵顏色", "用手掌比葉子大小", "輕輕摸樹幹觸感"] },
  { q: "🌿 甘藷葉的葉脈像網子一樣交錯生長，這是哪一種葉脈？", a: "網狀脈", wrongs: ["平行脈", "直線脈", "對生脈"] },
  { q: "🌿 葉子在莖和枝條上的排列方式（互生、對生、輪生）稱為什麼？", a: "葉序", wrongs: ["葉緣", "葉脈", "葉柄"] },
  { q: "🌿 樟樹和木棉粗壯高大的莖屬於哪一種莖？", a: "木本莖", wrongs: ["草本莖", "藤本莖", "鬚本莖"] },
  { q: "🌿 絲瓜和牽牛花會纏繞在竹竿上生長，它們的莖是？", a: "藤本莖", wrongs: ["木本莖", "草本莖", "軸本莖"] },
  { q: "🌿 植物生長所需的水分主要由哪個構造吸收？", a: "根", wrongs: ["莖", "花瓣", "花粉"] },
  { q: "🌿 小白菜有一條主根旁邊長滿細小支根，這是哪種根？", a: "軸根", wrongs: ["鬚根", "氣生根", "浮根"] },
  { q: "🌿 植物繁殖時，必須把雄蕊頂端的「花粉」傳播到哪裡？", a: "雌蕊", wrongs: ["花萼", "葉柄", "樹根"] },
  { q: "🌿 臺灣欒樹的果實像輕輕的氣球，主要靠什麼傳播種子？", a: "隨風飄揚", wrongs: ["水力漂流", "鉤在皮毛", "動物採食"] },
  { q: "🌿 傳統木筏或拼板舟主要是利用植物的哪個構造製作？", a: "莖", wrongs: ["根", "花", "葉"] },
  { q: "🧲 力的三要素不包含下列哪一項？", a: "力的粗細", wrongs: ["力的大小", "力的方向", "力的作用點"] },
  { q: "🧲 用線段表示力的時候，線段的「箭頭」代表什麼？", a: "力的方向", wrongs: ["力的大小", "物體重量", "物體顏色"] },
  { q: "🧲 用線段表示力的時候，線段的「長短」代表什麼？", a: "力的大小", wrongs: ["力的方向", "力的溫度", "力的顏色"] },
  { q: "🧲 磁鐵主要可以吸住哪一種材質的物品？", a: "鐵製品", wrongs: ["塑膠製品", "木頭製品", "紙製品"] },
  { q: "🧲 兩個磁鐵的 N 極互相靠近時，會發生什麼現象？", a: "互相排斥（同極相斥）", wrongs: ["互相吸引", "沒有反應", "磁力消失"] },
  { q: "🧲 磁鐵哪一個部位的磁力最強？", a: "兩端的磁極（N極與S極）", wrongs: ["正中央", "只有N極", "到處一樣強"] },
  { q: "🧲 用塑膠袋包住磁鐵也能吸起鐵粉，這證明了什麼？", a: "隔著物品仍具有磁力", wrongs: ["磁鐵能吸塑膠", "鐵粉沒有重量", "塑膠有磁力"] },
  { q: "🧲 按壓式原子筆是應用哪一種力控制筆心縮回？", a: "彈力", wrongs: ["磁力", "風力", "浮力"] },
  { q: "🧲 馬桶水箱裡的浮球與游泳浮板，都是利用哪一種力？", a: "水的浮力", wrongs: ["彈力", "磁力", "風力"] },
  { q: "🧲 想讓實心膠泥浮在水面上，可以把它捏成什麼形狀？", a: "船形（中空）", wrongs: ["實心球形", "長條形", "正方體"] },
  { q: "🧲 水車轉動與水槍射倒空罐，是利用水的什麼特性？", a: "水可以傳送動力", wrongs: ["水有磁力", "水有彈力", "水會發光"] },
  { q: "🧲 沉入水底的石頭或彈珠，有沒有受到水的浮力作用？", a: "有受到浮力作用", wrongs: ["完全沒有浮力", "只有浮起來才有", "水太冷才有"] },
  { q: "💨 紙團塞緊杯底、杯口朝下垂直壓入水中再取出，紙團會？", a: "保持乾燥（空氣占有空間）", wrongs: ["完全溼透", "變成藍色", "溶化不見"] },
  { q: "💨 下列哪一種物品放入水中，會從縫隙冒出小氣泡？", a: "粉筆", wrongs: ["鐵尺", "剪刀", "金屬鑰匙"] },
  { q: "💨 堵住空注射筒的筒口往下壓活塞再放手，活塞會？", a: "向上彈回（空氣可被壓縮）", wrongs: ["卡死不動", "繼續往下掉", "裂開"] },
  { q: "💨 風越強，代表空氣流動的速度越？", a: "越快", wrongs: ["越慢", "完全靜止", "不變"] },
  { q: "💨 帆船航行與蒲公英傳播種子，主要是利用什麼力量？", a: "空氣流動（風）", wrongs: ["磁力", "陽光照射", "打雷"] },
  { q: "💨 哪一種行為有助於維護空氣清新乾淨？", a: "多搭乘大眾運輸或騎單車", wrongs: ["露天燃燒垃圾", "砍伐森林", "焚燒稻草"] },
  { q: "🧪 讀取量筒中的水量刻度時，眼睛應該怎麼看？", a: "平視水位中央最低處", wrongs: ["平視水位最高處", "從正上方往下看", "從下方往上看"] },
  { q: "🧪 下列哪一種廚房材料「不能」完全溶解在水中？", a: "黑胡椒粒", wrongs: ["食鹽", "砂糖", "小蘇打粉"] },
  { q: "🧪 做溶解實驗時，為什麼要用「平匙」舀取食鹽？", a: "確保每次舀取的份量相同", wrongs: ["省錢省鹽", "比較美觀", "讓水變熱"] },
  { q: "🧪 加入第 4 平匙食鹽後杯底開始有沉澱，代表最多溶解幾平匙？", a: "3 平匙", wrongs: ["4 平匙", "5 平匙", "2 平匙"] },
  { q: "🧪 紫色高麗菜汁滴入酸性水溶液（如檸檬酸水、醋）會變什麼顏色？", a: "偏紅色", wrongs: ["偏藍綠色", "維持紫色", "變透明"] },
  { q: "🧪 紫色高麗菜汁滴入小蘇打水（鹼性）會變成什麼顏色？", a: "偏藍綠色", wrongs: ["偏紅色", "維持紫色", "偏黃白色"] }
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
    arcadeDeck = shuffleArr(SCIENCE_ARCADE_BANK);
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
    updateMascot('🌟 太棒了！自然小科學家連連得分！', 'cheer');
    setTimeout(() => nextArcadeRound(), 380);
  } else {
    playSound('wrong');
    btn.style.background = '#EF4444';
    btn.style.borderColor = '#F87171';
    updateMascot('💡 再想一下喔，看看題目關鍵字！', 'encourage');
    setTimeout(() => { btn.style.background = ''; btn.style.borderColor = ''; }, 420);
  }
}

// --- 單元互動實驗室 HTML 與邏輯 ---
function getUnitLabHtml(labType) {
  if (labType === 'plant') {
    return `
      <div class="lab-box">
        <div class="lab-title"><span>🌱</span><span>互動實驗室 1：植物身體與花朵構造解剖台</span></div>
        <div class="lab-desc">點擊下方植物的各個部位，看看它們如何幫助植物生長、獲取陽光水分與繁衍後代！</div>
        <div class="lab-btn-grid">
          <button type="button" class="lab-btn active" onclick="showPlantPart('root', this)">🫚 根（軸根／鬚根）</button>
          <button type="button" class="lab-btn" onclick="showPlantPart('stem', this)">🪵 莖（木本／草本／藤本）</button>
          <button type="button" class="lab-btn" onclick="showPlantPart('leaf', this)">🍃 葉（葉序／葉脈）</button>
          <button type="button" class="lab-btn" onclick="showPlantPart('flower', this)">🌺 花（雄蕊／雌蕊／花粉）</button>
          <button type="button" class="lab-btn" onclick="showPlantPart('fruit', this)">🍉 果實與種子傳播</button>
        </div>
        <div class="lab-stage" id="plantLabOutput"></div>
      </div>
    `;
  }
  if (labType === 'magnet') {
    return `
      <div class="lab-box">
        <div class="lab-title"><span>🧲</span><span>互動實驗室 2：磁極「同極相斥、異極相吸」模擬器</span></div>
        <div class="lab-desc">選擇左右兩塊長條磁鐵靠近的磁極組合，按下靠近測試，觀察磁鐵會吸在一起還是彈開！</div>
        <div class="lab-btn-grid">
          <button type="button" class="lab-btn active" onclick="runMagnetSim('NS', this)">🔴 N 極 ↔ S 極 🔵（異極）</button>
          <button type="button" class="lab-btn" onclick="runMagnetSim('SN', this)">🔵 S 極 ↔ N 極 🔴（異極）</button>
          <button type="button" class="lab-btn" onclick="runMagnetSim('NN', this)">🔴 N 極 ↔ N 極 🔴（同極）</button>
          <button type="button" class="lab-btn" onclick="runMagnetSim('SS', this)">🔵 S 極 ↔ S 極 🔵（同極）</button>
        </div>
        <div class="lab-stage">
          <div class="magnet-arena attract" id="magnetArena">
            <div class="bar-magnet" id="magLeft"><span class="pole-s">S</span><span class="pole-n">N</span></div>
            <div class="bar-magnet" id="magRight"><span class="pole-s">S</span><span class="pole-n">N</span></div>
          </div>
          <div id="magnetConclusion" style="text-align:center; font-weight:800; color:#047857; margin-top:6px;"></div>
        </div>
      </div>
    `;
  }
  if (labType === 'air') {
    return `
      <div class="lab-box">
        <div class="lab-title"><span>💉</span><span>互動實驗室 3：堵住筒口的空氣注射筒壓縮實驗</span></div>
        <div class="lab-desc">用手指堵住裝滿空氣的注射筒前端，拖動滑桿或按按鈕壓下活塞，再鬆開手看看活塞會怎樣！</div>
        <div class="lab-btn-grid">
          <button type="button" class="lab-btn" onclick="setSyringePress(10)">💨 原始狀態（未壓縮）</button>
          <button type="button" class="lab-btn" onclick="setSyringePress(45)">⬇️ 輕壓活塞</button>
          <button type="button" class="lab-btn" onclick="setSyringePress(72)">⬇️⬇️ 用力壓到底！</button>
          <button type="button" class="lab-btn active" onclick="releaseSyringe()">🖐️ 鬆開手！（觀察彈回）</button>
        </div>
        <div class="lab-stage syringe-wrap">
          <div class="syringe-body">
            <div class="syringe-plunger" id="syringePlunger" style="width:15%;">活塞</div>
            <div class="syringe-air" id="syringeAir">💨 筒內空氣（100% 體積）</div>
          </div>
          <input type="range" id="syringeRange" min="10" max="75" value="15" style="width:100%; max-width:440px; accent-color:#0284C7;" oninput="setSyringePress(this.value)">
          <div id="syringeConclusion" style="font-weight:800; color:#0369A1; text-align:center;"></div>
        </div>
      </div>
    `;
  }
  return `
    <div class="lab-box">
      <div class="lab-title"><span>🧪</span><span>互動實驗室 4：紫色高麗菜汁酸鹼變色檢測台</span></div>
      <div class="lab-desc">點選不同的廚房水溶液，滴入「紫色高麗菜汁」觀察試管即時變色，輕鬆記住酸、中、鹼顏色！</div>
      <div class="lab-btn-grid">
        <button type="button" class="lab-btn active" onclick="testAcidBase('lemon', this)">🍋 檸檬酸水</button>
        <button type="button" class="lab-btn" onclick="testAcidBase('vinegar', this)">🍶 食用醋</button>
        <button type="button" class="lab-btn" onclick="testAcidBase('salt', this)">🧂 食鹽水</button>
        <button type="button" class="lab-btn" onclick="testAcidBase('sugar', this)">🍬 砂糖水</button>
        <button type="button" class="lab-btn" onclick="testAcidBase('soda', this)">🧼 小蘇打水</button>
      </div>
      <div class="lab-stage">
        <div class="tube-row">
          <div class="test-tube"><div class="tube-liquid" id="tubeLiquid"></div></div>
          <div id="acidBaseInfo" style="max-width:460px; font-size:0.98rem; line-height:1.7;"></div>
        </div>
      </div>
    </div>
  `;
}

function showPlantPart(part, btn) {
  if (btn) {
    btn.parentElement.querySelectorAll('.lab-btn').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
  }
  const map = {
    root: '<strong>🫚 根的功能與分類：</strong><br>• 抓住土壤、固定植物身體，並吸收生長所需的水分（澆水要澆在土壤裡！）。<br>• <strong>軸根</strong>（一條主根＋細小支根）：小白菜、莧菜。<br>• <strong>鬚根</strong>（細細散開像鬍鬚）：蔥、稻米。',
    stem: '<strong>🪵 莖的功能與分類：</strong><br>• 支撐植物身體並輸送水分與養分，也可用於製作木筏、拼板舟與家具。<br>• <strong>木本莖</strong>：樟樹、榕樹、木棉（粗壯硬挺）；<strong>草本莖</strong>：長春花（較柔軟）；<strong>藤本莖</strong>：絲瓜、牽牛花（需攀爬纏繞）。',
    leaf: '<strong>🍃 葉子的特徵與葉序：</strong><br>• 葉子構造包含：葉形、葉緣、葉脈與葉柄。<br>• <strong>葉脈</strong>：甘藷葉交錯如網是「網狀脈」；稻葉、玉米葉直線排列是「平行脈」。<br>• <strong>葉序</strong>：葉片在莖上的排列方式（一節兩片為「對生」、交錯為「互生」、三片以上為「輪生」），可幫助獲得更多陽光！',
    flower: '<strong>🌺 花朵的五大構造：</strong><br>• 包含：<strong>花萼、花瓣、雄蕊、雌蕊</strong>，以及雄蕊頂端的<strong>花粉</strong>。<br>• 鮮豔花瓣與香味可吸引昆蟲或動物前來採食，順便把花粉傳播到「<strong>雌蕊</strong>」完成繁殖！',
    fruit: '<strong>🍉 果實與種子傳播：</strong><br>• 果實裡通常藏有種子，但不同果實的種子數量不相同（如木瓜很多、芒果 1 顆）。<br>• <strong>傳播方式</strong>：木瓜（吸引動物採食）、臺灣欒樹（氣球般隨風飄揚）、鬼針草（鉤在皮毛）、椰子（水力漂流）。'
  };
  const out = document.getElementById('plantLabOutput');
  if (out) out.innerHTML = map[part] || '';
}

function runMagnetSim(mode, btn) {
  if (btn) {
    btn.parentElement.querySelectorAll('.lab-btn').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
  }
  const arena = document.getElementById('magnetArena');
  const left = document.getElementById('magLeft');
  const right = document.getElementById('magRight');
  const info = document.getElementById('magnetConclusion');
  if (!arena || !left || !right || !info) return;

  const isAttract = (mode === 'NS' || mode === 'SN');
  arena.classList.remove('attract', 'repel');
  arena.classList.add(isAttract ? 'attract' : 'repel');

  if (mode === 'NS') {
    left.innerHTML = '<span class="pole-s">S</span><span class="pole-n">N</span>';
    right.innerHTML = '<span class="pole-s">S</span><span class="pole-n">N</span>';
    info.innerHTML = '🧲 <strong>N 極 靠近 S 極（異極相吸）</strong>：兩塊磁鐵緊緊吸在一起！';
    info.style.color = '#047857';
  } else if (mode === 'SN') {
    left.innerHTML = '<span class="pole-n">N</span><span class="pole-s">S</span>';
    right.innerHTML = '<span class="pole-n">N</span><span class="pole-s">S</span>';
    info.innerHTML = '🧲 <strong>S 極 靠近 N 極（異極相吸）</strong>：兩塊磁鐵緊緊吸在一起！';
    info.style.color = '#047857';
  } else if (mode === 'NN') {
    left.innerHTML = '<span class="pole-s">S</span><span class="pole-n">N</span>';
    right.innerHTML = '<span class="pole-n">N</span><span class="pole-s">S</span>';
    info.innerHTML = '💥 <strong>N 極 靠近 N 極（同極相斥）</strong>：相同磁極互相推開排斥！';
    info.style.color = '#DC2626';
  } else {
    left.innerHTML = '<span class="pole-n">N</span><span class="pole-s">S</span>';
    right.innerHTML = '<span class="pole-s">S</span><span class="pole-n">N</span>';
    info.innerHTML = '💥 <strong>S 極 靠近 S 極（同極相斥）</strong>：相同磁極互相推開排斥！';
    info.style.color = '#DC2626';
  }
}

function setSyringePress(val) {
  const num = parseInt(val, 10);
  const plunger = document.getElementById('syringePlunger');
  const air = document.getElementById('syringeAir');
  const range = document.getElementById('syringeRange');
  const info = document.getElementById('syringeConclusion');
  if (!plunger || !air || !info) return;
  if (range) range.value = num;
  plunger.style.width = `${num}%`;
  const airPct = Math.round(((100 - num) / 90) * 100);
  air.textContent = num > 55 ? `⚡ 高度壓縮！（約 ${airPct}%）` : `💨 筒內空氣（約 ${airPct}%）`;
  air.style.background = num > 55 ? 'linear-gradient(90deg, #38BDF8, #0284C7)' : 'linear-gradient(90deg, #BAE6FD, #38BDF8)';
  air.style.color = num > 55 ? '#FFFFFF' : '#0C4A6E';
  info.innerHTML = num > 25
    ? '✅ <strong>實驗觀察：</strong>堵住筒口後活塞仍能往下壓，證明<strong>空氣占有空間且可以被壓縮</strong>！按「🖐️ 鬆開手」看看會發生什麼！'
    : '💡 筒內裝滿看不見的空氣！試著把活塞往下壓，觀察空氣體積被壓縮的變化。';
}

function releaseSyringe() {
  playSound('correct');
  setSyringePress(12);
  const info = document.getElementById('syringeConclusion');
  if (info) {
    info.innerHTML = '🚀 <strong>鬆手彈回！</strong>被壓縮的空氣想要恢復原本空間，所以會把活塞「<strong>向上推回</strong>」！空氣槍也是利用這個原理喔！';
  }
}

function testAcidBase(kind, btn) {
  if (btn) {
    btn.parentElement.querySelectorAll('.lab-btn').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
  }
  const liquid = document.getElementById('tubeLiquid');
  const info = document.getElementById('acidBaseInfo');
  if (!liquid || !info) return;
  const cases = {
    lemon: { color: '#E11D48', name: '檸檬酸水', type: '酸性水溶液', res: '偏紅色', tip: '紫色高麗菜汁遇到酸性水溶液（檸檬酸水、醋）會變成<strong>偏紅色</strong>！' },
    vinegar: { color: '#F43F5E', name: '食用醋', type: '酸性水溶液', res: '偏紅色', tip: '食用醋屬於酸性，滴入紫色高麗菜汁同樣呈現<strong>偏紅色</strong>！' },
    salt: { color: '#9333EA', name: '食鹽水', type: '中性水溶液', res: '維持紫色（不變色）', tip: '常考陷阱！食鹽水是<strong>中性</strong>，滴入紫色高麗菜汁不會變色，維持原本的<strong>紫色</strong>！' },
    sugar: { color: '#7E22CE', name: '砂糖水', type: '中性水溶液', res: '維持紫色（不變色）', tip: '常考陷阱！砂糖水也是<strong>中性</strong>，不會改變紫色高麗菜汁的顏色！' },
    soda: { color: '#0D9488', name: '小蘇打水', type: '鹼性水溶液', res: '偏藍綠色', tip: '小蘇打水呈<strong>鹼性</strong>（常用來清潔餐具），遇紫色高麗菜汁會變成<strong>偏藍綠色</strong>！' }
  };
  const c = cases[kind];
  liquid.style.backgroundColor = c.color;
  info.innerHTML = `
    <div style="font-size:1.15rem; font-weight:900; color:${c.color}; margin-bottom:4px;">💧 滴入「${c.name}」➔ ${c.res}</div>
    <div><strong>酸鹼性質：</strong>${c.type}</div>
    <div><strong>實驗筆記：</strong>${c.tip}</div>
  `;
}

// --- 渲染單元與段考模擬 ---
let mockState = { questions: [], index: 0, score: 0, correct: 0, answered: false, label: '期中評量（第1~2單元）' };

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
        <span class="badge-tag">3 大活動重點 ＋ 互動實驗 ＋ ${unit.quiz.length} 題真題</span>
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

      <h3 style="margin:18px 0 8px; color:var(--primary-dark); font-size:1.15rem;">🗂️ 核心科學名詞速查卡</h3>
      <div class="vocab-grid">
        ${unit.vocab.map(v => `
          <div class="vocab-card">
            <div class="vocab-word">📌 ${v.word}</div>
            <div class="vocab-meaning">${v.meaning}</div>
          </div>
        `).join('')}
      </div>

      <h3 style="margin:22px 0 12px; color:var(--text-main); font-size:1.18rem;">✏️ 康軒練習簿與素養校卷真題闖關（選項自動隨機化）</h3>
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
                <strong>🦉 阿芽博士解析：</strong>${q.steps}
              </div>
            </div>
          `;
        }).join('')}
      </div>
    </div>
  `;

  stage.innerHTML = html;
  if (unit.labType === 'plant') showPlantPart('root');
  if (unit.labType === 'magnet') runMagnetSim('NS');
  if (unit.labType === 'air') setSyringePress(15);
  if (unit.labType === 'acidbase') testAcidBase('lemon');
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
    updateMascot('🎯 答對了！這個自然觀念你完全掌握囉！', 'cheer');
  } else {
    btn.classList.add('wrong-opt');
    card.classList.add('wrong-item');
    playSound('wrong');
    resetCombo();
    updateMascot('🌱 沒關係，看看阿芽博士解析，馬上就記起來！', 'encourage');
  }
  exp.style.display = 'block';
}

function startMockExam(scope) {
  let pool = [];
  if (scope === 'midterm') {
    pool = [...INLINE_CURRICULUM[0].quiz, ...INLINE_CURRICULUM[1].quiz];
    mockState.label = '期中評量模擬（第 1～2 單元：植物與力）';
  } else if (scope === 'final') {
    pool = [...INLINE_CURRICULUM[2].quiz, ...INLINE_CURRICULUM[3].quiz];
    mockState.label = '期末評量模擬（第 3～4 單元：空氣與廚房科學）';
  } else {
    pool = INLINE_CURRICULUM.flatMap(u => u.quiz);
    mockState.label = '3上全冊總挑戰（第 1～4 單元綜合）';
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
        <div class="quiz-explain" id="mockExp"><strong>🦉 阿芽博士解析：</strong>${q.steps}</div>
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
        <div style="font-size:4.2rem; margin-bottom:10px;">${pct >= 80 ? '🏆' : '🌱'}</div>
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
  updateMascot('嗨！我是阿芽博士 🌱 一起動手做實驗、破解自然考題吧！', 'happy');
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
