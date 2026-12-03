import streamlit as st
import streamlit.components.v1 as components

# ==========================================
# 1. STREAMLIT PAGE CONFIGURATION & FULLSCREEN CSS
# ==========================================
st.set_page_config(
    page_title="NEON BEAT 3D - 4-Key Rhythm Game",
    page_icon="🎵",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Streamlit 기본 여백과 헤더를 최소화하여 게임 화면이 꽉 차도록 설정
st.markdown(
    """
    <style>
        #MainMenu {visibility: hidden;}
        header {visibility: hidden;}
        footer {visibility: hidden;}
        .block-container {
            padding-top: 0rem !important;
            padding-bottom: 0rem !important;
            padding-left: 0rem !important;
            padding-right: 0rem !important;
            max-width: 100% !important;
        }
        iframe {
            display: block;
            width: 100vw !important;
            height: 100vh !important;
            border: none !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# ==========================================
# 2. EMBEDDED 3D RHYTHM GAME HTML / CSS / JS
# ==========================================
GAME_HTML = """<!DOCTYPE html>
<html lang="ko">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
    <title>NEON BEAT 3D - 4-Key Rhythm Game</title>
    <!-- Tailwind CSS -->
    <script src="https://cdn.tailwindcss.com"></script>
    <!-- Three.js 3D Engine -->
    <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
    <!-- Google Fonts: Orbitron & Inter -->
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link
      href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&family=Orbitron:wght@600;700;800;900&display=swap"
      rel="stylesheet"
    />
    <style>
      * {
        box-sizing: border-box;
        touch-action: manipulation;
      }

      .touch-btn, canvas {
        user-select: none;
        -webkit-user-select: none;
      }

      body {
        margin: 0;
        padding: 0;
        background-color: #030712;
        background-image: radial-gradient(circle at 50% 15%, #0f172a 0%, #030712 80%);
        color: #f8fafc;
        font-family: "Inter", sans-serif;
        overflow: hidden;
        display: flex;
        align-items: center;
        justify-content: center;
        min-height: 100vh;
      }

      .font-orbitron {
        font-family: "Orbitron", sans-serif;
      }

      #game-shell {
        position: relative;
        width: 100vw;
        height: 100vh;
        height: 100dvh;
        background-color: #0f172a;
        border: none;
        border-radius: 0;
        overflow: hidden;
        display: flex;
        flex-direction: column;
        box-shadow: inset 0 0 24px rgba(15, 23, 42, 0.9);
      }

      #three-container {
        position: relative;
        flex: 1;
        width: 100%;
        height: 100%;
        overflow: hidden;
        background: #020617;
      }

      #three-container canvas {
        display: block;
        width: 100% !important;
        height: 100% !important;
      }

      .touch-btn.active {
        transform: scale(0.93) translateY(2px);
        filter: brightness(1.45);
      }

      .neon-text-cyan {
        text-shadow: 0 0 10px rgba(6, 182, 212, 0.75), 0 0 24px rgba(6, 182, 212, 0.45);
      }

      @keyframes floatJudgment {
        0% {
          opacity: 1;
          transform: translate(-50%, 0) scale(0.85);
        }
        20% {
          opacity: 1;
          transform: translate(-50%, -8px) scale(1.1);
        }
        100% {
          opacity: 0;
          transform: translate(-50%, -26px) scale(0.98);
        }
      }

      .judgment-anim {
        animation: floatJudgment 0.42s cubic-bezier(0.16, 1, 0.3, 1) forwards;
      }

      @keyframes comboPulse {
        0% {
          transform: scale(1.22);
        }
        100% {
          transform: scale(1);
        }
      }

      .combo-pop {
        animation: comboPulse 0.16s ease-out forwards;
      }

      @keyframes milestoneBanner {
        0% {
          opacity: 0;
          transform: translate(-50%, -50%) scale(0.7);
        }
        18% {
          opacity: 1;
          transform: translate(-50%, -50%) scale(1.06);
        }
        80% {
          opacity: 1;
          transform: translate(-50%, -50%) scale(1);
        }
        100% {
          opacity: 0;
          transform: translate(-50%, -62%) scale(1.04);
        }
      }

      .milestone-anim {
        animation: milestoneBanner 1.15s cubic-bezier(0.22, 1, 0.36, 1) forwards;
      }

      @keyframes shakeBreak {
        0%, 100% { transform: translate(-50%, -50%) rotate(0deg); }
        25% { transform: translate(-54%, -50%) rotate(-4deg); }
        50% { transform: translate(-46%, -50%) rotate(4deg); }
        75% { transform: translate(-52%, -50%) rotate(-2deg); }
      }

      .break-anim {
        animation: shakeBreak 0.32s ease-in-out;
      }

      /* Custom Scrollbar for Track List */
      ::-webkit-scrollbar {
        width: 5px;
      }
      ::-webkit-scrollbar-track {
        background: rgba(15, 23, 42, 0.6);
      }
      ::-webkit-scrollbar-thumb {
        background: rgba(6, 182, 212, 0.4);
        border-radius: 9999px;
      }
    </style>
  </head>
  <body tabindex="0">
    <div id="game-shell">
      <!-- Top HUD Bar -->
      <header class="z-20 flex items-center justify-between px-4 py-2.5 bg-slate-950/90 border-b border-slate-800/90 backdrop-blur-md">
        <div class="flex items-center gap-2.5">
          <button
            id="btn-quit"
            onclick="quitToMenu()"
            class="px-2.5 py-1 rounded-lg bg-slate-800/90 hover:bg-slate-700 text-slate-300 text-xs font-bold border border-slate-700 transition"
          >
            MENU
          </button>
          <div>
            <div id="hud-song-title" class="font-orbitron text-xs sm:text-sm font-extrabold text-cyan-300 tracking-wider truncate max-w-[175px] sm:max-w-[230px]">
              CYBER HORIZON
            </div>
            <div class="flex items-center gap-2 text-[10px] font-bold text-slate-400">
              <span id="hud-diff-badge" class="px-1.5 py-0.5 rounded bg-cyan-500/20 text-cyan-300 border border-cyan-500/40">NORMAL</span>
              <span id="hud-bpm">124 BPM</span>
            </div>
          </div>
        </div>

        <div class="text-right">
          <div id="hud-score" class="font-orbitron text-base sm:text-lg font-black text-white tracking-wider">000000</div>
          <div class="flex items-center justify-end gap-2 text-[11px] font-bold">
            <span id="hud-accuracy" class="text-emerald-400">100.0%</span>
            <span id="hud-rank" class="font-orbitron px-1.5 py-0.2 rounded bg-slate-800 text-cyan-300">S</span>
          </div>
        </div>
      </header>

      <!-- Song Progress Bar -->
      <div class="z-20 w-full h-1.5 bg-slate-950 overflow-hidden">
        <div
          id="song-progress-bar"
          class="h-full w-0 bg-gradient-to-r from-cyan-400 via-pink-500 to-amber-400 transition-all duration-100"
        ></div>
      </div>

      <!-- 3D Runway Stage & Floating Overlays -->
      <div id="three-container">
        <!-- Combo Fever Perimeter Glow -->
        <div
          id="fever-border-glow"
          class="pointer-events-none absolute inset-0 z-10 opacity-0 transition-opacity duration-300"
        ></div>

        <!-- Center Combo Display -->
        <div
          id="combo-overlay"
          class="pointer-events-none absolute top-[15%] left-1/2 -translate-x-1/2 -translate-y-1/2 z-10 flex flex-col items-center justify-center text-center opacity-0 transition-opacity duration-150"
        >
          <div id="combo-count" class="font-orbitron text-5xl sm:text-6xl font-black leading-none text-white drop-shadow-[0_0_16px_rgba(6,182,212,0.8)]">
            0
          </div>
          <div id="combo-label" class="font-orbitron text-[11px] font-extrabold leading-none tracking-[0.28em] pl-[0.28em] text-cyan-300 uppercase mt-1">
            COMBO
          </div>
          <div id="combo-tier-badge" class="hidden mt-1.5 px-2.5 py-0.5 rounded-full text-[10px] font-orbitron font-black tracking-widest uppercase">
            FEVER x2
          </div>
        </div>

        <!-- Milestone / Break Banner -->
        <div
          id="milestone-overlay"
          class="pointer-events-none absolute top-[28%] left-1/2 -translate-x-1/2 -translate-y-1/2 z-20 hidden"
        >
          <div
            id="milestone-text"
            class="font-orbitron text-sm sm:text-base font-black tracking-widest px-4 py-1.5 rounded-full bg-slate-950/90 border border-cyan-400/70 text-cyan-200 shadow-[0_0_20px_rgba(6,182,212,0.5)] whitespace-nowrap"
          >
            50 COMBO!
          </div>
        </div>

        <!-- Floating Judgment Popup -->
        <div
          id="judgment-overlay"
          class="pointer-events-none absolute top-[62%] left-1/2 -translate-x-1/2 z-10 font-orbitron text-xl sm:text-2xl font-black tracking-wider opacity-0"
        >
          PERFECT
        </div>
      </div>

      <!-- On-Screen Touch Controls (4 Distinct Neon Colors: Cyan, Pink, Emerald, Amber) -->
      <div class="z-20 w-full bg-slate-950 border-t border-slate-800 px-2 sm:px-3 py-2.5">
        <div class="w-full grid grid-cols-4 gap-2 sm:gap-2.5">
          <button id="btn-0" class="touch-btn w-full h-16 sm:h-20 rounded-2xl bg-slate-900 border-2 border-cyan-500/70 text-cyan-400 shadow-[0_0_16px_rgba(6,182,212,0.35)] font-orbitron font-black text-2xl sm:text-3xl flex items-center justify-center transition-transform">
            Q
          </button>
          <button id="btn-1" class="touch-btn w-full h-16 sm:h-20 rounded-2xl bg-slate-900 border-2 border-pink-500/70 text-pink-400 shadow-[0_0_16px_rgba(236,72,153,0.35)] font-orbitron font-black text-2xl sm:text-3xl flex items-center justify-center transition-transform">
            W
          </button>
          <button id="btn-2" class="touch-btn w-full h-16 sm:h-20 rounded-2xl bg-slate-900 border-2 border-emerald-500/70 text-emerald-400 shadow-[0_0_16px_rgba(16,185,129,0.35)] font-orbitron font-black text-2xl sm:text-3xl flex items-center justify-center transition-transform">
            O
          </button>
          <button id="btn-3" class="touch-btn w-full h-16 sm:h-20 rounded-2xl bg-slate-900 border-2 border-amber-500/70 text-amber-400 shadow-[0_0_16px_rgba(245,158,11,0.35)] font-orbitron font-black text-2xl sm:text-3xl flex items-center justify-center transition-transform">
            P
          </button>
        </div>
      </div>

      <!-- Start / Track Selection Overlay -->
      <div id="start-screen" class="absolute inset-0 z-30 bg-slate-950/95 backdrop-blur-md flex flex-col items-center justify-center p-4 sm:p-6 overflow-y-auto">
        <div class="w-full max-w-xl flex flex-col justify-between h-full max-h-[820px]">
        <div>
          <div class="text-center pt-1 pb-3">
            <div class="inline-block px-3 py-0.5 rounded-full bg-cyan-500/15 border border-cyan-400/40 text-cyan-300 font-orbitron text-[10px] font-bold tracking-[0.25em] mb-1">
              3D ARCADE RHYTHM ENGINE
            </div>
            <h1 class="font-orbitron text-3xl sm:text-4xl font-black tracking-wider text-white neon-text-cyan">
              NEON BEAT
            </h1>
            <p class="text-xs text-slate-400 mt-1">
              키보드 <span class="text-cyan-300 font-bold">Q · W · O · P</span> 또는 하단 터치 건반으로 연주하세요
            </p>
          </div>

          <!-- Track List -->
          <div class="mb-3">
            <div class="flex items-center justify-between text-[11px] font-orbitron font-bold text-slate-400 mb-1.5 px-1">
              <span>SELECT TRACK</span>
              <span id="s-rank-counter" class="text-amber-300">S-RANKS: 0 / 6</span>
            </div>
            <div id="song-list" class="space-y-2 max-h-[260px] sm:max-h-[300px] overflow-y-auto pr-1"></div>
          </div>

          <!-- Difficulty Selector (5 Tiers: V.EASY ~ EXPERT) -->
          <div class="mb-3">
            <div class="flex items-center justify-between text-[11px] font-orbitron font-bold text-slate-400 mb-1.5 px-1">
              <span>DIFFICULTY</span>
              <span id="diff-note-estimate" class="text-cyan-300">EST. NOTES: --</span>
            </div>
            <div id="difficulty-grid" class="grid grid-cols-5 gap-1.5">
              <button
                data-diff="VERY EASY"
                onclick="selectDifficulty('VERY EASY')"
                class="diff-btn py-2 px-1 rounded-xl border text-[10px] sm:text-xs font-orbitron font-extrabold transition"
              >
                V.EASY
              </button>
              <button
                data-diff="EASY"
                onclick="selectDifficulty('EASY')"
                class="diff-btn py-2 px-1 rounded-xl border text-[10px] sm:text-xs font-orbitron font-extrabold transition"
              >
                EASY
              </button>
              <button
                data-diff="NORMAL"
                onclick="selectDifficulty('NORMAL')"
                class="diff-btn py-2 px-1 rounded-xl border text-[10px] sm:text-xs font-orbitron font-extrabold transition"
              >
                NORMAL
              </button>
              <button
                data-diff="HARD"
                onclick="selectDifficulty('HARD')"
                class="diff-btn py-2 px-1 rounded-xl border text-[10px] sm:text-xs font-orbitron font-extrabold transition"
              >
                HARD
              </button>
              <button
                data-diff="EXPERT"
                onclick="selectDifficulty('EXPERT')"
                class="diff-btn py-2 px-1 rounded-xl border text-[10px] sm:text-xs font-orbitron font-extrabold transition"
              >
                EXPERT
              </button>
            </div>
          </div>
        </div>

        <!-- Selected Song Preview Card & Launch Button -->
        <div class="bg-slate-900/90 border border-slate-800 rounded-2xl p-3.5">
          <div class="flex items-center justify-between mb-2.5">
            <div>
              <div id="preview-title" class="font-orbitron text-sm sm:text-base font-black text-white">CYBER HORIZON</div>
              <div id="preview-subtitle" class="text-xs text-slate-400">Synthwave Drive · 124 BPM</div>
            </div>
            <div class="text-right">
              <div id="preview-min-diff" class="text-[10px] font-orbitron font-bold px-2 py-0.5 rounded bg-cyan-500/20 text-cyan-300 border border-cyan-500/30">
                MIN: VERY EASY
              </div>
              <div id="preview-duration" class="text-[11px] text-slate-400 mt-0.5 font-semibold">01:30</div>
            </div>
          </div>

          <button
            id="btn-start-game"
            onclick="startGame()"
            class="w-full py-3.5 rounded-xl bg-gradient-to-r from-cyan-500 via-blue-500 to-pink-500 hover:brightness-110 active:scale-[0.99] text-white font-orbitron font-black text-base tracking-widest shadow-[0_0_24px_rgba(6,182,212,0.45)] transition"
          >
            PLAY STAGE
          </button>
        </div>
        </div>
      </div>

      <!-- Final Result Modal -->
      <div id="result-modal" class="hidden absolute inset-0 z-40 bg-slate-950/95 backdrop-blur-lg flex flex-col items-center justify-center p-5 text-center">
        <div class="w-full max-w-sm bg-slate-900/95 border border-cyan-500/40 rounded-2xl p-5 shadow-[0_0_35px_rgba(6,182,212,0.3)]">
          <div id="result-badge" class="inline-block px-3 py-0.5 rounded-full bg-cyan-500/20 border border-cyan-400/50 text-cyan-300 font-orbitron text-[10px] font-bold tracking-widest mb-2">
            STAGE CLEAR
          </div>
          <h2 id="result-song-title" class="font-orbitron text-lg font-black text-white">CYBER HORIZON</h2>
          <div id="result-diff-label" class="text-xs font-bold text-slate-400 mb-3">NORMAL</div>

          <div class="my-3 flex items-center justify-center gap-5">
            <div>
              <div class="text-[10px] font-orbitron text-slate-400">RANK</div>
              <div id="result-rank" class="font-orbitron text-6xl font-black text-cyan-300 drop-shadow-[0_0_16px_rgba(6,182,212,0.7)]">
                S
              </div>
            </div>
            <div class="text-left space-y-1">
              <div>
                <div class="text-[10px] font-orbitron text-slate-400">SCORE</div>
                <div id="result-score" class="font-orbitron text-xl font-black text-white">000000</div>
              </div>
              <div>
                <div class="text-[10px] font-orbitron text-slate-400">ACCURACY / MAX COMBO</div>
                <div class="font-orbitron text-sm font-bold text-emerald-400">
                  <span id="result-acc">100.0%</span> · <span id="result-max-combo" class="text-amber-300">0</span>x
                </div>
              </div>
            </div>
          </div>

          <div class="grid grid-cols-4 gap-1.5 bg-slate-950/80 rounded-xl p-2.5 border border-slate-800 text-center my-4">
            <div>
              <div class="text-[9px] font-orbitron text-cyan-300 font-bold">PERFECT</div>
              <div id="stat-perfect" class="font-orbitron text-sm font-black text-white">0</div>
            </div>
            <div>
              <div class="text-[9px] font-orbitron text-emerald-300 font-bold">GREAT</div>
              <div id="stat-great" class="font-orbitron text-sm font-black text-white">0</div>
            </div>
            <div>
              <div class="text-[9px] font-orbitron text-amber-300 font-bold">GOOD</div>
              <div id="stat-good" class="font-orbitron text-sm font-black text-white">0</div>
            </div>
            <div>
              <div class="text-[9px] font-orbitron text-rose-400 font-bold">MISS</div>
              <div id="stat-miss" class="font-orbitron text-sm font-black text-white">0</div>
            </div>
          </div>

          <div class="grid grid-cols-2 gap-2.5">
            <button
              onclick="quitToMenu()"
              class="py-3 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-200 font-orbitron font-bold text-xs tracking-wider transition"
            >
              TRACK LIST
            </button>
            <button
              onclick="startGame()"
              class="py-3 rounded-xl bg-gradient-to-r from-cyan-500 to-blue-600 hover:brightness-110 text-white font-orbitron font-black text-xs tracking-wider shadow-[0_0_16px_rgba(6,182,212,0.4)] transition"
            >
              RETRY
            </button>
          </div>
        </div>
      </div>
    </div>

    <script>
      // ==========================================
      // 1. TRACK & DIFFICULTY CONFIGURATION
      // ==========================================
      const DIFFICULTY_ORDER = ["VERY EASY", "EASY", "NORMAL", "HARD", "EXPERT"];

      const DIFFICULTY_SETTINGS = {
        "VERY EASY": {
          speed: 19,
          stepBeats: 1.0,
          noteProb: 0.56,
          doubleProb: 0.0,
          holdChance: 0.04,
          techPatternChance: 0.0,
          color: "#38bdf8",
          badgeBg: "rgba(56, 189, 248, 0.18)",
        },
        EASY: {
          speed: 22,
          stepBeats: 0.75,
          noteProb: 0.62,
          doubleProb: 0.02,
          holdChance: 0.06,
          techPatternChance: 0.0,
          color: "#34d399",
          badgeBg: "rgba(52, 211, 153, 0.18)",
        },
        NORMAL: {
          speed: 25,
          stepBeats: 0.5,
          noteProb: 0.64,
          doubleProb: 0.06,
          holdChance: 0.08,
          techPatternChance: 0.0,
          color: "#fbbf24",
          badgeBg: "rgba(251, 191, 36, 0.18)",
        },
        HARD: {
          speed: 29,
          stepBeats: 0.5,
          noteProb: 0.76,
          doubleProb: 0.12,
          holdChance: 0.1,
          techPatternChance: 0.0,
          color: "#f43f5e",
          badgeBg: "rgba(244, 63, 94, 0.18)",
        },
        EXPERT: {
          speed: 33,
          stepBeats: 0.375,
          noteProb: 0.8,
          doubleProb: 0.18,
          holdChance: 0.12,
          techPatternChance: 0.18,
          color: "#c084fc",
          badgeBg: "rgba(192, 132, 252, 0.22)",
        },
      };

      const SONGS = [
        {
          id: "cyber_horizon",
          title: "CYBER HORIZON",
          subtitle: "Synthwave Drive",
          bpm: 122,
          durationSec: 88,
          baseDiff: "VERY EASY",
          rootFreq: 130.81, // C3
          scale: [0, 3, 5, 7, 10, 12, 15, 17],
          accentColor: "#06b6d4",
        },
        {
          id: "neon_cascade",
          title: "NEON CASCADE",
          subtitle: "Electric Pulse",
          bpm: 132,
          durationSec: 92,
          baseDiff: "EASY",
          rootFreq: 146.83, // D3
          scale: [0, 2, 3, 7, 9, 12, 14, 15],
          accentColor: "#10b981",
        },
        {
          id: "starlight_express",
          title: "STARLIGHT EXPRESS",
          subtitle: "Future Bass",
          bpm: 142,
          durationSec: 96,
          baseDiff: "NORMAL",
          rootFreq: 164.81, // E3
          scale: [0, 3, 5, 7, 10, 12, 14, 15],
          accentColor: "#f59e0b",
        },
        {
          id: "crimson_overdrive",
          title: "CRIMSON OVERDRIVE",
          subtitle: "Cyberpunk Trance",
          bpm: 154,
          durationSec: 100,
          baseDiff: "HARD",
          rootFreq: 110.0, // A2
          scale: [0, 1, 4, 5, 7, 8, 11, 12],
          accentColor: "#f43f5e",
        },
        {
          id: "astral_vortex",
          title: "ASTRAL VORTEX",
          subtitle: "Hardcore Rave",
          bpm: 166,
          durationSec: 104,
          baseDiff: "HARD",
          rootFreq: 123.47, // B2
          scale: [0, 2, 3, 6, 7, 9, 11, 12],
          accentColor: "#ec4899",
        },
        {
          id: "hyperdrive_supernova",
          title: "HYPERDRIVE SUPERNOVA",
          subtitle: "Boss Core Speed",
          bpm: 178,
          durationSec: 108,
          baseDiff: "EXPERT",
          rootFreq: 98.0, // G2
          scale: [0, 1, 3, 5, 7, 8, 10, 12],
          accentColor: "#a855f7",
        },
      ];

      const LANE_COLORS_HEX = [0x06b6d4, 0xec4899, 0x10b981, 0xf59e0b];
      const LANE_COLORS_CSS = ["#06b6d4", "#ec4899", "#10b981", "#f59e0b"];
      const KEY_MAP = { KeyQ: 0, KeyW: 1, KeyO: 2, KeyP: 3 };

      // ==========================================
      // 2. GAME STATE & PERSISTENT S-RANK STORAGE
      // ==========================================
      let selectedSong = SONGS[0];
      let selectedDifficulty = "NORMAL";
      let sRankRecords = {};

      try {
        const saved = localStorage.getItem("neon_beat_s_ranks_v1");
        if (saved) sRankRecords = JSON.parse(saved);
      } catch (e) {
        sRankRecords = {};
      }

      function saveSRankRecord(songId, diff) {
        const key = `${songId}__${diff}`;
        sRankRecords[key] = true;
        try {
          localStorage.setItem("neon_beat_s_ranks_v1", JSON.stringify(sRankRecords));
        } catch (e) {}
        updateSRankBadgesUI();
      }

      function hasAnySRankForSong(songId) {
        return Object.keys(sRankRecords).some((k) => k.startsWith(`${songId}__`) && sRankRecords[k]);
      }

      function updateSRankBadgesUI() {
        const clearedSongs = SONGS.filter((s) => hasAnySRankForSong(s.id)).length;
        const counterEl = document.getElementById("s-rank-counter");
        if (counterEl) counterEl.textContent = `S-RANKS: ${clearedSongs} / ${SONGS.length}`;
      }

      let isPlaying = false;
      let gameStartTime = 0;
      let songDuration = 90;
      let notes = [];
      let score = 0;
      let combo = 0;
      let maxCombo = 0;
      let totalJudged = 0;
      let weightedAccuracySum = 0;
      let stats = { perfect: 0, great: 0, good: 0, miss: 0 };
      let lanePressed = [false, false, false, false];
      let activeHoldNotes = [null, null, null, null];
      let lastComboTier = 0;
      let synthTimer = null;

      // ==========================================
      // 3. WEB AUDIO SYNTHESIZER (NO EXTERNAL URLS)
      // ==========================================
      let audioCtx = null;

      function initAudio() {
        if (!audioCtx) {
          const AudioContextClass = window.AudioContext || window.webkitAudioContext;
          audioCtx = new AudioContextClass();
        }
        if (audioCtx.state === "suspended") {
          audioCtx.resume();
        }
      }

      function playHitTone(lane, isHoldTick = false) {
        if (!audioCtx) return;
        try {
          const now = audioCtx.currentTime;
          const osc = audioCtx.createOscillator();
          const gain = audioCtx.createGain();
          const semitone = selectedSong.scale[(lane * 2 + (combo % 4)) % selectedSong.scale.length];
          const freq = selectedSong.rootFreq * 2 * Math.pow(2, semitone / 12);

          osc.type = isHoldTick ? "sine" : "triangle";
          osc.frequency.setValueAtTime(freq, now);
          osc.frequency.exponentialRampToValueAtTime(freq * 1.015, now + 0.09);

          const peak = isHoldTick ? 0.05 : 0.14;
          gain.gain.setValueAtTime(0.001, now);
          gain.gain.linearRampToValueAtTime(peak, now + 0.008);
          gain.gain.exponentialRampToValueAtTime(0.0008, now + (isHoldTick ? 0.06 : 0.14));

          osc.connect(gain);
          gain.connect(audioCtx.destination);
          osc.start(now);
          osc.stop(now + (isHoldTick ? 0.07 : 0.15));
        } catch (e) {}
      }

      function playBreakSound() {
        if (!audioCtx) return;
        try {
          const now = audioCtx.currentTime;
          const osc = audioCtx.createOscillator();
          const gain = audioCtx.createGain();
          osc.type = "sawtooth";
          osc.frequency.setValueAtTime(150, now);
          osc.frequency.exponentialRampToValueAtTime(52, now + 0.22);

          gain.gain.setValueAtTime(0.14, now);
          gain.gain.exponentialRampToValueAtTime(0.001, now + 0.24);

          osc.connect(gain);
          gain.connect(audioCtx.destination);
          osc.start(now);
          osc.stop(now + 0.25);
        } catch (e) {}
      }

      function playEndingFanfare() {
        if (!audioCtx) return;
        try {
          const notesSeq = [523.25, 659.25, 783.99, 1046.5];
          notesSeq.forEach((f, idx) => {
            const now = audioCtx.currentTime + idx * 0.09;
            const osc = audioCtx.createOscillator();
            const gain = audioCtx.createGain();
            osc.type = "triangle";
            osc.frequency.setValueAtTime(f, now);
            gain.gain.setValueAtTime(0.12, now);
            gain.gain.exponentialRampToValueAtTime(0.001, now + 0.35);
            osc.connect(gain);
            gain.connect(audioCtx.destination);
            osc.start(now);
            osc.stop(now + 0.36);
          });
        } catch (e) {}
      }

      function startBackgroundSynth() {
        stopBackgroundSynth();
        if (!audioCtx) return;
        const beatSec = 60 / selectedSong.bpm;
        let step = 0;

        synthTimer = setInterval(() => {
          if (!isPlaying || !audioCtx) return;
          try {
            const now = audioCtx.currentTime;
            if (step % 2 === 0) {
              const kickOsc = audioCtx.createOscillator();
              const kickGain = audioCtx.createGain();
              kickOsc.type = "sine";
              kickOsc.frequency.setValueAtTime(115, now);
              kickOsc.frequency.exponentialRampToValueAtTime(38, now + 0.13);
              kickGain.gain.setValueAtTime(0.16, now);
              kickGain.gain.exponentialRampToValueAtTime(0.001, now + 0.15);
              kickOsc.connect(kickGain);
              kickGain.connect(audioCtx.destination);
              kickOsc.start(now);
              kickOsc.stop(now + 0.16);
            }

            const scaleIdx = (step * 3 + Math.floor(step / 4)) % selectedSong.scale.length;
            const freq = selectedSong.rootFreq * Math.pow(2, selectedSong.scale[scaleIdx] / 12);
            const arpOsc = audioCtx.createOscillator();
            const arpGain = audioCtx.createGain();
            arpOsc.type = step % 4 === 0 ? "sawtooth" : "triangle";
            arpOsc.frequency.setValueAtTime(freq, now);
            arpGain.gain.setValueAtTime(0.045, now);
            arpGain.gain.exponentialRampToValueAtTime(0.0008, now + beatSec * 0.45);
            arpOsc.connect(arpGain);
            arpGain.connect(audioCtx.destination);
            arpOsc.start(now);
            arpOsc.stop(now + beatSec * 0.48);

            step++;
          } catch (e) {}
        }, (beatSec * 1000) / 2);
      }

      function stopBackgroundSynth() {
        if (synthTimer) {
          clearInterval(synthTimer);
          synthTimer = null;
        }
      }

      // ==========================================
      // 4. THREE.JS 3D PERSPECTIVE RUNWAY SCENE
      // ==========================================
      let scene, camera, renderer;
      let receptorMeshes = [];
      let receptorGlowMeshes = [];
      let laneBeamMeshes = [];
      let equalizerBars = [];
      let archGates = [];
      let warpStreaks = [];
      let bgPolyhedrons = [];
      let particles3D = [];
      let shockwaves3D = [];
      let ambientGlowLight;

      const TRACK_WIDTH = 11.2;
      const LANE_WIDTH_3D = TRACK_WIDTH / 4;
      const HIT_Z = 8.35;
      const SPAWN_Z = -46.0;
      const DESPAWN_Z = 10.8;
      const LANE_X_3D = [-4.2, -1.4, 1.4, 4.2];

      function initThreeScene() {
        const container = document.getElementById("three-container");
        scene = new THREE.Scene();
        scene.fog = new THREE.FogExp2(0x020617, 0.017);

        const width = container.clientWidth || 480;
        const height = container.clientHeight || 640;

        camera = new THREE.PerspectiveCamera(58, width / height, 0.1, 150);
        camera.position.set(0, 17.5, 6.2);
        camera.lookAt(0, 0, 1.5);

        renderer = new THREE.WebGLRenderer({ antialias: true, alpha: false });
        renderer.setSize(width, height);
        renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
        renderer.setClearColor(0x020617, 1);

        container.appendChild(renderer.domElement);

        const hemiLight = new THREE.HemisphereLight(0x38bdf8, 0x0f172a, 0.95);
        scene.add(hemiLight);

        ambientGlowLight = new THREE.PointLight(0x06b6d4, 1.6, 55);
        ambientGlowLight.position.set(0, 9, 2);
        scene.add(ambientGlowLight);

        const gridHelper = new THREE.GridHelper(90, 45, 0x0e7490, 0x0f172a);
        gridHelper.position.set(0, -0.08, -15);
        scene.add(gridHelper);

        const deckGeo = new THREE.PlaneGeometry(TRACK_WIDTH, 60);
        const deckMat = new THREE.MeshStandardMaterial({
          color: 0x090f1e,
          roughness: 0.45,
          metalness: 0.65,
        });
        const deckMesh = new THREE.Mesh(deckGeo, deckMat);
        deckMesh.rotation.x = -Math.PI / 2;
        deckMesh.position.set(0, 0, -18);
        scene.add(deckMesh);

        for (let l = 0; l < 4; l++) {
          const tintGeo = new THREE.PlaneGeometry(LANE_WIDTH_3D * 0.94, 58);
          const tintMat = new THREE.MeshBasicMaterial({
            color: LANE_COLORS_HEX[l],
            transparent: true,
            opacity: 0.045,
          });
          const tintMesh = new THREE.Mesh(tintGeo, tintMat);
          tintMesh.rotation.x = -Math.PI / 2;
          tintMesh.position.set(LANE_X_3D[l], 0.005, -18);
          scene.add(tintMesh);
        }

        for (let d = 0; d <= 4; d++) {
          const xPos = -TRACK_WIDTH / 2 + d * LANE_WIDTH_3D;
          const isOuter = d === 0 || d === 4;
          const railGeo = new THREE.BoxGeometry(isOuter ? 0.14 : 0.04, isOuter ? 0.16 : 0.04, 58);
          const railMat = new THREE.MeshBasicMaterial({
            color: isOuter ? 0x06b6d4 : 0x1e293b,
            transparent: true,
            opacity: isOuter ? 0.85 : 0.6,
          });
          const railMesh = new THREE.Mesh(railGeo, railMat);
          railMesh.position.set(xPos, 0.03, -18);
          scene.add(railMesh);
        }

        for (let g = 0; g < 6; g++) {
          const gateZ = SPAWN_Z + g * 8.5;
          const gateGeo = new THREE.TorusGeometry(5.35, 0.055, 8, 36, Math.PI);
          const gateMat = new THREE.MeshBasicMaterial({
            color: 0x06b6d4,
            transparent: true,
            opacity: 0.32,
          });
          const gateMesh = new THREE.Mesh(gateGeo, gateMat);
          gateMesh.position.set(0, 0, gateZ);
          scene.add(gateMesh);
          archGates.push(gateMesh);
        }

        for (let i = 0; i < 14; i++) {
          const zPos = -38 + i * 3.2;
          [-1, 1].forEach((side) => {
            const barGeo = new THREE.BoxGeometry(0.35, 1.0, 0.35);
            const barMat = new THREE.MeshBasicMaterial({
              color: side === -1 ? 0x06b6d4 : 0xec4899,
              transparent: true,
              opacity: 0.45,
            });
            const bar = new THREE.Mesh(barGeo, barMat);
            bar.position.set(side * (TRACK_WIDTH / 2 + 1.35), 0.5, zPos);
            scene.add(bar);
            equalizerBars.push({ mesh: bar, idx: i, side });
          });
        }

        for (let p = 0; p < 6; p++) {
          const polyGeo = new THREE.OctahedronGeometry(1.4, 0);
          const polyMat = new THREE.MeshBasicMaterial({
            color: p % 2 === 0 ? 0x06b6d4 : 0xa855f7,
            wireframe: true,
            transparent: true,
            opacity: 0.25,
          });
          const poly = new THREE.Mesh(polyGeo, polyMat);
          const side = p % 2 === 0 ? -1 : 1;
          poly.position.set(side * (TRACK_WIDTH / 2 + 4.8), 2.5 + (p % 3) * 1.5, -34 + p * 7);
          scene.add(poly);
          bgPolyhedrons.push(poly);
        }

        for (let w = 0; w < 24; w++) {
          const streakGeo = new THREE.BoxGeometry(0.05, 0.05, 2.4);
          const streakMat = new THREE.MeshBasicMaterial({
            color: w % 2 === 0 ? 0x38bdf8 : 0xf472b6,
            transparent: true,
            opacity: 0.35,
          });
          const streak = new THREE.Mesh(streakGeo, streakMat);
          const side = w % 2 === 0 ? -1 : 1;
          streak.position.set(
            side * (TRACK_WIDTH / 2 + 1.8 + Math.random() * 5.5),
            0.5 + Math.random() * 6,
            SPAWN_Z + Math.random() * 55
          );
          scene.add(streak);
          warpStreaks.push(streak);
        }

        for (let l = 0; l < 4; l++) {
          const hexColor = LANE_COLORS_HEX[l];

          const recGeo = new THREE.BoxGeometry(LANE_WIDTH_3D, 0.14, 0.64);
          const recEdges = new THREE.EdgesGeometry(recGeo);
          const recLine = new THREE.LineSegments(
            recEdges,
            new THREE.LineBasicMaterial({ color: hexColor })
          );
          recLine.position.set(LANE_X_3D[l], 0.08, HIT_Z);
          scene.add(recLine);
          receptorMeshes.push(recLine);

          const padGeo = new THREE.PlaneGeometry(LANE_WIDTH_3D, 0.6);
          const padMat = new THREE.MeshBasicMaterial({
            color: hexColor,
            transparent: true,
            opacity: 0.16,
          });
          const padMesh = new THREE.Mesh(padGeo, padMat);
          padMesh.rotation.x = -Math.PI / 2;
          padMesh.position.set(LANE_X_3D[l], 0.02, HIT_Z);
          scene.add(padMesh);
          receptorGlowMeshes.push(padMesh);

          const beamLen = 14.0;
          const beamGeo = new THREE.PlaneGeometry(LANE_WIDTH_3D, beamLen);
          const beamMat = new THREE.MeshBasicMaterial({
            color: hexColor,
            transparent: true,
            opacity: 0.0,
            side: THREE.DoubleSide,
          });
          const beamMesh = new THREE.Mesh(beamGeo, beamMat);
          beamMesh.rotation.x = -Math.PI / 2;
          beamMesh.position.set(LANE_X_3D[l], 0.015, HIT_Z - beamLen / 2);
          scene.add(beamMesh);
          laneBeamMeshes.push(beamMesh);
        }

        window.addEventListener("resize", resizeCanvas);
      }

      function resizeCanvas() {
        if (!renderer || !camera) return;
        const container = document.getElementById("three-container");
        if (!container) return;
        const width = container.clientWidth || 480;
        const height = container.clientHeight || 640;
        camera.aspect = width / height;
        camera.updateProjectionMatrix();
        renderer.setSize(width, height);
      }

      function spawnHitParticles(lane, colorHex, count = 14) {
        if (!scene) return;
        for (let i = 0; i < count; i++) {
          const pGeo = new THREE.BoxGeometry(0.16, 0.16, 0.16);
          const pMat = new THREE.MeshBasicMaterial({
            color: colorHex,
            transparent: true,
            opacity: 1,
          });
          const pMesh = new THREE.Mesh(pGeo, pMat);
          pMesh.position.set(
            LANE_X_3D[lane] + (Math.random() - 0.5) * (LANE_WIDTH_3D * 0.7),
            0.25,
            HIT_Z + (Math.random() - 0.5) * 0.3
          );
          scene.add(pMesh);
          particles3D.push({
            mesh: pMesh,
            vx: (Math.random() - 0.5) * 7.5,
            vy: 3.5 + Math.random() * 6.5,
            vz: (Math.random() - 0.5) * 6.5,
            life: 1.0,
          });
        }

        const ringGeo = new THREE.RingGeometry(0.25, 0.45, 24);
        const ringMat = new THREE.MeshBasicMaterial({
          color: colorHex,
          side: THREE.DoubleSide,
          transparent: true,
          opacity: 0.85,
        });
        const ringMesh = new THREE.Mesh(ringGeo, ringMat);
        ringMesh.rotation.x = -Math.PI / 2;
        ringMesh.position.set(LANE_X_3D[lane], 0.04, HIT_Z);
        scene.add(ringMesh);
        shockwaves3D.push({ mesh: ringMesh, scale: 1.0, life: 1.0 });
      }

      function clearNoteMeshes() {
        notes.forEach((n) => {
          if (n.mesh && scene) scene.remove(n.mesh);
          if (n.holdMesh && scene) scene.remove(n.holdMesh);
          n.mesh = null;
          n.holdMesh = null;
        });
      }

      // ==========================================
      // 5. BEATMAP GENERATOR
      // ==========================================
      function generateBeatmap(song, diff) {
        const cfg = DIFFICULTY_SETTINGS[diff];
        const beatSec = 60 / song.bpm;
        const stepSec = beatSec * cfg.stepBeats;
        const generated = [];

        const startOffset = 2.2;
        const finaleStart = song.durationSec - beatSec * 5.2;
        const laneBusyUntil = [0, 0, 0, 0];

        let t = startOffset;
        let lastLane = -1;

        while (t < finaleStart - beatSec * 1.2) {
          if (diff === "EXPERT" && Math.random() < cfg.techPatternChance && t < finaleStart - beatSec * 3.5) {
            const holdLane = Math.floor(Math.random() * 4);
            const holdBeats = Math.random() < 0.5 ? 1.5 : 2.0;
            const holdDur = beatSec * holdBeats;

            if (t >= laneBusyUntil[holdLane]) {
              generated.push({
                lane: holdLane,
                time: t,
                duration: holdDur,
                isHold: true,
                hit: false,
                holding: false,
                completed: false,
                missed: false,
                lastHoldTickTime: t,
                mesh: null,
                holdMesh: null,
              });
              laneBusyUntil[holdLane] = t + holdDur + stepSec;

              const skipCandidates = [0, 1, 2, 3].filter(
                (l) => l !== holdLane && Math.abs(l - holdLane) >= 1 && t + beatSec * 0.5 >= laneBusyUntil[l]
              );
              if (skipCandidates.length > 0) {
                const subStep = beatSec * 0.5;
                let subT = t + subStep;
                let toggle = 0;
                while (subT < t + holdDur - 0.05) {
                  const tapLane = skipCandidates[toggle % skipCandidates.length];
                  if (subT >= laneBusyUntil[tapLane]) {
                    generated.push({
                      lane: tapLane,
                      time: subT,
                      duration: 0,
                      isHold: false,
                      hit: false,
                      holding: false,
                      completed: false,
                      missed: false,
                      mesh: null,
                      holdMesh: null,
                    });
                    laneBusyUntil[tapLane] = subT + stepSec * 0.8;
                  }
                  subT += subStep;
                  toggle++;
                }
              }
              t += holdDur + stepSec;
              continue;
            }
          }

          if (Math.random() < cfg.noteProb) {
            const available = [0, 1, 2, 3].filter((l) => t >= laneBusyUntil[l]);
            if (available.length > 0) {
              let candidates = available.filter((l) => l !== lastLane);
              if (candidates.length === 0) candidates = available;
              const lane = candidates[Math.floor(Math.random() * candidates.length)];
              lastLane = lane;

              const makeHold = Math.random() < cfg.holdChance && t < finaleStart - beatSec * 2.5;
              const holdDur = makeHold ? beatSec * (Math.random() < 0.5 ? 1.5 : 2.0) : 0;

              generated.push({
                lane,
                time: t,
                duration: holdDur,
                isHold: makeHold,
                hit: false,
                holding: false,
                completed: false,
                missed: false,
                lastHoldTickTime: t,
                mesh: null,
                holdMesh: null,
              });

              laneBusyUntil[lane] = t + holdDur + stepSec * 0.9;

              if (!makeHold && Math.random() < cfg.doubleProb) {
                const secondCandidates = available.filter((l) => l !== lane && t >= laneBusyUntil[l]);
                if (secondCandidates.length > 0) {
                  const lane2 = secondCandidates[Math.floor(Math.random() * secondCandidates.length)];
                  generated.push({
                    lane: lane2,
                    time: t,
                    duration: 0,
                    isHold: false,
                    hit: false,
                    holding: false,
                    completed: false,
                    missed: false,
                    mesh: null,
                    holdMesh: null,
                  });
                  laneBusyUntil[lane2] = t + stepSec * 0.9;
                }
              }
            }
          }

          t += stepSec;
        }

        const finaleDur = beatSec * 4.5;
        const finaleLanes = diff === "VERY EASY" ? [1] : [0, 3];
        finaleLanes.forEach((fLane) => {
          const safeStart = Math.max(finaleStart, laneBusyUntil[fLane] + stepSec * 0.5);
          generated.push({
            lane: fLane,
            time: safeStart,
            duration: finaleDur,
            isHold: true,
            hit: false,
            holding: false,
            completed: false,
            missed: false,
            lastHoldTickTime: safeStart,
            mesh: null,
            holdMesh: null,
          });
        });

        generated.sort((a, b) => a.time - b.time);
        return generated;
      }

      // ==========================================
      // 6. MENU UI & DIFFICULTY LOCKING
      // ==========================================
      function renderSongList() {
        const listEl = document.getElementById("song-list");
        if (!listEl) return;
        listEl.innerHTML = "";

        SONGS.forEach((song) => {
          const isSelected = song.id === selectedSong.id;
          const hasS = hasAnySRankForSong(song.id);
          const card = document.createElement("button");
          card.type = "button";
          card.onclick = () => selectSong(song.id);
          card.className = `w-full text-left p-3 rounded-xl border transition flex items-center justify-between ${
            isSelected
              ? "bg-slate-800/95 border-cyan-400 shadow-[0_0_16px_rgba(6,182,212,0.28)]"
              : "bg-slate-900/75 border-slate-800 hover:border-slate-700"
          }`;

          const mins = Math.floor(song.durationSec / 60);
          const secs = String(song.durationSec % 60).padStart(2, "0");

          card.innerHTML = `
            <div class="flex items-center gap-3 min-w-0">
              <div class="w-2.5 h-10 rounded-full shrink-0" style="background:${song.accentColor}; box-shadow:0 0 10px ${song.accentColor}"></div>
              <div class="truncate">
                <div class="flex items-center gap-2">
                  <span class="font-orbitron text-xs sm:text-sm font-black text-white truncate">${song.title}</span>
                  ${
                    hasS
                      ? '<span class="px-1.5 py-0.2 rounded bg-amber-400/20 border border-amber-400/60 text-amber-300 font-orbitron text-[10px] font-black">★ S</span>'
                      : ""
                  }
                </div>
                <div class="text-[11px] text-slate-400 truncate">${song.subtitle} · ${song.bpm} BPM · ${mins}:${secs}</div>
              </div>
            </div>
            <div class="shrink-0 ml-2 text-right">
              <span class="text-[9px] font-orbitron font-bold px-2 py-0.5 rounded bg-slate-950 text-slate-300 border border-slate-700">
                MIN ${song.baseDiff}
              </span>
            </div>
          `;
          listEl.appendChild(card);
        });

        updateSRankBadgesUI();
      }

      function selectSong(songId) {
        const found = SONGS.find((s) => s.id === songId);
        if (!found) return;
        selectedSong = found;

        const minIdx = DIFFICULTY_ORDER.indexOf(selectedSong.baseDiff);
        const curIdx = DIFFICULTY_ORDER.indexOf(selectedDifficulty);
        if (curIdx < minIdx) {
          selectedDifficulty = selectedSong.baseDiff;
        }

        renderSongList();
        updateDifficultyButtonsUI();
        updatePreviewCard();
      }

      function selectDifficulty(diff) {
        const minIdx = DIFFICULTY_ORDER.indexOf(selectedSong.baseDiff);
        const targetIdx = DIFFICULTY_ORDER.indexOf(diff);
        if (targetIdx < minIdx) return;

        selectedDifficulty = diff;
        updateDifficultyButtonsUI();
        updatePreviewCard();
      }

      function updateDifficultyButtonsUI() {
        const minIdx = DIFFICULTY_ORDER.indexOf(selectedSong.baseDiff);
        document.querySelectorAll(".diff-btn").forEach((btn) => {
          const diff = btn.getAttribute("data-diff");
          const idx = DIFFICULTY_ORDER.indexOf(diff);
          const isLocked = idx < minIdx;
          const isSelected = diff === selectedDifficulty;
          const cfg = DIFFICULTY_SETTINGS[diff];

          if (isLocked) {
            btn.disabled = true;
            btn.className =
              "diff-btn py-2 px-1 rounded-xl border border-slate-800 bg-slate-950/60 text-slate-600 text-[10px] sm:text-xs font-orbitron font-extrabold opacity-35 cursor-not-allowed";
          } else if (isSelected) {
            btn.disabled = false;
            btn.className =
              "diff-btn py-2 px-1 rounded-xl border-2 text-white text-[10px] sm:text-xs font-orbitron font-black scale-[1.03] transition";
            btn.style.borderColor = cfg.color;
            btn.style.backgroundColor = cfg.badgeBg;
            btn.style.boxShadow = `0 0 14px ${cfg.badgeBg}`;
          } else {
            btn.disabled = false;
            btn.className =
              "diff-btn py-2 px-1 rounded-xl border border-slate-700 bg-slate-900/90 text-slate-300 hover:border-slate-500 text-[10px] sm:text-xs font-orbitron font-extrabold transition";
            btn.style.borderColor = "";
            btn.style.backgroundColor = "";
            btn.style.boxShadow = "";
          }
        });
      }

      function updatePreviewCard() {
        const titleEl = document.getElementById("preview-title");
        const subEl = document.getElementById("preview-subtitle");
        const minEl = document.getElementById("preview-min-diff");
        const durEl = document.getElementById("preview-duration");
        const estEl = document.getElementById("diff-note-estimate");

        if (titleEl) titleEl.textContent = selectedSong.title;
        if (subEl) subEl.textContent = `${selectedSong.subtitle} · ${selectedSong.bpm} BPM`;
        if (minEl) minEl.textContent = `MIN: ${selectedSong.baseDiff}`;

        const mins = Math.floor(selectedSong.durationSec / 60);
        const secs = String(selectedSong.durationSec % 60).padStart(2, "0");
        if (durEl) durEl.textContent = `${String(mins).padStart(2, "0")}:${secs}`;

        const sampleNotes = generateBeatmap(selectedSong, selectedDifficulty);
        if (estEl) estEl.textContent = `EST. NOTES: ~${sampleNotes.length}`;
      }

      // ==========================================
      // 7. JUDGMENT, COMBO FEVER & INPUT HANDLING
      // ==========================================
      function showJudgmentPopup(label, colorCss) {
        const el = document.getElementById("judgment-overlay");
        if (!el) return;
        el.textContent = label;
        el.style.color = colorCss;
        el.style.textShadow = `0 0 14px ${colorCss}`;
        el.classList.remove("judgment-anim");
        void el.offsetWidth;
        el.classList.add("judgment-anim");
      }

      function triggerComboMilestone(text, colorCss) {
        const overlay = document.getElementById("milestone-overlay");
        const textEl = document.getElementById("milestone-text");
        if (!overlay || !textEl) return;
        textEl.textContent = text;
        textEl.style.borderColor = colorCss;
        textEl.style.color = colorCss;
        overlay.classList.remove("hidden", "milestone-anim");
        void overlay.offsetWidth;
        overlay.classList.add("milestone-anim");
      }

      function triggerComboBreakEffect() {
        const comboOverlay = document.getElementById("combo-overlay");
        if (comboOverlay) {
          comboOverlay.classList.remove("break-anim");
          void comboOverlay.offsetWidth;
          comboOverlay.classList.add("break-anim");
        }
        playBreakSound();
      }

      function updateComboFeverUI() {
        const comboOverlay = document.getElementById("combo-overlay");
        const comboCountEl = document.getElementById("combo-count");
        const tierBadgeEl = document.getElementById("combo-tier-badge");
        const feverGlowEl = document.getElementById("fever-border-glow");

        if (!comboOverlay || !comboCountEl) return;

        if (combo <= 0) {
          comboOverlay.style.opacity = "0";
          if (tierBadgeEl) tierBadgeEl.classList.add("hidden");
          if (feverGlowEl) feverGlowEl.style.opacity = "0";
          lastComboTier = 0;
          return;
        }

        comboOverlay.style.opacity = "1";
        comboCountEl.textContent = combo;
        comboCountEl.classList.remove("combo-pop");
        void comboCountEl.offsetWidth;
        comboCountEl.classList.add("combo-pop");

        let tier = 0;
        if (combo >= 200) tier = 4;
        else if (combo >= 150) tier = 3;
        else if (combo >= 100) tier = 2;
        else if (combo >= 50) tier = 1;

        if (tier > lastComboTier) {
          const labels = ["", "50 COMBO · IGNITION!", "100 COMBO · HYPER FEVER!", "150 COMBO · SUPERNOVA!", "200+ COMBO · OVERDRIVE LEGEND!"];
          const colors = ["", "#38bdf8", "#f472b6", "#fbbf24", "#c084fc"];
          triggerComboMilestone(labels[tier], colors[tier]);
        }
        lastComboTier = tier;

        if (tierBadgeEl && feverGlowEl) {
          if (tier === 0) {
            tierBadgeEl.classList.add("hidden");
            feverGlowEl.style.opacity = "0";
          } else {
            const tierConfigs = [
              null,
              { text: "IGNITION x1.2", color: "#38bdf8", glow: "inset 0 0 28px rgba(56,189,248,0.28)" },
              { text: "HYPER FEVER x1.5", color: "#f472b6", glow: "inset 0 0 34px rgba(244,114,182,0.34)" },
              { text: "SUPERNOVA x1.8", color: "#fbbf24", glow: "inset 0 0 38px rgba(251,191,36,0.38)" },
              { text: "OVERDRIVE LEGEND x2.0", color: "#c084fc", glow: "inset 0 0 44px rgba(192,132,252,0.44)" },
            ];
            const tc = tierConfigs[tier];
            tierBadgeEl.classList.remove("hidden");
            tierBadgeEl.textContent = tc.text;
            tierBadgeEl.style.color = tc.color;
            tierBadgeEl.style.backgroundColor = "rgba(15, 23, 42, 0.85)";
            tierBadgeEl.style.border = `1px solid ${tc.color}`;
            feverGlowEl.style.boxShadow = tc.glow;
            feverGlowEl.style.opacity = "1";
          }
        }
      }

      function computeRank(acc) {
        if (acc >= 90) return "S";
        if (acc >= 80) return "A";
        if (acc >= 70) return "B";
        if (acc >= 60) return "C";
        if (acc >= 50) return "D";
        return "F";
      }

      function updateHUD() {
        const scoreEl = document.getElementById("hud-score");
        const accEl = document.getElementById("hud-accuracy");
        const rankEl = document.getElementById("hud-rank");

        if (scoreEl) scoreEl.textContent = String(Math.floor(score)).padStart(6, "0");
        const acc = totalJudged === 0 ? 100 : (weightedAccuracySum / totalJudged) * 100;
        if (accEl) accEl.textContent = `${acc.toFixed(1)}%`;
        if (rankEl) rankEl.textContent = computeRank(acc);
      }

      function applyJudgment(type, lane, isHoldTick = false) {
        if (type === "MISS") {
          if (combo > 0) triggerComboBreakEffect();
          combo = 0;
          stats.miss++;
          totalJudged++;
          showJudgmentPopup("MISS", "#fb7185");
          updateComboFeverUI();
          updateHUD();
          return;
        }

        const multiplier = 1 + Math.min(combo, 200) * 0.005;

        if (isHoldTick) {
          combo++;
          if (combo > maxCombo) maxCombo = combo;
          score += 180 * multiplier;
          playHitTone(lane, true);
          spawnHitParticles(lane, LANE_COLORS_HEX[lane], 6);
          updateComboFeverUI();
          updateHUD();
          return;
        }

        combo++;
        if (combo > maxCombo) maxCombo = combo;
        totalJudged++;

        if (type === "PERFECT") {
          stats.perfect++;
          weightedAccuracySum += 1.0;
          score += 1000 * multiplier;
          showJudgmentPopup("PERFECT", "#22d3ee");
          spawnHitParticles(lane, LANE_COLORS_HEX[lane], 16);
        } else if (type === "GREAT") {
          stats.great++;
          weightedAccuracySum += 0.8;
          score += 700 * multiplier;
          showJudgmentPopup("GREAT", "#34d399");
          spawnHitParticles(lane, LANE_COLORS_HEX[lane], 11);
        } else if (type === "GOOD") {
          stats.good++;
          weightedAccuracySum += 0.5;
          score += 400 * multiplier;
          showJudgmentPopup("GOOD", "#fbbf24");
          spawnHitParticles(lane, LANE_COLORS_HEX[lane], 7);
        }

        playHitTone(lane, false);
        updateComboFeverUI();
        updateHUD();
      }

      function handleLanePress(lane) {
        if (lanePressed[lane]) return;
        lanePressed[lane] = true;

        const btn = document.getElementById(`btn-${lane}`);
        if (btn) btn.classList.add("active");

        if (!isPlaying) return;
        if (activeHoldNotes[lane]) return;

        const nowSec = (performance.now() - gameStartTime) / 1000;
        const hitWindow = 0.21;

        let targetNote = null;
        let minDiff = Infinity;

        for (let i = 0; i < notes.length; i++) {
          const n = notes[i];
          if (n.lane !== lane || n.hit || n.missed) continue;
          const diff = Math.abs(n.time - nowSec);
          const effectiveWindow = n.isHold ? hitWindow * 1.18 : hitWindow;
          if (diff <= effectiveWindow && diff < minDiff) {
            minDiff = diff;
            targetNote = n;
          }
        }

        if (!targetNote) {
          if (combo > 0) {
            triggerComboBreakEffect();
            combo = 0;
            updateComboFeverUI();
          }
          showJudgmentPopup("EMPTY", "#94a3b8");
          return;
        }

        targetNote.hit = true;
        let judgment = "GOOD";
        if (minDiff <= 0.065) judgment = "PERFECT";
        else if (minDiff <= 0.13) judgment = "GREAT";

        if (targetNote.isHold) {
          targetNote.holding = true;
          targetNote.lastHoldTickTime = nowSec;
          activeHoldNotes[lane] = targetNote;
        }
        if (targetNote.mesh && scene) {
          scene.remove(targetNote.mesh);
          targetNote.mesh = null;
        }

        applyJudgment(judgment, lane, false);
      }

      function handleLaneRelease(lane) {
        if (!lanePressed[lane]) return;
        lanePressed[lane] = false;

        const btn = document.getElementById(`btn-${lane}`);
        if (btn) btn.classList.remove("active");

        if (!isPlaying) return;

        const holdNote = activeHoldNotes[lane];
        if (holdNote) {
          const nowSec = (performance.now() - gameStartTime) / 1000;
          const endTime = holdNote.time + holdNote.duration;

          if (nowSec >= endTime - 0.18) {
            holdNote.completed = true;
            holdNote.holding = false;
            spawnHitParticles(lane, LANE_COLORS_HEX[lane], 14);
          } else {
            holdNote.missed = true;
            holdNote.holding = false;
            applyJudgment("MISS", lane, false);
          }

          if (holdNote.mesh && scene) {
            scene.remove(holdNote.mesh);
            holdNote.mesh = null;
          }
          if (holdNote.holdMesh && scene) {
            scene.remove(holdNote.holdMesh);
            holdNote.holdMesh = null;
          }
          activeHoldNotes[lane] = null;
        }
      }

      function bindLaneControls() {
        // Ensure Streamlit iframe captures keyboard focus immediately on interaction
        window.addEventListener("pointerdown", () => {
          window.focus();
        });

        window.addEventListener("keydown", (e) => {
          if (e.repeat) return;
          if (Object.prototype.hasOwnProperty.call(KEY_MAP, e.code)) {
            e.preventDefault();
            handleLanePress(KEY_MAP[e.code]);
          }
        });

        window.addEventListener("keyup", (e) => {
          if (Object.prototype.hasOwnProperty.call(KEY_MAP, e.code)) {
            e.preventDefault();
            handleLaneRelease(KEY_MAP[e.code]);
          }
        });

        for (let l = 0; l < 4; l++) {
          const btn = document.getElementById(`btn-${l}`);
          if (!btn) continue;

          btn.addEventListener("pointerdown", (e) => {
            e.preventDefault();
            window.focus();
            if (btn.setPointerCapture) {
              try {
                btn.setPointerCapture(e.pointerId);
              } catch (err) {}
            }
            handleLanePress(l);
          });

          const releaseHandler = (e) => {
            e.preventDefault();
            handleLaneRelease(l);
          };

          btn.addEventListener("pointerup", releaseHandler);
          btn.addEventListener("pointercancel", releaseHandler);
        }
      }

      // ==========================================
      // 8. MAIN 3D RENDER & GAME LOOP
      // ==========================================
      function gameLoop() {
        requestAnimationFrame(gameLoop);
        if (!renderer || !scene || !camera) return;

        const nowMs = performance.now();
        const elapsedSec = isPlaying ? (nowMs - gameStartTime) / 1000 : nowMs / 1000;
        const beatSec = 60 / selectedSong.bpm;
        const beatPhase = (elapsedSec % beatSec) / beatSec;
        const beatPulse = Math.pow(1 - beatPhase, 2.2);

        const targetFov = 58 - beatPulse * (combo >= 100 ? 1.35 : 0.65);
        camera.fov += (targetFov - camera.fov) * 0.25;
        camera.updateProjectionMatrix();

        const feverHex =
          combo >= 200
            ? 0xc084fc
            : combo >= 150
            ? 0xfbbf24
            : combo >= 100
            ? 0xf472b6
            : combo >= 50
            ? 0x38bdf8
            : 0x06b6d4;

        if (ambientGlowLight) {
          ambientGlowLight.color.setHex(feverHex);
          ambientGlowLight.intensity = 1.4 + beatPulse * 0.8 + Math.min(combo, 200) * 0.004;
        }

        archGates.forEach((gate) => {
          gate.position.z += (isPlaying ? 0.35 : 0.12) * (1 + Math.min(combo, 150) * 0.003);
          if (gate.position.z > HIT_Z + 1) {
            gate.position.z = SPAWN_Z;
          }
          gate.material.color.setHex(feverHex);
          gate.material.opacity = 0.16 + beatPulse * 0.14;
        });

        equalizerBars.forEach((item) => {
          const wave = Math.sin(elapsedSec * 9 + item.idx * 0.65) * 0.5 + 0.5;
          const targetH = 0.4 + wave * (1.2 + beatPulse * 1.4);
          item.mesh.scale.y = targetH;
          item.mesh.position.y = targetH / 2;
        });

        bgPolyhedrons.forEach((poly) => {
          poly.rotation.x += 0.012;
          poly.rotation.y += 0.016;
          const s = 1 + beatPulse * 0.22;
          poly.scale.set(s, s, s);
        });

        warpStreaks.forEach((streak) => {
          const speedBoost = 0.45 + Math.min(combo, 200) * 0.004;
          streak.position.z += speedBoost;
          if (streak.position.z > 14) {
            streak.position.z = SPAWN_Z;
          }
        });

        for (let l = 0; l < 4; l++) {
          const pressed = lanePressed[l] || Boolean(activeHoldNotes[l]);
          const rec = receptorMeshes[l];
          const pad = receptorGlowMeshes[l];
          const beam = laneBeamMeshes[l];

          if (rec) {
            const targetScale = pressed ? 1.08 : 1.0 + beatPulse * 0.03;
            rec.scale.set(targetScale, pressed ? 1.4 : 1.0, targetScale);
          }
          if (pad) {
            pad.material.opacity = pressed ? 0.62 : 0.14 + beatPulse * 0.06;
          }
          if (beam) {
            beam.material.opacity = pressed ? 0.24 : Math.max(0, beam.material.opacity - 0.04);
          }
        }

        for (let i = particles3D.length - 1; i >= 0; i--) {
          const p = particles3D[i];
          p.life -= 0.042;
          if (p.life <= 0) {
            scene.remove(p.mesh);
            particles3D.splice(i, 1);
            continue;
          }
          p.vy -= 0.28;
          p.mesh.position.x += p.vx * 0.016;
          p.mesh.position.y = Math.max(0.05, p.mesh.position.y + p.vy * 0.016);
          p.mesh.position.z += p.vz * 0.016;
          p.mesh.rotation.x += 0.15;
          p.mesh.rotation.y += 0.15;
          p.mesh.scale.setScalar(p.life);
          p.mesh.material.opacity = p.life;
        }

        for (let i = shockwaves3D.length - 1; i >= 0; i--) {
          const sw = shockwaves3D[i];
          sw.life -= 0.055;
          if (sw.life <= 0) {
            scene.remove(sw.mesh);
            shockwaves3D.splice(i, 1);
            continue;
          }
          sw.scale += 0.16;
          sw.mesh.scale.set(sw.scale, sw.scale, 1);
          sw.mesh.material.opacity = sw.life * 0.75;
        }

        if (isPlaying) {
          const cfg = DIFFICULTY_SETTINGS[selectedDifficulty];
          const noteSpeed = cfg.speed;

          const progressPct = Math.min(100, Math.max(0, (elapsedSec / songDuration) * 100));
          const progBar = document.getElementById("song-progress-bar");
          if (progBar) progBar.style.width = `${progressPct}%`;

          for (let l = 0; l < 4; l++) {
            const hNote = activeHoldNotes[l];
            if (!hNote) continue;

            const endTime = hNote.time + hNote.duration;
            if (elapsedSec >= endTime) {
              hNote.completed = true;
              hNote.holding = false;
              spawnHitParticles(l, LANE_COLORS_HEX[l], 16);
              if (hNote.mesh) {
                scene.remove(hNote.mesh);
                hNote.mesh = null;
              }
              if (hNote.holdMesh) {
                scene.remove(hNote.holdMesh);
                hNote.holdMesh = null;
              }
              activeHoldNotes[l] = null;
            } else if (elapsedSec - hNote.lastHoldTickTime >= 0.3) {
              hNote.lastHoldTickTime = elapsedSec;
              applyJudgment("PERFECT", l, true);
            }
          }

          // Spawn, Position & Despawn Notes
          for (let i = 0; i < notes.length; i++) {
            const n = notes[i];
            if (n.completed || (n.hit && !n.isHold) || (n.missed && !n.isHold)) continue;

            const timeUntilHit = n.time - elapsedSec;
            const zHead = HIT_Z - timeUntilHit * noteSpeed;
            const zTail = n.isHold ? HIT_Z - (n.time + n.duration - elapsedSec) * noteSpeed : zHead;

            if (!n.hit && !n.missed && elapsedSec - n.time > 0.21) {
              n.missed = true;
              applyJudgment("MISS", n.lane, false);
              if (!n.isHold && n.mesh) {
                scene.remove(n.mesh);
                n.mesh = null;
              }
            }

            if (zHead < SPAWN_Z - 4) continue;

            if (zTail > DESPAWN_Z) {
              if (n.mesh) {
                scene.remove(n.mesh);
                n.mesh = null;
              }
              if (n.holdMesh) {
                scene.remove(n.holdMesh);
                n.holdMesh = null;
              }
              continue;
            }

            const noteColorHex = n.missed ? 0x475569 : LANE_COLORS_HEX[n.lane];

            if (!n.mesh && !n.hit && !n.holding) {
              const headGeo = new THREE.BoxGeometry(LANE_WIDTH_3D, 0.22, 0.42);
              const headMat = new THREE.MeshStandardMaterial({
                color: noteColorHex,
                emissive: noteColorHex,
                emissiveIntensity: n.missed ? 0.1 : 0.65,
                roughness: 0.22,
                metalness: 0.35,
              });
              const headMesh = new THREE.Mesh(headGeo, headMat);

              const edgeGeo = new THREE.EdgesGeometry(headGeo);
              const edgeLine = new THREE.LineSegments(
                edgeGeo,
                new THREE.LineBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.75 })
              );
              headMesh.add(edgeLine);

              scene.add(headMesh);
              n.mesh = headMesh;
            }

            if (n.mesh) {
              n.mesh.position.set(LANE_X_3D[n.lane], 0.14, zHead);
            }

            if (n.isHold) {
              const effectiveHeadZ = n.holding ? HIT_Z : zHead;
              const clampedTailZ = Math.max(SPAWN_Z - 4, zTail);
              const ribbonLen = Math.max(0.1, effectiveHeadZ - clampedTailZ);

              if (!n.holdMesh && ribbonLen > 0.1) {
                const holdGeo = new THREE.BoxGeometry(LANE_WIDTH_3D * 0.96, 0.11, 1.0);
                const holdMat = new THREE.MeshBasicMaterial({
                  color: noteColorHex,
                  transparent: true,
                  opacity: 0.68,
                });
                const holdMesh = new THREE.Mesh(holdGeo, holdMat);
                scene.add(holdMesh);
                n.holdMesh = holdMesh;
              }

              if (n.holdMesh) {
                n.holdMesh.material.color.setHex(noteColorHex);
                const pulseWidth = n.holding ? 1.0 + Math.sin(elapsedSec * 28) * 0.08 : 1.0;
                n.holdMesh.scale.set(pulseWidth, 1.0, ribbonLen);
                n.holdMesh.position.set(LANE_X_3D[n.lane], 0.08, effectiveHeadZ - ribbonLen / 2);
                n.holdMesh.material.opacity = n.holding ? 0.88 : n.missed ? 0.28 : 0.65;
              }
            }
          }

          if (elapsedSec >= songDuration) {
            showFinalResultModal();
          }
        }

        renderer.render(scene, camera);
      }

      // ==========================================
      // 9. GAME LIFECYCLE (START / QUIT / RESULTS)
      // ==========================================
      function startGame() {
        window.focus();
        initAudio();

        const minIdx = DIFFICULTY_ORDER.indexOf(selectedSong.baseDiff);
        if (DIFFICULTY_ORDER.indexOf(selectedDifficulty) < minIdx) {
          selectedDifficulty = selectedSong.baseDiff;
        }

        clearNoteMeshes();
        notes = generateBeatmap(selectedSong, selectedDifficulty);
        songDuration = selectedSong.durationSec;

        score = 0;
        combo = 0;
        maxCombo = 0;
        totalJudged = 0;
        weightedAccuracySum = 0;
        stats = { perfect: 0, great: 0, good: 0, miss: 0 };
        activeHoldNotes = [null, null, null, null];
        lastComboTier = 0;

        const titleEl = document.getElementById("hud-song-title");
        const diffEl = document.getElementById("hud-diff-badge");
        const bpmEl = document.getElementById("hud-bpm");
        const cfg = DIFFICULTY_SETTINGS[selectedDifficulty];

        if (titleEl) titleEl.textContent = selectedSong.title;
        if (diffEl) {
          diffEl.textContent = selectedDifficulty;
          diffEl.style.color = cfg.color;
          diffEl.style.borderColor = cfg.color;
          diffEl.style.backgroundColor = cfg.badgeBg;
        }
        if (bpmEl) bpmEl.textContent = `${selectedSong.bpm} BPM`;

        updateComboFeverUI();
        updateHUD();

        const startScreen = document.getElementById("start-screen");
        const resultModal = document.getElementById("result-modal");
        if (startScreen) startScreen.classList.add("hidden");
        if (resultModal) resultModal.classList.add("hidden");

        resizeCanvas();
        gameStartTime = performance.now();
        isPlaying = true;
        startBackgroundSynth();
      }

      function quitToMenu() {
        isPlaying = false;
        stopBackgroundSynth();
        clearNoteMeshes();
        activeHoldNotes = [null, null, null, null];

        const startScreen = document.getElementById("start-screen");
        const resultModal = document.getElementById("result-modal");
        if (resultModal) resultModal.classList.add("hidden");
        if (startScreen) startScreen.classList.remove("hidden");

        renderSongList();
        updateDifficultyButtonsUI();
        updatePreviewCard();
      }

      function showFinalResultModal() {
        isPlaying = false;
        stopBackgroundSynth();
        clearNoteMeshes();
        playEndingFanfare();

        const acc = totalJudged === 0 ? 100 : (weightedAccuracySum / totalJudged) * 100;
        const rank = computeRank(acc);

        if (rank === "S") {
          saveSRankRecord(selectedSong.id, selectedDifficulty);
        }

        const badgeEl = document.getElementById("result-badge");
        const titleEl = document.getElementById("result-song-title");
        const diffEl = document.getElementById("result-diff-label");
        const rankEl = document.getElementById("result-rank");
        const scoreEl = document.getElementById("result-score");
        const accEl = document.getElementById("result-acc");
        const comboEl = document.getElementById("result-max-combo");

        if (badgeEl) {
          badgeEl.textContent =
            maxCombo >= 200
              ? "OVERDRIVE LEGEND CLEAR!"
              : stats.miss === 0
              ? "FULL COMBO CLEAR!"
              : "STAGE CLEAR";
        }
        if (titleEl) titleEl.textContent = selectedSong.title;
        if (diffEl) diffEl.textContent = `${selectedDifficulty} · ${selectedSong.bpm} BPM`;
        if (rankEl) rankEl.textContent = rank;
        if (scoreEl) scoreEl.textContent = String(Math.floor(score)).padStart(6, "0");
        if (accEl) accEl.textContent = `${acc.toFixed(1)}%`;
        if (comboEl) comboEl.textContent = maxCombo;

        document.getElementById("stat-perfect").textContent = stats.perfect;
        document.getElementById("stat-great").textContent = stats.great;
        document.getElementById("stat-good").textContent = stats.good;
        document.getElementById("stat-miss").textContent = stats.miss;

        const resultModal = document.getElementById("result-modal");
        if (resultModal) resultModal.classList.remove("hidden");
      }

      // ==========================================
      // 10. INITIALIZATION ON WINDOW LOAD
      // ==========================================
      window.onload = function () {
        window.focus();
        initThreeScene();
        bindLaneControls();
        selectSong(SONGS[0].id);
        gameLoop();
      };
    </script>
  </body>
</html>
"""

# ==========================================
# 3. RENDER THE FULLSCREEN GAME IN STREAMLIT
# ==========================================
with st.expander("📋 전체 소스코드 보기 / 복사하기 (클릭)", expanded=False):
    st.code(open(__file__, encoding="utf-8").read(), language="python")

components.html(GAME_HTML, height=900, scrolling=False)
