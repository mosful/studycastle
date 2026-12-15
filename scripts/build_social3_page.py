# -*- coding: utf-8 -*-
"""
產出 115 上國小翰林社會 3 上全冊互動學習頁面 (social3_curriculum.html)
整合 social3_full_curriculum_database.json（4 單元、10 主題、60 題真題）、
四大單元專屬公民互動模擬器、32 題洗牌不重複快答街機與期中／期末段考模擬。
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DB_PATH = os.path.join(BASE_DIR, "social3_full_curriculum_database.json")
OUT_PATH = os.path.join(BASE_DIR, "social3_curriculum.html")

with open(DB_PATH, "r", encoding="utf-8") as f:
    CURRICULUM_DATA = json.load(f)

INLINE_JSON = json.dumps(CURRICULUM_DATA, ensure_ascii=False)

HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<title>3上社會 115上翰林全冊學習城堡 (第1~4單元) | 學習城堡</title>
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<link rel="apple-touch-icon" href="favicon.svg">
<meta name="description" content="115上國小翰林社會三年級上學期全冊互動城堡！完整涵蓋升上三年級的新學習、校園規範和班級自治、我的校園和家庭生活、健康成長的快樂童年4大單元10主題、4座生活互動實驗台、32題快答街機與60題作業簿及校卷真題！">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@600;700&family=Noto+Sans+TC:wght@400;500;700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="study-castle-ui.css">
<script src="study-castle-ui.js" defer></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/canvas-confetti/1.9.2/confetti.browser.min.js"></script>
<style>
  :root {
    --primary: #D97706;
    --primary-light: #FBBF24;
    --primary-dark: #B45309;
    --secondary: #0284C7;
    --bg-gradient: linear-gradient(135deg, #FFFBEB 0%, #FFF7ED 50%, #F0F9FF 100%);
    --card-bg: rgba(255, 255, 255, 0.96);
    --border-color: #FDE68A;
    --text-main: #0F172A;
    --text-muted: #475569;
    --radius-lg: 22px;
    --radius-md: 14px;
    --shadow-card: 0 12px 28px -6px rgba(217, 119, 6, 0.14);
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
    background: #FEF3C7;
    color: var(--primary-dark);
    padding: 3px 10px;
    border-radius: 999px;
    font-size: 0.8rem;
    font-weight: 800;
    border: 1px solid #FCD34D;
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
    background: linear-gradient(135deg, #B45309 0%, #D97706 55%, #EA580C 100%);
    color: #FFFFFF;
    border-radius: var(--radius-lg);
    padding: 28px 26px;
    box-shadow: 0 14px 32px rgba(217, 119, 6, 0.24);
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
  .hero-content p { font-size: 1rem; color: #FEF3C7; line-height: 1.6; }
  .hero-mascot {
    display: flex;
    align-items: center;
    gap: 12px;
    background: rgba(255, 255, 255, 0.16);
    backdrop-filter: blur(8px);
    padding: 12px 16px;
    border-radius: 18px;
    border: 1.5px solid rgba(255, 255, 255, 0.3);
    max-width: 340px;
  }
  .mascot-svg { width: 66px; height: 66px; flex-shrink: 0; animation: floatMascot 3s ease-in-out infinite; }
  @keyframes floatMascot { 0%,100%{transform:translateY(0);} 50%{transform:translateY(-6px);} }
  .mascot-bubble { font-size: 0.9rem; font-weight: 700; color: #FFFFFF; line-height: 1.45; }

  /* 街機快答區塊 */
  .arcade-box {
    margin: 16px auto 20px;
    background: linear-gradient(135deg, #1E293B 0%, #334155 100%);
    border: 3px solid #FBBF24;
    border-radius: var(--radius-lg);
    padding: 20px 24px;
    color: #FFFFFF;
    box-shadow: 0 12px 26px rgba(15, 23, 42, 0.25);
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
  .arcade-title { font-size: 1.25rem; font-weight: 900; color: #FDE047; display: flex; align-items: center; gap: 8px; }
  .arcade-stage {
    background: rgba(15, 23, 42, 0.65);
    border: 2px dashed #FBBF24;
    border-radius: 16px;
    padding: 18px;
    text-align: center;
  }
  .arcade-q { font-size: 1.12rem; font-weight: 800; color: #FEF08A; margin-bottom: 14px; line-height: 1.55; }
  .arcade-opts { display: grid; grid-template-columns: repeat(2, 1fr); gap: 10px; }
  .btn-arcade {
    background: rgba(255, 255, 255, 0.1);
    color: #FFFFFF;
    border: 2px solid rgba(253, 224, 71, 0.5);
    border-radius: 12px;
    padding: 12px 14px;
    font-size: 0.98rem;
    font-weight: 800;
    cursor: pointer;
    transition: all 0.18s;
    font-family: inherit;
  }
  .btn-arcade:hover { background: rgba(251, 191, 36, 0.25); transform: translateY(-2px); }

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
    background: #FFFBEB;
    border-color: var(--primary);
    box-shadow: 0 5px 14px rgba(217, 119, 6, 0.18);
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
    border-bottom: 2px solid #FEF3C7;
    padding-bottom: 12px;
    margin-bottom: 18px;
  }
  .card-title { font-size: 1.38rem; font-weight: 900; color: var(--primary-dark); display: flex; align-items: center; gap: 10px; }

  .topic-grid { display: grid; grid-template-columns: 1fr; gap: 14px; margin-bottom: 20px; }
  .topic-card {
    background: #FFFDF7;
    border: 1.5px solid #FDE68A;
    border-left: 6px solid var(--primary);
    border-radius: 14px;
    padding: 16px 18px;
  }
  .topic-card h3 { font-size: 1.1rem; font-weight: 900; color: var(--primary-dark); margin-bottom: 6px; }
  .topic-summary { font-size: 0.96rem; color: #334155; margin-bottom: 10px; }
  .kp-list { list-style: none; display: flex; flex-direction: column; gap: 6px; }
  .kp-list li {
    background: #FFFFFF;
    border: 1px solid #FDE68A;
    border-radius: 10px;
    padding: 8px 12px;
    font-size: 0.92rem;
    color: #1E293B;
  }

  /* 互動實驗／生活情境台 */
  .lab-box {
    background: linear-gradient(180deg, #FFFFFF 0%, #FFFBEB 100%);
    border: 2px dashed #F59E0B;
    border-radius: 18px;
    padding: 20px;
    margin: 20px 0;
  }
  .lab-title { font-size: 1.18rem; font-weight: 900; color: var(--primary-dark); margin-bottom: 6px; display: flex; align-items: center; gap: 8px; }
  .lab-desc { font-size: 0.92rem; color: var(--text-muted); margin-bottom: 14px; }
  .lab-btn-grid { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 14px; }
  .lab-btn {
    background: #FFFFFF;
    border: 2px solid #FCD34D;
    color: #92400E;
    border-radius: 12px;
    padding: 8px 14px;
    font-weight: 800;
    font-size: 0.92rem;
    cursor: pointer;
    transition: all 0.16s;
    font-family: inherit;
  }
  .lab-btn:hover, .lab-btn.active { background: #D97706; color: #FFFFFF; border-color: #B45309; }
  .lab-stage {
    background: #FFFFFF;
    border: 1.5px solid #FDE68A;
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
    background: #F0F9FF;
    border: 1.5px solid #BAE6FD;
    border-radius: 12px;
    padding: 12px 14px;
  }
  .vocab-word { font-weight: 900; color: #0369A1; font-size: 1rem; margin-bottom: 4px; }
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
    background: #FEF3C7;
    border: 1.5px solid #FCD34D;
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
  .quiz-opt-btn:hover:not(:disabled) { background: #FFFBEB; border-color: var(--primary-light); }
  .quiz-opt-letter {
    width: 24px;
    height: 24px;
    border-radius: 50%;
    background: #FEF3C7;
    color: #92400E;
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
    background: linear-gradient(135deg, #D97706, #B45309);
    color: #FFFFFF;
    border: none;
    border-radius: 12px;
    padding: 11px 22px;
    font-size: 1rem;
    font-weight: 800;
    cursor: pointer;
    font-family: inherit;
    box-shadow: 0 4px 12px rgba(217, 119, 6, 0.25);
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
      <span>🧭 3上社會生活學習城堡</span>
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
      <h1>115上 翰林社會 3上全冊學習城堡</h1>
      <p>完整彙整翰林作業簿與 8K 學習評量單！涵蓋【升上三年級的新學習】、【校園規範和班級自治】、【我的校園和家庭生活】、【健康成長的快樂童年】4 大單元、10 主題、4 座生活互動台與 60 題素養真題！</p>
    </div>
    <div class="hero-mascot">
      <div class="mascot-svg" id="heroMascotSvg" aria-hidden="true"></div>
      <div class="mascot-bubble" id="mascotMsg">嗨！我是小暖熊班長 🐻 一起學民主班會、護隱私、反霸凌拿滿分吧！</div>
    </div>
  </section>

  <!-- 全冊快答街機 -->
  <section class="arcade-box">
    <div class="arcade-header">
      <div class="arcade-title"><span>⚡</span><span>小小公民・生活情境快答（32 題洗牌不重複）</span></div>
      <div style="display:flex; gap:10px; font-weight:800; font-size:0.92rem;">
        <span style="background:rgba(255,255,255,0.14); padding:4px 12px; border-radius:999px;">過關：<span id="arcadeHits" style="color:#34D399;">0</span> 題</span>
        <span style="background:rgba(255,255,255,0.14); padding:4px 12px; border-radius:999px;">能量：<span id="arcadeScore" style="color:#FBBF24;">0</span></span>
      </div>
    </div>
    <div class="arcade-stage">
      <div class="arcade-q" id="arcadeQuestion">載入公民任務中...</div>
      <div class="arcade-opts" id="arcadeOptions"></div>
    </div>
  </section>

  <!-- 5 大分頁導覽 -->
  <nav class="unit-nav" id="unitTabs">
    <button type="button" class="unit-tab active" onclick="switchTab(0)">
      <span class="unit-tab-num">第一單元</span>
      <span class="unit-tab-title">🎒 三年級新學習</span>
    </button>
    <button type="button" class="unit-tab" onclick="switchTab(1)">
      <span class="unit-tab-num">第二單元</span>
      <span class="unit-tab-title">⚖️ 規範與班級自治</span>
    </button>
    <button type="button" class="unit-tab" onclick="switchTab(2)">
      <span class="unit-tab-num">第三單元</span>
      <span class="unit-tab-title">🏡 校園與家庭生活</span>
    </button>
    <button type="button" class="unit-tab" onclick="switchTab(3)">
      <span class="unit-tab-num">第四單元</span>
      <span class="unit-tab-title">🛡️ 安全隱私反霸凌</span>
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

function renderBearMascot(mood = 'happy') {
  const eyes = mood === 'cheer'
    ? `<path d="M23 37 Q27 32 31 37" stroke="#1E293B" stroke-width="2.5" fill="none" stroke-linecap="round"/>
       <path d="M41 37 Q45 32 49 37" stroke="#1E293B" stroke-width="2.5" fill="none" stroke-linecap="round"/>`
    : `<circle cx="27" cy="37" r="3" fill="#1E293B"/><circle cx="28" cy="36" r="1" fill="#FFF"/>
       <circle cx="45" cy="37" r="3" fill="#1E293B"/><circle cx="46" cy="36" r="1" fill="#FFF"/>`;
  const mouth = mood === 'cheer'
    ? `<path d="M30 46 Q36 52 42 46 Z" fill="#EF4444"/>`
    : mood === 'encourage'
      ? `<path d="M32 48 Q36 45 40 48" stroke="#1E293B" stroke-width="2.2" fill="none" stroke-linecap="round"/>`
      : `<path d="M31 46 Q36 50 41 46" stroke="#1E293B" stroke-width="2.2" fill="none" stroke-linecap="round"/>`;
  return `
    <svg viewBox="0 0 72 72" width="100%" height="100%" role="img" aria-label="小暖熊班長">
      <circle cx="20" cy="21" r="8.5" fill="#B45309" stroke="#FFFFFF" stroke-width="2"/>
      <circle cx="20" cy="21" r="4.5" fill="#FDE68A"/>
      <circle cx="52" cy="21" r="8.5" fill="#B45309" stroke="#FFFFFF" stroke-width="2"/>
      <circle cx="52" cy="21" r="4.5" fill="#FDE68A"/>
      <circle cx="36" cy="40" r="24" fill="#D97706" stroke="#FFFFFF" stroke-width="3"/>
      <ellipse cx="36" cy="45" rx="12" ry="9" fill="#FEF3C7"/>
      <ellipse cx="36" cy="41.5" rx="4.2" ry="3" fill="#1E293B"/>
      ${eyes}
      <ellipse cx="21" cy="43" rx="3.4" ry="2" fill="#FDA4AF" opacity="0.85"/>
      <ellipse cx="51" cy="43" rx="3.4" ry="2" fill="#FDA4AF" opacity="0.85"/>
      ${mouth}
    </svg>
  `;
}

function updateMascot(msg, mood = 'happy') {
  const m = document.getElementById('mascotMsg');
  const s = document.getElementById('heroMascotSvg');
  if (m) m.textContent = msg;
  if (s) s.innerHTML = renderBearMascot(mood);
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

// --- ⚡ 全冊 32 題公民情境快答街機（洗牌不重複牌庫） ---
const SOCIAL_ARCADE_BANK = [
  { q: "🎒 升上三年級多了哪兩門全新的課程？", a: "社會課與自然課", wrongs: ["只有體育課", "只有美勞課", "沒有新課程"] },
  { q: "🎒 分配班級打掃工作時，依能力與分量適當安排符合哪種原則？", a: "公平原則", wrongs: ["成績優先", "炫富原則", "隨便原則"] },
  { q: "🎒 「先讀課文並在不懂處做記號」屬於哪一階段的學習方法？", a: "學習前（預習）", wrongs: ["學習中", "學習後", "放假後"] },
  { q: "🎒 「整理上課筆記與上網查延伸資料」屬於哪一階段？", a: "學習後（複習延伸）", wrongs: ["學習前", "學習中", "開學前"] },
  { q: "🎒 自我介紹時，哪一項內容「不適合」分享？", a: "家裡的私事與炫富", wrongs: ["自己的姓名與個性", "喜歡的運動與興趣", "家裡有幾個人"] },
  { q: "🎒 執行學習計畫遇困難時，哪個做法最有幫助？", a: "請教老師並調整方法與時間", wrongs: ["直接放棄學習", "熬夜不睡覺", "抄襲同學解答"] },
  { q: "🎒 參觀博物館戶外學習時，哪個行為「不可以」做？", a: "把喜歡的展示品帶回家", wrongs: ["仔細觀察並紀錄", "遵守安全規定", "行前先查資料"] },
  { q: "🎒 學習計畫四步驟的第一步是什麼？", a: "尋找想完成的事", wrongs: ["直接放棄", "宣布達成目標", "隨便亂排"] },
  { q: "⚖️ 「班級公約」應該由誰一起討論訂定？", a: "全班同學一起討論", wrongs: ["班長一人決定", "校長單獨決定", "家長決定"] },
  { q: "⚖️ 關於「校規」，誰需要遵守？", a: "全校的老師和學生都要遵守", wrongs: ["只有學生要遵守", "只有一年級要遵守", "班長不用遵守"] },
  { q: "⚖️ 現代校規不再限制髮型與穿白襪，這代表規範會？", a: "因應時代改變而修正", wrongs: ["永遠不能改變", "從此沒有規範", "大家都不守規矩"] },
  { q: "⚖️ 開班會時，「附議」是什麼意思？", a: "贊同討論這個提議", wrongs: ["反對這個提議", "立刻散會", "舉手離開"] },
  { q: "⚖️ 開班會時突然想到新提議，應該在哪一個階段提出？", a: "臨時動議時", wrongs: ["宣布開會時", "散會之後", "幹部報告時"] },
  { q: "⚖️ 班會中負責「主持會議」的是哪個角色？", a: "主席", wrongs: ["司儀", "紀錄", "路隊長"] },
  { q: "⚖️ 班會中負責「宣布會議程序」的是哪個角色？", a: "司儀", wrongs: ["主席", "紀錄", "排長"] },
  { q: "⚖️ 班會表決通過後，即使自己投反對票，也要遵守哪項民主原則？", a: "服從多數、尊重少數", wrongs: ["不用遵守結果", "排擠多數同學", "大吵大鬧重投"] },
  { q: "🏡 我們每個人「最早接觸的團體」是哪一個？", a: "家庭", wrongs: ["班級", "社團", "補習班"] },
  { q: "🏡 努力練習爭取好成績、觀摩得獎作品，這屬於什麼競爭？", a: "良性競爭", wrongs: ["惡性競爭", "破壞比賽", "消極逃避"] },
  { q: "🏡 維護學童上、放學路口交通安全的是哪組服務人員？", a: "交通導護志工", wrongs: ["圖書館志工", "工友", "新生服務隊"] },
  { q: "🏡 整理與維護校園環境整潔的是哪一位服務人員？", a: "工友", wrongs: ["交通導護", "新生服務隊", "圖書館志工"] },
  { q: "🏡 遭遇家庭暴力傷害時，應該立即撥打哪一支保護專線？", a: "113 保護專線", wrongs: ["默默忍耐不說", "117 報時台", "104 查號台"] },
  { q: "🏡 遇到角色衝突（如考試與聚餐撞期）時，最適當的做法是？", a: "調整時間運用並積極溝通", wrongs: ["生氣不說話", "兩邊都放棄", "責怪家人"] },
  { q: "🏡 哪一種分擔家事的方式既安全又適當？", a: "飯後主動洗碗或和家人拖地", wrongs: ["自己爬高櫃子拿物", "幫妹妹直接寫作業", "請假去餐廳打工"] },
  { q: "🏡 五月學校舉辦做康乃馨與寫感恩卡，最可能是什麼活動？", a: "母親節感恩活動", wrongs: ["端午節划龍舟", "中秋烤肉", "萬聖節遊行"] },
  { q: "🛡️ 使用瓦斯熱水器時，為了安全一定要怎麼做？", a: "打開窗戶保持空氣流通", wrongs: ["緊閉門窗", "在濕地板奔跑", "把窗戶封死"] },
  { q: "🛡️ 上學路上發現有陌生人跟蹤，應該立刻向哪裡求助？", a: "貼有「愛心服務站」的商家", wrongs: ["躲進無人的廁所", "轉頭質問陌生人", "繼續走到偏僻巷子"] },
  { q: "🛡️ 誰能為我們提供「專業的醫療照顧」與施打預防針？", a: "醫師與護理師", wrongs: ["班長", "工友", "交通導護"] },
  { q: "🛡️ 下列哪一項屬於「個人隱私」，未經同意不可隨意公開？", a: "日記、考試成績與住家地址", wrongs: ["學校制服樣式", "水壺顏色", "課堂公開意見"] },
  { q: "🛡️ 下列哪一個空間「不是」私密空間？", a: "圖書館", wrongs: ["游泳池更衣室", "服裝店試衣間", "學校廁所"] },
  { q: "🛡️ 警告大家不准和某位同學一起打球或孤立他，是哪種霸凌？", a: "關係霸凌", wrongs: ["肢體霸凌", "網路霸凌", "不算霸凌"] },
  { q: "🛡️ 一直嘲笑同學是「愛吃鬼」或亂取難聽綽號，是哪種霸凌？", a: "言語霸凌", wrongs: ["肢體霸凌", "關係霸凌", "良性競爭"] },
  { q: "🛡️ 偷拍同學醜照上傳網路和網友一起取笑，屬於哪種霸凌？", a: "網路霸凌", wrongs: ["肢體霸凌", "關係霸凌", "開玩笑不算霸凌"] }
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
    arcadeDeck = shuffleArr(SOCIAL_ARCADE_BANK);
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
    updateMascot('🌟 太棒了！你是最棒的小小公民！', 'cheer');
    setTimeout(() => nextArcadeRound(), 380);
  } else {
    playSound('wrong');
    btn.style.background = '#EF4444';
    btn.style.borderColor = '#F87171';
    updateMascot('🐻 再想一下喔，看看題目關鍵字！', 'encourage');
    setTimeout(() => { btn.style.background = ''; btn.style.borderColor = ''; }, 420);
  }
}

// --- 單元互動體驗台 ---
function getUnitLabHtml(labType) {
  if (labType === 'study_plan') {
    return `
      <div class="lab-box">
        <div class="lab-title"><span>📋</span><span>互動學習台 1：學習前・中・後 ＆ 學習計畫四步驟</span></div>
        <div class="lab-desc">點選下方階段按鈕，快速掌握三年級最高效的學習方法與規劃順序！</div>
        <div class="lab-btn-grid">
          <button type="button" class="lab-btn active" onclick="showSocialLab('study_before', this)">📖 學習前（預習）</button>
          <button type="button" class="lab-btn" onclick="showSocialLab('study_during', this)">✏️ 學習中（上課）</button>
          <button type="button" class="lab-btn" onclick="showSocialLab('study_after', this)">💡 學習後（複習延伸）</button>
          <button type="button" class="lab-btn" onclick="showSocialLab('study_steps', this)">🎯 學習計畫 4 步驟</button>
        </div>
        <div class="lab-stage" id="socialLabOutput"></div>
      </div>
    `;
  }
  if (labType === 'class_meeting') {
    return `
      <div class="lab-box">
        <div class="lab-title"><span>🗳️</span><span>互動學習台 2：民主班會 5 大流程與幹部職責</span></div>
        <div class="lab-desc">點選班會步驟或角色卡片，模擬一場標準的民主班會！</div>
        <div class="lab-btn-grid">
          <button type="button" class="lab-btn active" onclick="showSocialLab('cm_flow', this)">📜 班會 5 步驟順序</button>
          <button type="button" class="lab-btn" onclick="showSocialLab('cm_roles', this)">🎤 主席／司儀／紀錄</button>
          <button type="button" class="lab-btn" onclick="showSocialLab('cm_officers', this)">🏅 班長／排長／股長</button>
          <button type="button" class="lab-btn" onclick="showSocialLab('cm_vote', this)">⚖️ 附議與表決原則</button>
        </div>
        <div class="lab-stage" id="socialLabOutput"></div>
      </div>
    `;
  }
  if (labType === 'campus_family') {
    return `
      <div class="lab-box">
        <div class="lab-title"><span>🤝</span><span>互動學習台 3：校園感恩服務隊 ＆ 溫暖家庭小幫手</span></div>
        <div class="lab-desc">點擊卡片認識校園熱心服務人員與家庭分工、求助管道！</div>
        <div class="lab-btn-grid">
          <button type="button" class="lab-btn active" onclick="showSocialLab('cf_helpers', this)">🏫 校園四大服務人員</button>
          <button type="button" class="lab-btn" onclick="showSocialLab('cf_compete', this)">🏆 良性競爭秘訣</button>
          <button type="button" class="lab-btn" onclick="showSocialLab('cf_family', this)">🏡 家庭角色與家事</button>
          <button type="button" class="lab-btn" onclick="showSocialLab('cf_113', this)">📞 113 保護專線</button>
        </div>
        <div class="lab-stage" id="socialLabOutput"></div>
      </div>
    `;
  }
  return `
    <div class="lab-box">
      <div class="lab-title"><span>🛡️</span><span>互動學習台 4：安全・隱私・四大霸凌分辨判官</span></div>
      <div class="lab-desc">點選各個主題，立刻學會辨識四大霸凌、保護個人隱私與居家外出安全！</div>
      <div class="lab-btn-grid">
        <button type="button" class="lab-btn active" onclick="showSocialLab('sp_bully', this)">🚫 四大霸凌類型分辨</button>
        <button type="button" class="lab-btn" onclick="showSocialLab('sp_privacy', this)">🔒 隱私紅綠燈</button>
        <button type="button" class="lab-btn" onclick="showSocialLab('sp_safety', this)">🏠 居家與外出安全</button>
        <button type="button" class="lab-btn" onclick="showSocialLab('sp_action', this)">🆘 遇霸凌／跟蹤怎麼辦</button>
      </div>
      <div class="lab-stage" id="socialLabOutput"></div>
    </div>
  `;
}

function showSocialLab(key, btn) {
  if (btn) {
    btn.parentElement.querySelectorAll('.lab-btn').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
  }
  const map = {
    study_before: '<strong>📖 學習前（預習準備）：</strong><br>• 先閱讀課文內容，在不懂的地方「做上記號」，再查資料或請教身邊大人。<br>• 切記：不可以跳過不理會，也不要以為預習過上課就可以趴下睡覺！',
    study_during: '<strong>✏️ 學習中（課堂專注）：</strong><br>• 專心聽講、記錄重點，踴躍參與小組討論並提出看法。<br>• 有疑問時「舉手向老師發問」，不要假裝聽懂。',
    study_after: '<strong>💡 學習後（複習與延伸）：</strong><br>• 認真思考並自己完成作業（絕不抄襲同學或解答）。<br>• 整理上課筆記、複習重點，並到圖書館或上網查資料延伸學習。',
    study_steps: '<strong>🎯 學習計畫四步驟（必考排序！）：</strong><br>① <strong>尋找想完成的事</strong> ➔ ② <strong>依時間排列目標順序，並找出合適方法與資源</strong> ➔ ③ <strong>執行學習計畫</strong> ➔ ④ <strong>達成目標</strong>。<br>• 遇困難時：請教老師、調整方法或調整時間，不輕言放棄！',
    cm_flow: '<strong>📜 民主班會 5 大流程（必考順序！）：</strong><br>① <strong>主席宣布開會</strong> ➔ ② <strong>主席與幹部報告</strong> ➔ ③ <strong>提案討論</strong> ➔ ④ <strong>臨時動議</strong> ➔ ⑤ <strong>散會，請老師指導</strong>。',
    cm_roles: '<strong>🎤 班會三核心角色：</strong><br>• <strong>主席</strong>：負責主持會議、維持發言秩序（同學舉手經主席同意再發言）。<br>• <strong>司儀</strong>：負責宣布會議程序。<br>• <strong>紀錄</strong>：負責記錄會議討論與表決結果。',
    cm_officers: '<strong>🏅 班級幹部職責（熱心服務同學）：</strong><br>• <strong>班長</strong>：喊「起立、敬禮、坐下」口令並服務全班。<br>• <strong>排長</strong>：有責任心幫忙收發作業。<br>• <strong>體育股長</strong>：帶領大家做體操與協助體育課。<br>• <strong>路隊長</strong>：熟悉放學路線，帶領大家排好放學路隊。',
    cm_vote: '<strong>⚖️ 民主表決與附議原則：</strong><br>• <strong>附議</strong>＝贊同大家一起討論這個提議。<br>• 表決前要先<strong>充分討論</strong>，先提議的事先表決。<br>• 通過後務必<strong>服從多數、尊重少數</strong>，即使投反對票也要遵守結果！',
    cf_helpers: '<strong>🏫 感謝校園四大服務人員：</strong><br>• <strong>交通導護志工</strong>：維護學童上、放學交通安全。<br>• <strong>工友</strong>：整理及維護校園環境。<br>• <strong>圖書館志工</strong>：書籍借還服務及諮詢。<br>• <strong>新生服務隊</strong>：協助新生認識校園環境。',
    cf_compete: '<strong>🏆 什麼是良性競爭？</strong><br>• 努力練習爭取好成績、觀摩得獎作品學習別人優點，適度的良性競爭對學習很有幫助！<br>• 破壞作品、嘲笑同學或討厭成績好的同學皆為不當行為。',
    cf_family: '<strong>🏡 家庭是最早接觸的團體：</strong><br>• 每個家庭組成與習慣不同，應互相體諒與尊重。<br>• 好幫手行為：飯後洗碗、倒垃圾、整理房間、一起拖地；不可自己爬高櫃拿物、不可請假打工、不可幫弟妹直接寫作業。',
    cf_113: '<strong>📞 遇到暴力傷害別忍耐！</strong><br>• 當有人以暴力傷害自己或家人時，絕不可以默默忍耐！<br>• 立刻撥打 <strong>113 保護專線</strong>、向信任的親人或師長求助。',
    sp_bully: '<strong>🚫 四大校園霸凌類型（跨班長期欺負也算霸凌！）：</strong><br>• <strong>肢體霸凌</strong>：毆打推擠弱小同學、勒索零用錢。<br>• <strong>言語霸凌</strong>：長期取笑「愛吃鬼」、亂取難聽綽號。<br>• <strong>關係霸凌</strong>：警告大家不准和某同學打球、故意排擠孤立。<br>• <strong>網路霸凌</strong>：偷拍醜照上傳網路取笑、發起「最討厭的人」網路票選。',
    sp_privacy: '<strong>🔒 隱私紅綠燈：</strong><br>• <strong>🔴 屬於隱私（不可任意窺探洩漏）</strong>：日記、聯絡簿心情漫畫、考試成績、悄悄話、家人電話、住家地址；更衣室／廁所／試衣間屬私密空間。<br>• <strong>🟢 非隱私（公開外觀）</strong>：學校制服、外貌長相、書包水壺樣式、課堂公開討論意見、圖書館公共空間。',
    sp_safety: '<strong>🏠 居家與外出安全守則：</strong><br>• <strong>居家</strong>：窗戶加裝防墜、瓦斯熱水器「開窗通風」、小心熱水壺、遠離欄杆、不在濕地板奔跑。<br>• <strong>外出</strong>：騎機車戴安全帽、搭汽車繫安全帶、過馬路看來車、去公園先告知父母。',
    sp_action: '<strong>🆘 遇到危險或霸凌的正確應對：</strong><br>• <strong>遇陌生人跟蹤</strong>：立刻向有「<strong>愛心服務站</strong>」標誌的商家求助（勿躲廁所或單獨質問）。<br>• <strong>遇更衣室偷看</strong>：立刻向店長或大人反映。<br>• <strong>遇霸凌</strong>：馬上離開現場、拒絕對方，並向老師、父母求助或向學校申訴！'
  };
  const out = document.getElementById('socialLabOutput');
  if (out) out.innerHTML = map[key] || '';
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
        <span class="badge-tag">${unit.topics.length} 大主題重點 ＋ 互動學習台 ＋ ${unit.quiz.length} 題真題</span>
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

      <h3 style="margin:22px 0 12px; color:var(--text-main); font-size:1.18rem;">✏️ 翰林作業簿與 8K 評量單真題闖關（選項自動隨機化）</h3>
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
                <strong>🐻 小暖熊解析：</strong>${q.steps}
              </div>
            </div>
          `;
        }).join('')}
      </div>
    </div>
  `;

  stage.innerHTML = html;
  const defaultKeys = { study_plan: 'study_before', class_meeting: 'cm_flow', campus_family: 'cf_helpers', safety_privacy: 'sp_bully' };
  showSocialLab(defaultKeys[unit.labType]);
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
    updateMascot('🎯 太棒了！這個社會觀念你完全答對囉！', 'cheer');
  } else {
    btn.classList.add('wrong-opt');
    card.classList.add('wrong-item');
    playSound('wrong');
    resetCombo();
    updateMascot('🐻 沒關係，看看小暖熊解析，下次一定答對！', 'encourage');
  }
  exp.style.display = 'block';
}

function startMockExam(scope) {
  let pool = [];
  if (scope === 'midterm') {
    pool = [...INLINE_CURRICULUM[0].quiz, ...INLINE_CURRICULUM[1].quiz];
    mockState.label = '期中成績考查模擬（第 1～2 單元）';
  } else if (scope === 'final') {
    pool = [...INLINE_CURRICULUM[2].quiz, ...INLINE_CURRICULUM[3].quiz];
    mockState.label = '期末成績考查模擬（第 3～4 單元）';
  } else {
    pool = INLINE_CURRICULUM.flatMap(u => u.quiz);
    mockState.label = '3上社會全冊總挑戰（第 1～4 單元）';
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
        <div class="quiz-explain" id="mockExp"><strong>🐻 小暖熊解析：</strong>${q.steps}</div>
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
        <div style="font-size:4.2rem; margin-bottom:10px;">${pct >= 80 ? '🏆' : '🐻'}</div>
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
  updateMascot('嗨！我是小暖熊班長 🐻 一起學民主班會、護隱私、反霸凌拿滿分吧！', 'happy');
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
