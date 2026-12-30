# -*- coding: utf-8 -*-
"""
產出 115 上國小康軒自然科學 6 上全冊互動學習頁面 (science6_curriculum.html)
整合 science6_full_curriculum_database.json（4 單元、12 活動、60 題真題）、
4 座六年級專屬互動實驗室（含水溶液三合一檢測台與電磁鐵變因控制模擬器）、
36 題洗牌不重複快答街機與期中／期末段考模擬。
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DB_PATH = os.path.join(BASE_DIR, "science6_full_curriculum_database.json")
OUT_PATH = os.path.join(BASE_DIR, "science6_curriculum.html")

with open(DB_PATH, "r", encoding="utf-8") as f:
    CURRICULUM_DATA = json.load(f)

INLINE_JSON = json.dumps(CURRICULUM_DATA, ensure_ascii=False)

HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<title>6上自然科學 115上康軒全冊探險城堡 (第1~4單元) | 學習城堡</title>
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<link rel="apple-touch-icon" href="favicon.svg">
<meta name="description" content="115上國小康軒自然科學六年級上學期全冊互動城堡！完整涵蓋探索天氣的變化、水溶液（LED導電／石蕊／蝶豆花）、動物大解密（運動／呼吸／仿生）、電磁作用4大單元12活動、4座互動實驗室、36題快答街機與60題真題！">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@600;700&family=Noto+Sans+TC:wght@400;500;700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="study-castle-ui.css">
<script src="study-castle-ui.js" defer></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/canvas-confetti/1.9.2/confetti.browser.min.js"></script>
<style>
  :root {
    --primary: #0284C7;
    --primary-light: #38BDF8;
    --primary-dark: #0369A1;
    --secondary: #4F46E5;
    --accent: #10B981;
    --bg-gradient: linear-gradient(135deg, #F0F9FF 0%, #EEF2FF 55%, #ECFDF5 100%);
    --card-bg: rgba(255, 255, 255, 0.96);
    --border-color: #BAE6FD;
    --text-main: #0F172A;
    --text-muted: #475569;
    --radius-lg: 22px;
    --radius-md: 14px;
    --shadow-card: 0 12px 28px -6px rgba(2, 132, 199, 0.14);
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
    background: #E0F2FE;
    color: var(--primary-dark);
    padding: 3px 10px;
    border-radius: 999px;
    font-size: 0.8rem;
    font-weight: 800;
    border: 1px solid #7DD3FC;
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
    background: linear-gradient(135deg, #1E3A8A 0%, #0284C7 55%, #0D9488 100%);
    color: #FFFFFF;
    border-radius: var(--radius-lg);
    padding: 28px 26px;
    box-shadow: 0 14px 32px rgba(2, 132, 199, 0.25);
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 18px;
  }
  .hero-content { max-width: 630px; }
  .hero-content h1 { font-size: clamp(1.55rem, 3.8vw, 2.15rem); font-weight: 900; margin-bottom: 8px; }
  .hero-content p { font-size: 1rem; color: #E0F2FE; line-height: 1.6; }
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
    background: linear-gradient(135deg, #0F172A 0%, #1E1B4B 100%);
    border: 3px solid #38BDF8;
    border-radius: var(--radius-lg);
    padding: 20px 24px;
    color: #FFFFFF;
    box-shadow: 0 12px 26px rgba(15, 23, 42, 0.3);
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
  .arcade-title { font-size: 1.25rem; font-weight: 900; color: #7DD3FC; display: flex; align-items: center; gap: 8px; }
  .arcade-stage {
    background: rgba(15, 23, 42, 0.65);
    border: 2px dashed #38BDF8;
    border-radius: 16px;
    padding: 18px;
    text-align: center;
  }
  .arcade-q { font-size: 1.12rem; font-weight: 800; color: #FEF08A; margin-bottom: 14px; line-height: 1.55; }
  .arcade-opts { display: grid; grid-template-columns: repeat(2, 1fr); gap: 10px; }
  .btn-arcade {
    background: rgba(255, 255, 255, 0.1);
    color: #FFFFFF;
    border: 2px solid rgba(125, 211, 252, 0.5);
    border-radius: 12px;
    padding: 12px 14px;
    font-size: 0.98rem;
    font-weight: 800;
    cursor: pointer;
    transition: all 0.18s;
    font-family: inherit;
  }
  .btn-arcade:hover { background: rgba(56, 189, 248, 0.25); transform: translateY(-2px); }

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
    background: #F0F9FF;
    border-color: var(--primary);
    box-shadow: 0 5px 14px rgba(2, 132, 199, 0.18);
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
    border-bottom: 2px solid #E0F2FE;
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

  /* 互動實驗室 */
  .lab-box {
    background: linear-gradient(180deg, #FFFFFF 0%, #F0F9FF 100%);
    border: 2px dashed #38BDF8;
    border-radius: 18px;
    padding: 20px;
    margin: 20px 0;
  }
  .lab-title { font-size: 1.18rem; font-weight: 900; color: var(--primary-dark); margin-bottom: 6px; display: flex; align-items: center; gap: 8px; }
  .lab-desc { font-size: 0.92rem; color: var(--text-muted); margin-bottom: 14px; }
  .lab-btn-grid { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 14px; }
  .lab-btn {
    background: #FFFFFF;
    border: 2px solid #7DD3FC;
    color: #0369A1;
    border-radius: 12px;
    padding: 8px 14px;
    font-weight: 800;
    font-size: 0.92rem;
    cursor: pointer;
    transition: all 0.16s;
    font-family: inherit;
  }
  .lab-btn:hover, .lab-btn.active { background: #0284C7; color: #FFFFFF; border-color: #0369A1; }
  .lab-stage {
    background: #FFFFFF;
    border: 1.5px solid #BAE6FD;
    border-radius: 14px;
    padding: 16px;
    line-height: 1.7;
  }

  /* 水溶液三合一檢測台 */
  .sol-meter-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 12px;
    margin-bottom: 12px;
  }
  .sol-meter-card {
    background: #F8FAFC;
    border: 1.5px solid #CBD5E1;
    border-radius: 12px;
    padding: 12px;
    text-align: center;
  }
  .led-bulb {
    width: 46px;
    height: 46px;
    border-radius: 50%;
    margin: 6px auto 8px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.45rem;
    transition: all 0.3s ease;
    background: #E2E8F0;
  }
  .led-bulb.on {
    background: #FEF08A;
    box-shadow: 0 0 22px #FACC15, 0 0 8px #F59E0B;
  }
  .litmus-strips {
    display: flex;
    justify-content: center;
    gap: 12px;
    margin: 8px 0;
  }
  .litmus-strip {
    width: 34px;
    height: 46px;
    border-radius: 6px;
    border: 1.5px solid #475569;
    display: flex;
    align-items: flex-end;
    justify-content: center;
    font-size: 0.72rem;
    font-weight: 900;
    color: #FFFFFF;
    padding-bottom: 3px;
    transition: background-color 0.35s ease;
  }
  .bf-cup {
    width: 54px;
    height: 46px;
    border: 2.5px solid #475569;
    border-top: none;
    border-radius: 0 0 18px 18px;
    margin: 8px auto;
    transition: background-color 0.4s ease;
  }

  /* 電磁鐵控制盤 */
  .em-controls {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(190px, 1fr));
    gap: 10px;
    margin-bottom: 14px;
  }
  .em-ctrl-card {
    background: #F8FAFC;
    border: 1.5px solid #CBD5E1;
    border-radius: 12px;
    padding: 10px 12px;
  }
  .em-ctrl-card label { display: block; font-weight: 800; font-size: 0.86rem; color: #0369A1; margin-bottom: 6px; }
  .em-select {
    width: 100%;
    padding: 7px 10px;
    border-radius: 8px;
    border: 1.5px solid #7DD3FC;
    font-weight: 700;
    font-family: inherit;
    background: #FFFFFF;
  }
  .em-visual-bar {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 16px;
    flex-wrap: wrap;
    padding: 14px;
    background: #0F172A;
    color: #F8FAFC;
    border-radius: 14px;
    margin-bottom: 10px;
  }
  .em-pole {
    padding: 8px 16px;
    border-radius: 10px;
    font-weight: 900;
    font-size: 1rem;
  }
  .em-pole.n { background: #EF4444; }
  .em-pole.s { background: #2563EB; }
  .em-pole.off { background: #64748B; }

  /* 名詞卡 */
  .vocab-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
    gap: 10px;
    margin: 14px 0 22px;
  }
  .vocab-card {
    background: #EEF2FF;
    border: 1.5px solid #C7D2FE;
    border-radius: 12px;
    padding: 12px 14px;
  }
  .vocab-word { font-weight: 900; color: #3730A3; font-size: 1rem; margin-bottom: 4px; }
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
    background: #E0F2FE;
    border: 1.5px solid #7DD3FC;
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
  .quiz-opt-btn:hover:not(:disabled) { background: #F0F9FF; border-color: var(--primary-light); }
  .quiz-opt-letter {
    width: 24px;
    height: 24px;
    border-radius: 50%;
    background: #E0F2FE;
    color: #0369A1;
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
    background: linear-gradient(135deg, #0284C7, #0369A1);
    color: #FFFFFF;
    border: none;
    border-radius: 12px;
    padding: 11px 22px;
    font-size: 1rem;
    font-weight: 800;
    cursor: pointer;
    font-family: inherit;
    box-shadow: 0 4px 12px rgba(2, 132, 199, 0.25);
  }
  .btn-primary:hover { transform: translateY(-2px); }

  @media (max-width: 768px) {
    .unit-nav { grid-template-columns: repeat(2, 1fr); }
    .arcade-opts, .quiz-options, .sol-meter-grid { grid-template-columns: 1fr; }
    .section-card { padding: 16px; }
  }
</style>
</head>
<body>

<header class="top-navbar">
  <div class="nav-left">
    <a href="portal.html" class="back-btn">🏰 返回學習城堡</a>
    <div class="nav-brand">
      <span>⚡ 6上自然科學探險城堡</span>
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
      <h1>115上 康軒自然科學 6上全冊城堡</h1>
      <p>完整彙整康軒練習簿、素養校卷與新挑戰測驗卷！涵蓋【探索天氣的變化】、【水溶液】、【動物大解密】、【電磁作用】4 大單元、12 活動、4 座高互動實驗室與 60 題素養真題！</p>
    </div>
    <div class="hero-mascot">
      <div class="mascot-svg" id="heroMascotSvg" aria-hidden="true"></div>
      <div class="mascot-bubble" id="mascotMsg">嗨！我是電寶科學家 ⚡ 一起挑戰天氣、水溶液、仿生與電磁鐵吧！</div>
    </div>
  </section>

  <!-- 全冊快答街機 -->
  <section class="arcade-box">
    <div class="arcade-header">
      <div class="arcade-title"><span>⚡</span><span>自然科學極速解密快答（36 題洗牌不重複）</span></div>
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
      <span class="unit-tab-title">🌦️ 探索天氣變化</span>
    </button>
    <button type="button" class="unit-tab" onclick="switchTab(1)">
      <span class="unit-tab-num">第二單元</span>
      <span class="unit-tab-title">🧪 水溶液大解密</span>
    </button>
    <button type="button" class="unit-tab" onclick="switchTab(2)">
      <span class="unit-tab-num">第三單元</span>
      <span class="unit-tab-title">🐾 動物大解密</span>
    </button>
    <button type="button" class="unit-tab" onclick="switchTab(3)">
      <span class="unit-tab-num">第四單元</span>
      <span class="unit-tab-title">⚡ 電磁作用</span>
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

function renderVoltMascot(mood = 'happy') {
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
    <svg viewBox="0 0 72 72" width="100%" height="100%" role="img" aria-label="電寶科學家">
      <circle cx="36" cy="40" r="26" fill="#E0F2FE" stroke="#FFFFFF" stroke-width="3"/>
      <polygon points="36,4 30,19 37,19 33,29 44,15 37,15" fill="#FACC15" stroke="#B45309" stroke-width="1.4" stroke-linejoin="round"/>
      <rect x="18" y="25" width="36" height="31" rx="14" fill="#FFFFFF" stroke="#0284C7" stroke-width="2.4"/>
      <rect x="20" y="28" width="32" height="5" rx="2.5" fill="#38BDF8"/>
      ${eyes}
      <ellipse cx="22" cy="45" rx="3.4" ry="2" fill="#FDA4AF" opacity="0.85"/>
      <ellipse cx="50" cy="45" rx="3.4" ry="2" fill="#FDA4AF" opacity="0.85"/>
      ${mouth}
    </svg>
  `;
}

function updateMascot(msg, mood = 'happy') {
  const m = document.getElementById('mascotMsg');
  const s = document.getElementById('heroMascotSvg');
  if (m) m.textContent = msg;
  if (s) s.innerHTML = renderVoltMascot(mood);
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

// --- ⚡ 全冊 36 題極速快答（洗牌不重複牌庫） ---
const SCIENCE6_ARCADE_BANK = [
  { q: "🌦️ 水蒸氣遇冷形成的小水滴飄浮在地面附近稱為？", a: "霧", wrongs: ["雲", "霜", "雹"] },
  { q: "🌦️ 模擬雲和霧的實驗中，瓶口附近看得見的白煙是什麼？", a: "小水滴（液態）", wrongs: ["水蒸氣（氣態）", "二氧化碳", "氮氣"] },
  { q: "🌦️ 露和霜的比較，哪一種是固態且形成溫度低於 0℃？", a: "霜", wrongs: ["露", "霧", "雨"] },
  { q: "🌦️ 地面天氣圖上氣壓數值「1016」的單位是？", a: "百帕", wrongs: ["毫米", "公噸", "公分"] },
  { q: "🌦️ 每年 5～6 月帶來梅雨季、冷暖氣團勢均力敵的是哪種鋒面？", a: "滯留鋒", wrongs: ["冷鋒", "暖鋒", "颱風眼"] },
  { q: "🌦️ 衛星雲圖上「看不到」下列哪一項資訊？", a: "等壓線與高低氣壓中心", wrongs: ["雲層分布", "螺旋狀颱風雲團", "雲層厚薄"] },
  { q: "🌦️ 下列哪一種氣體「不是」溫室氣體？", a: "氮氣", wrongs: ["二氧化碳", "甲烷", "水蒸氣"] },
  { q: "🌦️ 畜牧業牛、羊主要排放大量哪一種溫室氣體？", a: "甲烷", wrongs: ["氮氣", "氧氣", "氫氣"] },
  { q: "🌦️ 衡量產品從原料到廢棄過程溫室氣體總排放量的指標稱？", a: "碳足跡", wrongs: ["水足跡", "氣壓值", "溫度計"] },
  { q: "🧪 食鹽水中，「食鹽」與「水」分別是什麼？", a: "食鹽是溶質、水是溶劑", wrongs: ["食鹽是溶劑、水是溶質", "兩者都是溶劑", "兩者都不是"] },
  { q: "🧪 食鹽完全溶解在水中後，食鹽水的總重量會如何變化？", a: "不變（水重＋食鹽重）", wrongs: ["變輕", "變重很多", "歸零"] },
  { q: "🧪 哪一項是利用「蒸發」分離水溶液中的物質？", a: "鹽田晒鹽與熬煮紅糖", wrongs: ["紗布過濾豆渣", "濾紙濾出泥沙", "用磁鐵吸鐵粉"] },
  { q: "🧪 發光二極體（LED）接入電池電路時，長腳與短腳怎麼接？", a: "長腳接正極、短腳接負極", wrongs: ["長腳接負極、短腳接正極", "正負極隨便接", "兩腳接同一極"] },
  { q: "🧪 下列哪一種水溶液「不易導電」（無法讓 LED 發亮）？", a: "砂糖水（與純水）", wrongs: ["食鹽水", "小蘇打水", "食用醋"] },
  { q: "🧪 酸性水溶液（如醋）滴在石蕊試紙上會有什麼變化？", a: "藍色石蕊試紙變紅色", wrongs: ["紅色石蕊試紙變藍色", "紅藍都變黃色", "紅藍都不變色"] },
  { q: "🧪 鹼性水溶液（如小蘇打水）加入「蝶豆花瓣汁」會變什麼色？", a: "綠色", wrongs: ["紫色", "藍色", "無色"] },
  { q: "🧪 酸性水溶液（如檸檬酸水）加入「蝶豆花瓣汁」會變什麼色？", a: "紫色", wrongs: ["綠色", "藍色", "黑色"] },
  { q: "🧪 不小心碰觸強酸水溶液時，正確的緊急處置是？", a: "大量清水沖洗並立即送醫", wrongs: ["立刻塗強鹼中和", "只用冰塊冰敷", "擦乾不用理會"] },
  { q: "🐾 手臂「彎曲」時，手臂內側與外側肌肉的狀態分別是？", a: "內側收縮、外側舒張", wrongs: ["內側舒張、外側收縮", "內外側同時舒張", "靠骨骼主動收縮"] },
  { q: "🐾 蝸牛與河蚌分別是利用什麼構造來爬行與移動？", a: "蝸牛用腹足、河蚌用斧足", wrongs: ["蝸牛用斧足、河蚌用腹足", "都靠骨骼關節", "都靠翅膀"] },
  { q: "🐾 哪一項「最不適合」作為二分法幫動物分類的標準？", a: "毛色漂不漂亮（主觀）", wrongs: ["有沒有翅膀", "是不是胎生", "有沒有腳"] },
  { q: "🐾 人體組成層次由小到大的正確順序是？", a: "細胞→組織→器官→器官系統→個體", wrongs: ["組織→細胞→器官→個體", "細胞→器官→組織→個體", "個體→器官→組織→細胞"] },
  { q: "🐾 人體吸入空氣的正確路徑是？", a: "鼻 → 氣管 → 肺", wrongs: ["鼻 → 口 → 肺", "口 → 氣管 → 鼻", "肺 → 氣管 → 鼻"] },
  { q: "🐾 蝗蟲（昆蟲）與鯉魚（魚類）分別用什麼器官呼吸？", a: "蝗蟲用氣管、鯉魚用鰓", wrongs: ["都用肺呼吸", "蝗蟲用鰓、鯉魚用氣管", "都用皮膚呼吸"] },
  { q: "🐾 檢驗人體呼出氣體含有較多二氧化碳，要用什麼試劑？", a: "澄清石灰水（會變混濁）", wrongs: ["紫色高麗菜汁", "食鹽水", "石蕊試紙"] },
  { q: "🐾 「船槳」是模仿哪一種動物構造發明的仿生產品？", a: "魚的鰭", wrongs: ["鳥的翅膀", "章魚腕足", "兔子後腳"] },
  { q: "🐾 「吸盤」與「潛水艇」的仿生靈感分別來自哪種動物？", a: "章魚腕足與鸚鵡螺", wrongs: ["老鷹與青蛙", "蝙蝠與鯨魚", "貓與狗"] },
  { q: "⚡ 地磁的「S 極」靠近地球的哪一個方位附近？", a: "北方附近（略有傾斜）", wrongs: ["正南方", "正東方", "正西方"] },
  { q: "⚡ 指北針的指針本身材質是什麼？箭頭代表哪一極？", a: "本身是磁鐵，箭頭為 N 極", wrongs: ["普通鐵片，無磁極", "本身是磁鐵，箭頭為 S 極", "塑膠片"] },
  { q: "⚡ 將磁鐵 N 極從「南方」靠近指北針，指針會如何？", a: "不會偏轉（吸引南端 S 極）", wrongs: ["立刻翻轉 180 度", "順時針狂轉", "磁力消失"] },
  { q: "⚡ 在通電線圈內放入下列哪種棒子才能製成電磁鐵？", a: "鐵棒", wrongs: ["鋁棒", "木棒", "塑膠棒"] },
  { q: "⚡ 製作電磁鐵時，為什麼要把漆包線兩端的漆完全磨除？", a: "才能順利通電", wrongs: ["讓線圈更美觀", "減少電力消耗", "增加線圈重量"] },
  { q: "⚡ 下列哪兩種作法可以「增強」電磁鐵的磁力？", a: "增加串聯電池數或線圈圈數", wrongs: ["把電池反接", "抽出鐵棒", "減少線圈圈數"] },
  { q: "⚡ 把連接電磁鐵的電池正負極反接，會發生什麼變化？", a: "電流方向改變，磁極對調", wrongs: ["磁力變兩倍", "變成永久磁鐵", "完全無變化"] },
  { q: "⚡ 下列哪一種物品使用時「不會」產生電磁波？", a: "傳統瓦斯爐（與削鉛筆機）", wrongs: ["手機", "微波爐", "電視遙控器"] },
  { q: "⚡ 要減少電器電磁波對人體的影響，正確做法是？", a: "保持距離並縮短使用時間", wrongs: ["緊貼運作中的電器", "延長使用時間", "完全不用距離限制"] }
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
    arcadeDeck = shuffleArr(SCIENCE6_ARCADE_BANK);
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
    updateMascot('⚡ 太神了！六年級自然觀念完全精通！', 'cheer');
    setTimeout(() => nextArcadeRound(), 380);
  } else {
    playSound('wrong');
    btn.style.background = '#EF4444';
    btn.style.borderColor = '#F87171';
    updateMascot('💡 再想想看！注意題目裡的關鍵字喔！', 'encourage');
    setTimeout(() => { btn.style.background = ''; btn.style.borderColor = ''; }, 420);
  }
}

// --- 四座六年級專屬互動實驗室 ---
function getUnitLabHtml(labType) {
  if (labType === 'weather') {
    return `
      <div class="lab-box">
        <div class="lab-title"><span>🌦️</span><span>互動實驗室 1：天氣現象・地面天氣圖・氣候變遷圖鑑</span></div>
        <div class="lab-desc">點擊下方按鈕切換觀測主題，一次比較雲霧露霜、三大鋒面與溫室氣體必考陷阱！</div>
        <div class="lab-btn-grid">
          <button type="button" class="lab-btn active" onclick="showWeatherLab('cloud', this)">☁️ 雲與霧（凝結核）</button>
          <button type="button" class="lab-btn" onclick="showWeatherLab('dew', this)">❄️ 露與霜（0℃分界）</button>
          <button type="button" class="lab-btn" onclick="showWeatherLab('front', this)">🌀 冷鋒／暖鋒／滯留鋒</button>
          <button type="button" class="lab-btn" onclick="showWeatherLab('typhoon', this)">🌪️ 颱風與天氣圖</button>
          <button type="button" class="lab-btn" onclick="showWeatherLab('climate', this)">🌍 溫室氣體與足跡</button>
        </div>
        <div class="lab-stage" id="weatherLabOut"></div>
      </div>
    `;
  }
  if (labType === 'solution') {
    return `
      <div class="lab-box">
        <div class="lab-title"><span>🧪</span><span>互動實驗室 2：水溶液三合一檢測台（LED 導電 ＋ 石蕊試紙 ＋ 蝶豆花瓣汁）</span></div>
        <div class="lab-desc">選擇一種水溶液，同時觀察 <strong>LED 燈發亮（導電性）</strong>、<strong>紅／藍石蕊試紙</strong>與<strong>蝶豆花瓣汁</strong>的顏色變化！</div>
        <div class="lab-btn-grid">
          <button type="button" class="lab-btn active" onclick="runSolutionLab('vinegar', this)">🍶 食用醋（酸性）</button>
          <button type="button" class="lab-btn" onclick="runSolutionLab('lemon', this)">🍋 檸檬酸水（酸性）</button>
          <button type="button" class="lab-btn" onclick="runSolutionLab('salt', this)">🧂 食鹽水（中性）</button>
          <button type="button" class="lab-btn" onclick="runSolutionLab('sugar', this)">🍬 砂糖水（中性）</button>
          <button type="button" class="lab-btn" onclick="runSolutionLab('pure', this)">💧 純水（中性）</button>
          <button type="button" class="lab-btn" onclick="runSolutionLab('soda', this)">🧼 小蘇打水（鹼性）</button>
        </div>
        <div class="lab-stage">
          <div class="sol-meter-grid">
            <div class="sol-meter-card">
              <div style="font-weight:900; font-size:0.9rem; color:#0369A1;">💡 LED 導電檢測</div>
              <div class="led-bulb" id="solLedBulb">💡</div>
              <div id="solLedText" style="font-weight:800; font-size:0.88rem;"></div>
            </div>
            <div class="sol-meter-card">
              <div style="font-weight:900; font-size:0.9rem; color:#0369A1;">📜 紅／藍石蕊試紙</div>
              <div class="litmus-strips">
                <div class="litmus-strip" id="stripRed">紅</div>
                <div class="litmus-strip" id="stripBlue">藍</div>
              </div>
              <div id="solLitmusText" style="font-weight:800; font-size:0.86rem;"></div>
            </div>
            <div class="sol-meter-card">
              <div style="font-weight:900; font-size:0.9rem; color:#0369A1;">🌸 蝶豆花瓣汁</div>
              <div class="bf-cup" id="bfCup"></div>
              <div id="solBfText" style="font-weight:800; font-size:0.88rem;"></div>
            </div>
          </div>
          <div id="solSummary" style="background:#F0F9FF; border-radius:10px; padding:10px 14px; font-weight:700; color:#0C4A6E;"></div>
        </div>
      </div>
    `;
  }
  if (labType === 'animal') {
    return `
      <div class="lab-box">
        <div class="lab-title"><span>🐾</span><span>互動實驗室 3：動物運動・呼吸器官・人體層次與仿生配對</span></div>
        <div class="lab-desc">點擊下方模擬按鈕，輕鬆記憶手臂彎曲伸直肌肉變化、各類動物呼吸構造與五大仿生發明！</div>
        <div class="lab-btn-grid">
          <button type="button" class="lab-btn active" onclick="showAnimalLab('arm_bend', this)">💪 手臂彎曲 vs 伸直</button>
          <button type="button" class="lab-btn" onclick="showAnimalLab('breath', this)">🫁 動物呼吸器官比較</button>
          <button type="button" class="lab-btn" onclick="showAnimalLab('levels', this)">🧬 人體組成 5 層次</button>
          <button type="button" class="lab-btn" onclick="showAnimalLab('biomimic', this)">✈️ 五大仿生發明</button>
        </div>
        <div class="lab-stage" id="animalLabOut"></div>
      </div>
    `;
  }
  return `
    <div class="lab-box">
      <div class="lab-title"><span>⚡</span><span>互動實驗室 4：電磁鐵變因控制模擬器（磁力大小 ＆ 磁極方向）</span></div>
      <div class="lab-desc">自由調整「棒子材質」、「串聯電池數」、「線圈圈數」與「電流方向」，立即觀察吸起迴紋針數量與左右磁極變化！</div>
      <div class="em-controls">
        <div class="em-ctrl-card">
          <label for="emCore">1️⃣ 線圈內放入材質</label>
          <select id="emCore" class="em-select" onchange="updateElectromagnetLab()">
            <option value="iron" selected>🔩 鐵棒（可製成電磁鐵）</option>
            <option value="aluminum">🥢 鋁棒（無法磁化）</option>
            <option value="wood">🪵 木棒（無法磁化）</option>
          </select>
        </div>
        <div class="em-ctrl-card">
          <label for="emBatteries">2️⃣ 串聯電池數量</label>
          <select id="emBatteries" class="em-select" onchange="updateElectromagnetLab()">
            <option value="0">0 顆（斷電狀態）</option>
            <option value="1">1 顆電池</option>
            <option value="2" selected>2 顆串聯電池</option>
            <option value="3">3 顆串聯電池（最強）</option>
          </select>
        </div>
        <div class="em-ctrl-card">
          <label for="emCoils">3️⃣ 線圈纏繞圈數</label>
          <select id="emCoils" class="em-select" onchange="updateElectromagnetLab()">
            <option value="20">20 圈</option>
            <option value="50" selected>50 圈</option>
            <option value="80">80 圈（最密）</option>
          </select>
        </div>
        <div class="em-ctrl-card">
          <label for="emDir">4️⃣ 電池電流方向</label>
          <select id="emDir" class="em-select" onchange="updateElectromagnetLab()">
            <option value="normal" selected>➡️ 正向接法（左 N、右 S）</option>
            <option value="reverse">⬅️ 電池反接（左 S、右 N）</option>
          </select>
        </div>
      </div>
      <div class="lab-stage">
        <div class="em-visual-bar">
          <span class="em-pole n" id="emLeftPole">左端：N 極</span>
          <span style="font-weight:900; color:#7DD3FC;" id="emCoilVisual">⚡ 線圈 50 圈 × 2 顆電池 ⚡</span>
          <span class="em-pole s" id="emRightPole">右端：S 極</span>
        </div>
        <div id="emLabResult" style="font-weight:800; color:#0369A1; font-size:0.98rem;"></div>
      </div>
    </div>
  `;
}

function showWeatherLab(key, btn) {
  if (btn) { btn.parentElement.querySelectorAll('.lab-btn').forEach(b => b.classList.remove('active')); btn.classList.add('active'); }
  const map = {
    cloud: '<strong>☁️ 雲與霧的形成：</strong><br>• 兩者皆為水蒸氣遇冷凝結成的小水滴或冰晶，需「<strong>凝結核</strong>」（灰塵／線香煙粒）附著。<br>• 差別在高度：<strong>飄在高空是「雲」、飄在地面附近是「霧」</strong>。<br>• 實驗必考：用<strong>熱水</strong>加快水蒸氣產生，瓶口白煙是「<strong>小水滴</strong>」（不是氣態水蒸氣）。',
    dew: '<strong>❄️ 露與霜的形成：</strong><br>• <strong>露</strong>：氣溫 > 0℃，水蒸氣在物體表面凝結成<strong>液態小水滴</strong>。<br>• <strong>霜</strong>：氣溫 < 0℃，水蒸氣在物體表面直接凝華成<strong>固態冰晶</strong>（摸起來比露冰）。<br>• 實驗必考：冰塊加<strong>食鹽</strong>可降溫至 0℃ 以下；量溫度時溫度計<strong>不可碰觸杯底</strong>。',
    front: '<strong>🌀 三大鋒面比較：</strong><br>• <strong>冷鋒</strong>：冷氣團主動推擠暖氣團。<br>• <strong>暖鋒</strong>：暖氣團主動推擠冷氣團。<br>• <strong>滯留鋒（梅雨鋒面）</strong>：約 5～6 月冷暖氣團勢均力敵，會帶來<strong>陰雨連綿、局部大雨或豪雨</strong>。',
    typhoon: '<strong>🌪️ 地面天氣圖、衛星雲圖與颱風：</strong><br>• <strong>地面天氣圖</strong>：看得到 H（高氣壓）、L（低氣壓）、等壓線（單位：<strong>百帕</strong>）與鋒面；<strong>看不到氣溫高低</strong>。<br>• <strong>衛星雲圖</strong>：看雲層分布（雲層厚最不可能是晴天），看不到等壓線。<br>• <strong>颱風</strong>：夏秋於<strong>熱帶海洋</strong>形成，等壓線密集，行進路線圖可預測路徑與強度，但看不到<strong>降雨量</strong>。',
    climate: '<strong>🌍 溫室氣體、碳足跡與水足跡：</strong><br>• <strong>溫室氣體</strong>：二氧化碳、水蒸氣、甲烷（<strong>氮氣不是</strong>！）。牛羊畜牧排放<strong>甲烷</strong>，火力發電排放二氧化碳。<br>• <strong>無關氣候變遷</strong>：<strong>地震</strong>（屬板塊運動）。<br>• <strong>碳足跡</strong>＝產品生命週期溫室氣體總和；<strong>水足跡</strong>＝直接與間接用水量。'
  };
  const out = document.getElementById('weatherLabOut');
  if (out) out.innerHTML = map[key] || '';
}

function runSolutionLab(kind, btn) {
  if (btn) { btn.parentElement.querySelectorAll('.lab-btn').forEach(b => b.classList.remove('active')); btn.classList.add('active'); }
  const data = {
    vinegar: { name: '食用醋', acidType: '酸性', led: true, redColor: '#EF4444', blueColor: '#EF4444', litmusText: '藍變紅、紅不變', bfColor: '#9333EA', bfText: '變紫色（酸性）', note: '食用醋是酸性水溶液，容易導電（LED 亮），會使藍色石蕊試紙變紅、蝶豆花汁變紫色！' },
    lemon: { name: '檸檬酸水', acidType: '酸性', led: true, redColor: '#EF4444', blueColor: '#EF4444', litmusText: '藍變紅、紅不變', bfColor: '#9333EA', bfText: '變紫色（酸性）', note: '檸檬酸水屬酸性，可用來清洗熱水瓶內鹼性水垢，遇蝶豆花汁呈紫色！' },
    salt: { name: '食鹽水', acidType: '中性', led: true, redColor: '#EF4444', blueColor: '#2563EB', litmusText: '紅藍皆不變色', bfColor: '#2563EB', bfText: '維持藍色（中性）', note: '超高頻陷阱！食鹽水雖然是「中性」（石蕊不變色、蝶豆花維持藍色），但它「非常容易導電（LED 亮）」！' },
    sugar: { name: '砂糖水', acidType: '中性', led: false, redColor: '#EF4444', blueColor: '#2563EB', litmusText: '紅藍皆不變色', bfColor: '#2563EB', bfText: '維持藍色（中性）', note: '砂糖水是中性水溶液，不易導電（LED 不亮），且溶解後仍保有原本甜味！' },
    pure: { name: '純水', acidType: '中性', led: false, redColor: '#EF4444', blueColor: '#2563EB', litmusText: '紅藍皆不變色', bfColor: '#2563EB', bfText: '維持藍色（中性）', note: '純水是中性，不易導電（LED 不亮），也是配製各種待測水溶液與稀釋濃溶液的標準溶劑。' },
    soda: { name: '小蘇打水', acidType: '鹼性', led: true, redColor: '#2563EB', blueColor: '#2563EB', litmusText: '紅變藍、藍不變', bfColor: '#10B981', bfText: '變綠色（鹼性）', note: '小蘇打水是鹼性水溶液，容易導電（LED 亮），會使紅色石蕊試紙變藍、蝶豆花汁變綠色！' }
  };
  const d = data[kind];
  const bulb = document.getElementById('solLedBulb');
  const ledTxt = document.getElementById('solLedText');
  const sRed = document.getElementById('stripRed');
  const sBlue = document.getElementById('stripBlue');
  const litTxt = document.getElementById('solLitmusText');
  const bfCup = document.getElementById('bfCup');
  const bfTxt = document.getElementById('solBfText');
  const sum = document.getElementById('solSummary');
  if (!bulb) return;

  bulb.classList.toggle('on', d.led);
  ledTxt.textContent = d.led ? '✅ 發亮（容易導電）' : '⚫ 不亮（不易導電）';
  ledTxt.style.color = d.led ? '#059669' : '#64748B';
  sRed.style.backgroundColor = d.redColor;
  sBlue.style.backgroundColor = d.blueColor;
  litTxt.textContent = d.litmusText;
  bfCup.style.backgroundColor = d.bfColor;
  bfTxt.textContent = d.bfText;
  sum.innerHTML = `📌 <strong>${d.name}（${d.acidType}）</strong>：${d.note}`;
}

function showAnimalLab(key, btn) {
  if (btn) { btn.parentElement.querySelectorAll('.lab-btn').forEach(b => b.classList.remove('active')); btn.classList.add('active'); }
  const map = {
    arm_bend: '<strong>💪 人類手臂運動原理（必考！）：</strong><br>• <strong>手臂彎曲</strong>：<strong>內側肌肉收縮</strong>（變粗變硬）、外側肌肉舒張，拉動骨骼向上彎曲。<br>• <strong>手臂伸直</strong>：<strong>外側肌肉收縮</strong>、內側肌肉舒張。<br>• <strong>無骨骼動物</strong>：章魚（肌肉腕足）、蝸牛（腹足）、河蚌（斧足）、蚯蚓（肌肉蠕動）。',
    breath: '<strong>🫁 不同動物的主要呼吸器官：</strong><br>• <strong>用「肺」呼吸</strong>：人類、狗、貓等哺乳類與鳥類（吸入路徑：<strong>鼻 ➔ 氣管 ➔ 肺</strong>，呼出較多二氧化碳使澄清石灰水變混濁）。<br>• <strong>用「鰓」呼吸</strong>：鯉魚、金魚等魚類。<br>• <strong>用「氣管」呼吸</strong>：蝗蟲等昆蟲。',
    levels: '<strong>🧬 生物體組成 5 層次（由小到大必考！）：</strong><br><div style="background:#EEF2FF; padding:10px 14px; border-radius:10px; font-weight:900; color:#3730A3; margin-top:6px;">細胞（最小單位） ➔ 組織 ➔ 器官 ➔ 器官系統 ➔ 個體</div>',
    biomimic: '<strong>✈️ 五大經典仿生發明配對：</strong><br>• 🐦 鳥的翅膀 ➔ <strong>飛機</strong>　｜　🐟 魚的鰭 ➔ <strong>船槳</strong><br>• 🐙 章魚的腕足 ➔ <strong>吸盤</strong>　｜　🐸 動物的蹼 ➔ <strong>蛙鞋</strong><br>• 🐚 鸚鵡螺 ➔ <strong>潛水艇</strong>'
  };
  const out = document.getElementById('animalLabOut');
  if (out) out.innerHTML = map[key] || '';
}

function updateElectromagnetLab() {
  const core = document.getElementById('emCore')?.value || 'iron';
  const bat = parseInt(document.getElementById('emBatteries')?.value || '2', 10);
  const coils = parseInt(document.getElementById('emCoils')?.value || '50', 10);
  const dir = document.getElementById('emDir')?.value || 'normal';
  const leftEl = document.getElementById('emLeftPole');
  const rightEl = document.getElementById('emRightPole');
  const visual = document.getElementById('emCoilVisual');
  const res = document.getElementById('emLabResult');
  if (!leftEl || !res) return;

  visual.textContent = `⚡ 線圈 ${coils} 圈 × ${bat} 顆串聯電池 ⚡`;

  if (bat === 0) {
    leftEl.className = 'em-pole off'; leftEl.textContent = '左端：無磁性';
    rightEl.className = 'em-pole off'; rightEl.textContent = '右端：無磁性';
    res.innerHTML = '🔌 <strong>斷電狀態（吸起 0 根迴紋針）</strong>：電磁鐵只有在通電時才具磁性，斷電後磁力就會消失！';
    return;
  }

  if (core !== 'iron') {
    const matName = core === 'aluminum' ? '鋁棒' : '木棒';
    leftEl.className = 'em-pole off'; leftEl.textContent = '左端：磁力極弱';
    rightEl.className = 'em-pole off'; rightEl.textContent = '右端：磁力極弱';
    res.innerHTML = `⚠️ <strong>放入「${matName}」無法製成電磁鐵（吸起 0 根迴紋針）</strong>：單純通電線圈磁力不足以吸起迴紋針，必須放入「<strong>鐵棒</strong>」！`;
    return;
  }

  const clips = Math.round(bat * (coils / 10));
  if (dir === 'normal') {
    leftEl.className = 'em-pole n'; leftEl.textContent = '左端：N 極';
    rightEl.className = 'em-pole s'; rightEl.textContent = '右端：S 極';
  } else {
    leftEl.className = 'em-pole s'; leftEl.textContent = '左端：S 極';
    rightEl.className = 'em-pole n'; rightEl.textContent = '右端：N 極';
  }

  res.innerHTML = `🧲 <strong>電磁鐵運作中！預估可吸起約 ${clips} 根迴紋針</strong><br>
    • 磁極狀態：${dir === 'normal' ? '正向通電（左 N 極、右 S 極）' : '電池反接（電流反向 ➔ 磁極對調為 左 S 極、右 N 極！）'}<br>
    • 實驗發現：增加串聯電池數或增加線圈圈數，磁力就會明顯變強！`;
}

// --- 單元與段考渲染 ---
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
        <span class="badge-tag">3 大活動重點 ＋ 互動實驗室 ＋ ${unit.quiz.length} 題真題</span>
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

      <h3 style="margin:22px 0 12px; color:var(--text-main); font-size:1.18rem;">✏️ 康軒練習簿、素養校卷與新挑戰真題闖關（選項自動隨機化）</h3>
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
                <strong>⚡ 電寶科學家解析：</strong>${q.steps}
              </div>
            </div>
          `;
        }).join('')}
      </div>
    </div>
  `;

  stage.innerHTML = html;
  if (unit.labType === 'weather') showWeatherLab('cloud');
  if (unit.labType === 'solution') runSolutionLab('vinegar');
  if (unit.labType === 'animal') showAnimalLab('arm_bend');
  if (unit.labType === 'electromagnet') updateElectromagnetLab();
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
    updateMascot('🎯 答對了！這個六年級自然考點完全拿捏！', 'cheer');
  } else {
    btn.classList.add('wrong-opt');
    card.classList.add('wrong-item');
    playSound('wrong');
    resetCombo();
    updateMascot('⚡ 沒關係，看看電寶解析，馬上把陷阱記起來！', 'encourage');
  }
  exp.style.display = 'block';
}

function startMockExam(scope) {
  let pool = [];
  if (scope === 'midterm') {
    pool = [...INLINE_CURRICULUM[0].quiz, ...INLINE_CURRICULUM[1].quiz];
    mockState.label = '期中評量模擬（第 1～2 單元：天氣與水溶液）';
  } else if (scope === 'final') {
    pool = [...INLINE_CURRICULUM[2].quiz, ...INLINE_CURRICULUM[3].quiz];
    mockState.label = '期末評量模擬（第 3～4 單元：動物與電磁作用）';
  } else {
    pool = INLINE_CURRICULUM.flatMap(u => u.quiz);
    mockState.label = '6上自然全冊總挑戰（第 1～4 單元綜合）';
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
        <div class="quiz-explain" id="mockExp"><strong>⚡ 電寶科學家解析：</strong>${q.steps}</div>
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
        <div style="font-size:4.2rem; margin-bottom:10px;">${pct >= 80 ? '🏆' : '⚡'}</div>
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
  updateMascot('嗨！我是電寶科學家 ⚡ 一起挑戰天氣、水溶液、仿生與電磁鐵吧！', 'happy');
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
