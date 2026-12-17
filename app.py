import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Jogo da Cobrinha",
    page_icon="🐍",
    layout="centered",
)

st.markdown(
    """
    <style>
        .block-container {
            padding-top: 1.5rem;
            padding-bottom: 1rem;
            max-width: 720px;
        }
        #MainMenu, footer { visibility: hidden; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🐍 Jogo da Cobrinha")
st.caption("Mova o **mouse** (ou **toque na tela** no celular) para guiar a cobrinha até as frutas.")

# Opções de personalização no Streamlit
col1, col2 = st.columns(2)
with col1:
    cor_cobra = st.selectbox(
        "Cor da cobrinha",
        options=["Verde Clássico", "Azul Neon", "Roxo Galaxy", "Laranja Fogo", "Rosa Choque", "Dourado"],
        index=0,
    )
with col2:
    fundo_tema = st.selectbox(
        "Fundo do jogo",
        options=["Floresta Noturna", "Oceano Profundo", "Espaço Sideral", "Areia Clara"],
        index=0,
    )

CORES_MAP = {
    "Verde Clássico": {"head": "#4ade80", "body1": "#22c55e", "body2": "#16a34a"},
    "Azul Neon": {"head": "#60a5fa", "body1": "#3b82f6", "body2": "#2563eb"},
    "Roxo Galaxy": {"head": "#c084fc", "body1": "#a855f7", "body2": "#7e22ce"},
    "Laranja Fogo": {"head": "#fb923c", "body1": "#f97316", "body2": "#ea580c"},
    "Rosa Choque": {"head": "#f472b6", "body1": "#ec4899", "body2": "#db2777"},
    "Dourado": {"head": "#fde047", "body1": "#eab308", "body2": "#ca8a04"},
}

FUNDOS_MAP = {
    "Floresta Noturna": {"bg": "#0c2218", "grid": "rgba(134, 239, 172, 0.08)", "border": "#1f4d36"},
    "Oceano Profundo": {"bg": "#0b1f33", "grid": "rgba(125, 211, 252, 0.09)", "border": "#1e4b6e"},
    "Espaço Sideral": {"bg": "#110b24", "grid": "rgba(196, 181, 253, 0.09)", "border": "#3b2c63"},
    "Areia Clara": {"bg": "#e6dcc8", "grid": "rgba(92, 74, 48, 0.12)", "border": "#b5a486"},
}

c = CORES_MAP[cor_cobra]
f = FUNDOS_MAP[fundo_tema]

GAME_HTML = f"""
<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
<style>
  * {{
    box-sizing: border-box;
    user-select: none;
    -webkit-user-select: none;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  }}

  body {{
    margin: 0;
    padding: 0;
    background: transparent;
    display: flex;
    flex-direction: column;
    align-items: center;
    color: #f8fafc;
  }}

  .hud {{
    width: 100%;
    max-width: 560px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    background: #1e293b;
    border: 1px solid #334155;
    border-radius: 12px;
    padding: 10px 18px;
    margin-bottom: 12px;
    box-shadow: 0 6px 18px rgba(0, 0, 0, 0.25);
  }}

  .hud-item {{
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 16px;
    font-weight: 600;
  }}

  .score-badge {{
    background: #0f172a;
    color: #4ade80;
    padding: 4px 12px;
    border-radius: 8px;
    border: 1px solid #22c55e55;
    font-size: 18px;
    font-weight: 700;
    min-width: 44px;
    text-align: center;
  }}

  .speed-badge {{
    background: #0f172a;
    color: #38bdf8;
    padding: 4px 10px;
    border-radius: 8px;
    border: 1px solid #38bdf855;
    font-size: 14px;
    font-weight: 600;
  }}

  .fruit-badge {{
    font-size: 24px;
    line-height: 1;
  }}

  .stage {{
    position: relative;
    width: 100%;
    max-width: 560px;
    aspect-ratio: 1 / 1;
    border-radius: 14px;
    overflow: hidden;
    border: 3px solid {f["border"]};
    box-shadow: 0 12px 30px rgba(0, 0, 0, 0.4);
    touch-action: none;
    background: {f["bg"]};
  }}

  canvas {{
    width: 100%;
    height: 100%;
    display: block;
    cursor: crosshair;
    touch-action: none;
  }}

  .overlay {{
    position: absolute;
    inset: 0;
    background: rgba(15, 23, 42, 0.86);
    backdrop-filter: blur(4px);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 24px;
    gap: 14px;
    z-index: 10;
  }}

  .overlay.hidden {{
    display: none;
  }}

  .overlay h2 {{
    margin: 0;
    font-size: 32px;
    color: #f87171;
    letter-spacing: 0.5px;
  }}

  .overlay p {{
    margin: 0;
    font-size: 18px;
    color: #e2e8f0;
  }}

  .final-score {{
    font-size: 44px;
    font-weight: 800;
    color: #4ade80;
    margin: 4px 0;
  }}

  .btn-restart {{
    margin-top: 8px;
    background: linear-gradient(135deg, #22c55e, #16a34a);
    color: #052e16;
    border: none;
    border-radius: 10px;
    padding: 12px 32px;
    font-size: 17px;
    font-weight: 800;
    cursor: pointer;
    box-shadow: 0 6px 16px rgba(34, 197, 94, 0.35);
    transition: transform 0.12s ease, filter 0.12s ease;
  }}

  .btn-restart:hover {{
    transform: translateY(-2px);
    filter: brightness(1.08);
  }}

  .btn-restart:active {{
    transform: translateY(0);
  }}

  .hint {{
    margin-top: 10px;
    font-size: 13px;
    color: #94a3b8;
    text-align: center;
  }}
</style>
</head>
<body>

  <div class="hud">
    <div class="hud-item">
      <span>Placar:</span>
      <span id="score" class="score-badge">0</span>
    </div>
    <div class="hud-item">
      <span>Fruta:</span>
      <span id="fruitIcon" class="fruit-badge">🍎</span>
    </div>
    <div class="hud-item">
      <span>Vel:</span>
      <span id="speedLabel" class="speed-badge">1.0x</span>
    </div>
  </div>

  <div class="stage">
    <canvas id="gameCanvas" width="560" height="560"></canvas>

    <div id="gameOverOverlay" class="overlay hidden">
      <h2>Fim de Jogo</h2>
      <p>Placar final</p>
      <div id="finalScore" class="final-score">0</div>
      <button id="restartBtn" class="btn-restart">Reiniciar</button>
    </div>
  </div>

  <div class="hint">
    Sem obstáculos — as bordas conectam ao lado oposto. Evite colidir com o próprio corpo!
  </div>

<script>
  const canvas = document.getElementById("gameCanvas");
  const ctx = canvas.getContext("2d");

  const scoreEl = document.getElementById("score");
