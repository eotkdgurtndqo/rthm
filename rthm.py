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
          transform: translate(-50%, -26px
