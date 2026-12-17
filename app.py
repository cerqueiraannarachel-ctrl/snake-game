import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Duelo de Setinhas — Dueto Cartoon | Streamlit",
    page_icon="⭐",
    layout="centered",
)

st.markdown(
    """
    <style>
        .block-container {
            padding-top: 1.3rem;
            padding-bottom: 1rem;
            max-width: 820px;
        }
        #MainMenu, footer { visibility: hidden; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("⭐ Duelo de Setinhas — Dueto Cartoon")
st.caption("Cante em dueto por **1:50** com **música bem mais alta**, toquinhos, batida, **double notes** e **sequências rápidas** contra personagens inspirados em **Bob Esponja**, **Tom e Jerry** e **O Incrível Mundo de Gumball**! Controle o personagem da **direita** com as **setinhas do teclado** (⬅ ⬇ ⬆ ➡). Acerto perfeito = **100 pontos**.")

GAME_HTML = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
<style>
  * {
    box-sizing: border-box;
    user-select: none;
    -webkit-user-select: none;
    font-family: 'Trebuchet MS', 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  }

  body {
    margin: 0;
    padding: 0;
    background: transparent;
    display: flex;
    flex-direction: column;
    align-items: center;
    color: #f8fafc;
  }

  .hud {
    width: 100%;
    max-width: 720px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    background: #141824;
    border: 2px solid #2e374d;
    border-radius: 14px;
    padding: 10px 14px;
    margin-bottom: 10px;
    box-shadow: 0 8px 22px rgba(0, 0, 0, 0.45);
    gap: 8px;
    flex-wrap: wrap;
  }

  .hud-item {
    display: flex;
    align-items: center;
    gap: 6px;
    font-size: 13px;
    font-weight: 700;
  }

  .score-badge {
    background: #090d16;
    color: #4ade80;
    padding: 4px 11px;
    border-radius: 9px;
    border: 1px solid #22c55e66;
    font-size: 16px;
    font-weight: 900;
  }

  .info-badge {
    background: #090d16;
    color: #facc15;
    padding: 4px 9px;
    border-radius: 9px;
    border: 1px solid #facc1555;
    font-size: 12.5px;
    font-weight: 800;
  }

  .btn-sound {
    background: #1e293b;
    color: #f8fafc;
    border: 1px solid #475569;
    border-radius: 8px;
    padding: 5px 10px;
    font-size: 12.5px;
    font-weight: 800;
    cursor: pointer;
    transition: background 0.12s ease;
  }

  .btn-sound:hover {
    background: #334155;
  }

  .stage {
    position: relative;
    width: 100%;
    max-width: 720px;
    height: 530px;
    border-radius: 18px;
    overflow: hidden;
    border: 3px solid #475569;
    box-shadow: 0 16px 38px rgba(0, 0, 0, 0.65);
    background: #090d16;
    outline: none;
  }

  canvas {
    width: 100%;
    height: 100%;
    display: block;
  }

  .btn-pause-corner {
    position: absolute;
    top: 14px;
    right: 14px;
    z-index: 8;
    background: rgba(15, 23, 42, 0.9);
    color: #f8fafc;
    border: 2px solid #64748b;
    border-radius: 10px;
    padding: 8px 14px;
    font-size: 14px;
    font-weight: 800;
    cursor: pointer;
    box-shadow: 0 4px 14px rgba(0, 0, 0, 0.45);
    transition: transform 0.1s ease, background 0.12s ease;
  }

  .btn-pause-corner:hover {
    background: #1e293b;
    transform: translateY(-1px);
  }

  .menu-overlay, .pause-overlay, .end-overlay {
    position: absolute;
    inset: 0;
    background: rgba(9, 13, 22, 0.94);
    backdrop-filter: blur(6px);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 22px;
    gap: 12px;
    z-index: 10;
  }

  .hidden {
    display: none !important;
  }

  .menu-overlay h2, .pause-overlay h2, .end-overlay h2 {
    margin: 0;
    font-size: 28px;
    color: #facc15;
    text-shadow: 0 2px 10px rgba(250, 204, 21, 0.25);
  }

  .menu-grid {
    width: 100%;
    max-width: 490px;
    display: flex;
    flex-direction: column;
    gap: 10px;
    text-align: left;
  }

  .field-group {
    display: flex;
    flex-direction: column;
    gap: 4px;
  }

  .field-group label {
    font-size: 13px;
    font-weight: 700;
    color: #cbd5e1;
  }

  select {
    background: #1e293b;
    color: #f8fafc;
    border: 2px solid #475569;
    border-radius: 10px;
    padding: 9px 12px;
    font-size: 15px;
    font-weight: 700;
    cursor: pointer;
  }

  .pause-actions {
    display: flex;
    flex-direction: column;
    gap: 10px;
    width: 100%;
    max-width: 280px;
    margin-top: 6px;
  }

  .pause-option-btn {
    background: #1e293b;
    color: #f8fafc;
    border: 2px solid #475569;
    border-radius: 11px;
    padding: 11px 18px;
    font-size: 16px;
    font-weight: 800;
    cursor: pointer;
    transition: transform 0.1s ease, background 0.12s ease;
  }

  .pause-option-btn:hover {
    background: #334155;
    transform: translateY(-1px);
  }

  .btn-start, .btn-restart {
    margin-top: 6px;
    background: linear-gradient(135deg, #4ade80, #16a34a);
    color: #052e16;
    border: none;
    border-radius: 12px;
    padding: 12px 32px;
    font-size: 17px;
    font-weight: 900;
    cursor: pointer;
    box-shadow: 0 6px 18px rgba(34, 197, 94, 0.38);
    transition: transform 0.12s ease, filter 0.12s ease;
  }

  .btn-start:hover, .btn-restart:hover {
    transform: translateY(-2px);
    filter: brightness(1.08);
  }

  .final-score {
    font-size: 44px;
    font-weight: 900;
    color: #4ade80;
    margin: 4px 0;
  }
</style>
</head>
<body>

  <div class="hud">
    <div class="hud-item">
      <span>Pontos:</span>
      <span id="score" class="score-badge">0</span>
    </div>
    <div class="hud-item">
      <span>Tempo:</span>
      <span id="hudTime" class="info-badge">0:00 / 1:50</span>
    </div>
    <div class="hud-item">
      <span>Vez:</span>
      <span id="hudTurn" class="info-badge">Dueto</span>
    </div>
    <div class="hud-item">
      <span>Vel:</span>
      <span id="hudSpeed" class="info-badge">-</span>
    </div>
    <button id="soundToggleBtn" class="btn-sound" type="button">🔊 Som: ALTO</button>
  </div>

  <div id="stageBox" class="stage" tabindex="0">
    <canvas id="gameCanvas" width="720" height="530"></canvas>

    <button id="pauseBtn" class="btn-pause-corner hidden" type="button">⏸ Pausar</button>

    <div id="startMenu" class="menu-overlay">
      <h2>🎤 Dueto Cartoon — 1:50</h2>
      <div class="menu-grid">
        <div class="field-group">
          <label for="opponentSelect">Escolha o oponente e o cenário (você joga à direita com as setinhas):</label>
          <select id="opponentSelect">
            <option value="spongebob">Bob Esponja (Fenda do Biquíni)</option>
            <option value="tomjerry">Tom e Jerry (Sala da Casa)</option>
            <option value="gumball">Gumball (Ruas de Elmore)</option>
          </select>
        </div>

        <div class="field-group">
          <label for="speedSelect">Dificuldade:</label>
          <select id="speedSelect">
            <option value="easy">Fácil</option>
            <option value="medium">Médio</option>
            <option value="hard">Difícil (Double Notes + Sequências)</option>
          </select>
        </div>

        <div class="field-group">
          <label for="songSelect">Toquinho musical:</label>
          <select id="songSelect">
            <option value="twinkle">Toquinho 1 — Brilha, Brilha Estrelinha</option>
            <option value="happy">Toquinho 2 — Parabéns pra Você</option>
            <option value="gato">Toquinho 3 — Atirei o Pau no Gato</option>
            <option value="ciranda">Toquinho 4 — Ciranda, Cirandinha</option>
            <option value="ode">Toquinho 5 — Ode à Alegria</option>
          </select>
        </div>
      </div>

      <button id="startBtn" class="btn-start" type="button">Iniciar Dueto</button>
    </div>

    <div id="pauseOverlay" class="pause-overlay hidden">
      <h2>Jogo Pausado</h2>
      <div class="pause-actions">
        <button id="resumeBtn" class="pause-option-btn" type="button">Continuar</button>
        <button id="chooseOpponentBtn" class="pause-option-btn" type="button">Escolher oponentes</button>
        <button id="pauseRestartBtn" class="pause-option-btn" type="button">Reiniciar</button>
      </div>
    </div>

    <div id="endOverlay" class="end-overlay hidden">
      <h2>Dueto Concluído! (1:50)</h2>
      <p>Pontuação final do jogador</p>
      <div id="finalScore" class="final-score">0 pts</div>
      <p id="endStats" style="color:#cbd5e1;font-size:15px;"></p>
      <button id="restartBtn" class="btn-restart" type="button">Voltar ao Menu</button>
    </div>
  </div>

<script>
  const stageBox = document.getElementById("stageBox");
  const canvas = document.getElementById("gameCanvas");
  const ctx = canvas.getContext("2d");

  const scoreEl = document.getElementById("score");
  const hudTimeEl = document.getElementById("hudTime");
  const hudTurnEl = document.getElementById("hudTurn");
  const hudSpeedEl = document.getElementById("hudSpeed");
  const soundToggleBtn = document.getElementById("soundToggleBtn");

  const pauseBtn = document.getElementById("pauseBtn");
  const pauseOverlay = document.getElementById("pauseOverlay");
  const resumeBtn = document.getElementById("resumeBtn");
  const chooseOpponentBtn = document.getElementById("chooseOpponentBtn");
  const pauseRestartBtn = document.getElementById("pauseRestartBtn");

  const startMenu = document.getElementById("startMenu");
  const opponentSelect = document.getElementById("opponentSelect");
  const speedSelect = document.getElementById("speedSelect");
  const songSelect = document.getElementById("songSelect");
  const startBtn = document.getElementById("startBtn");

  const endOverlay = document.getElementById("endOverlay");
  const finalScoreEl = document.getElementById("finalScore");
  const endStatsEl = document.getElementById("endStats");
  const restartBtn = document.getElementById("restartBtn");

  const W = canvas.width;
  const H = canvas.height;

  const TRACK_X = 230;
  const TRACK_W = 260;
  const LANES = ["left", "down", "up", "right"];
  const LANE_W = TRACK_W / 4;
  const ANGLES = { left: Math.PI, down: Math.PI / 2, up: -Math.PI / 2, right: 0 };
  const COLORS = { left: "#ff5ca8", down: "#38bdf8", up: "#4ade80", right: "#facc15" };

  const TARGET_Y = 82;
  const HIT_TOLERANCE = 40;
  const PERFECT_TOLERANCE = 17;
  const SONG_DURATION_MS = 110000;

  const SPEED_CONFIG = {
    easy: { label: "Fácil", speedPxPerSec: 215, stepMs: 820, beatMs: 410 },
    medium: { label: "Médio", speedPxPerSec: 300, stepMs: 560, beatMs: 280 },
    hard: { label: "Difícil", speedPxPerSec: 410, stepMs: 360, beatMs: 180 }
  };

  const OPPONENT_NAMES = {
    spongebob: "BOB ESPONJA",
    tomjerry: "TOM & JERRY",
    gumball: "GUMBALL"
  };

  const TOQUINHOS = {
    twinkle: [
      { lane: "left", freq: 261.63 },
      { lane: "left", freq: 261.63 },
      { lane: "right", freq: 392.00 },
      { lane: "right", freq: 392.00 },
      { lane: "up", freq: 440.00 },
      { lane: "up", freq: 440.00 },
      { lane: "right", freq: 392.00 }
    ],
    happy: [
      { lane: "down", freq: 261.63 },
      { lane: "down", freq: 261.63 },
      { lane: "up", freq: 293.66 },
      { lane: "down", freq: 261.63 },
      { lane: "right", freq: 349.23 },
      { lane: "left", freq: 329.63 }
    ],
    gato: [
      { lane: "right", freq: 392.00 },
      { lane: "up", freq: 329.63 },
      { lane: "down", freq: 293.66 },
      { lane: "left", freq: 261.63 },
      { lane: "right", freq: 392.00 },
      { lane: "up", freq: 329.63 },
      { lane: "right", freq: 392.00 }
    ],
    ciranda: [
      { lane: "left", freq: 261.63 },
      { lane: "right", freq: 392.00 },
      { lane: "right", freq: 392.00 },
      { lane: "right", freq: 392.00 },
      { lane: "up", freq: 440.00 },
      { lane: "right", freq: 392.00 },
      { lane: "down", freq: 349.23 },
      { lane: "up", freq: 329.63 }
    ],
    ode: [
      { lane: "up", freq: 329.63 },
      { lane: "up", freq: 329.63 },
      { lane: "down", freq: 349.23 },
      { lane: "right", freq: 392.00 },
      { lane: "right", freq: 392.00 },
      { lane: "down", freq: 349.23 },
      { lane: "up", freq: 329.63 },
      { lane: "left", freq: 293.66 }
    ]
  };

  const DOUBLE_COMBOS = [
    ["left", "right"],
    ["down", "up"],
    ["left", "up"],
    ["down", "right"],
    ["left", "down"],
    ["up", "right"]
  ];

  const BASS_PATTERN = [130.81, 146.83, 164.81, 196.00];

  function buildDuetSchedule(songKey, speedKey, stepMs) {
    const schedule = [];
    const activeEndMs = SONG_DURATION_MS - 3000;
    const phrase = TOQUINHOS[songKey] || TOQUINHOS.twinkle;
    let t = 750;
    let phraseIdx = 0;
    let turn = "opponent";
    let turnCounter = 0;

    while (t < activeEndMs) {
      const notesInTurn = speedKey === "hard" ? 8 : 4;
      for (let i = 0; i < notesInTurn && t < activeEndMs; i++) {
        const base = phrase[phraseIdx % phrase.length];
        let lanesToSpawn = [base.lane];

        if (speedKey === "hard") {
          if (i === 2 || i === 5 || i === 7) {
            const combo = DOUBLE_COMBOS[(phraseIdx + turnCounter) % DOUBLE_COMBOS.length];
            lanesToSpawn = combo;
          } else {
            lanesToSpawn = [LANES[(phraseIdx + i) % LANES.length]];
          }
        }

        for (const ln of lanesToSpawn) {
          schedule.push({
            timeMs: t,
            singer: turn,
            isTurnStart: i === 0,
            lane: ln,
            freq: base.freq,
            y: H + 36,
            hit: false,
            missed: false,
            cpuSang: false,
            _spawned: false,
            _announced: false
          });
        }

        phraseIdx += 1;
        if (speedKey === "hard" && (i === 1 || i === 3 || i === 4 || i === 6)) {
          t += Math.round(stepMs * 0.5);
        } else {
          t += stepMs;
        }
      }

      turnCounter += 1;
      if (turnCounter % 4 === 0) {
        turn = "player";
      } else {
        turn = turn === "opponent" ? "player" : "opponent";
      }
      t += Math.round(stepMs * 0.3);
    }
    return schedule;
  }

  let gameState = "menu";
  let soundEnabled = true;
  let chosenOpponent = "spongebob";
  let chosenSpeedKey = "easy";
  let chosenSongKey = "twinkle";
  let schedule = [];
  let activeNotes = [];
  let effects = [];
  let songStartTime = 0;
  let pauseStartedAt = 0;
  let elapsedMs = 0;
  let lastFrameTime = 0;
  let grooveTime = 0;
  let lastBeatIndex = -1;
  let lastMelodyIndex = -1;

  let score = 0;
  let perfectHits = 0;
  let goodHits = 0;
  let missedNotes = 0;

  let yourTurnBanner = 0;
  let playerPose = { lane: "down", anim: 0, flash: 0, sing: 0 };
  let opponentPose = { lane: "up", anim: 0, sing: 0 };
  let currentTurnLabel = "Dueto";
  let animId = null;
  let audioCtx = null;
  let masterNode = null;

  function ensureAudio() {
    if (!soundEnabled) return null;
    try {
      if (!audioCtx) {
        const AudioContextClass = window.AudioContext || window.webkitAudioContext;
        if (AudioContextClass) {
          audioCtx = new AudioContextClass();
          const compressor = audioCtx.createDynamicsCompressor();
          compressor.threshold.value = -12;
          compressor.knee.value = 18;
          compressor.ratio.value = 6;
          compressor.attack.value = 0.005;
          compressor.release.value = 0.15;

          masterNode = audioCtx.createGain();
          masterNode.gain.value = 2.4;
          masterNode.connect(compressor);
          compressor.connect(audioCtx.destination);
        }
      }
      if (audioCtx && audioCtx.state === "suspended") {
        audioCtx.resume();
      }
      return masterNode || (audioCtx ? audioCtx.destination : null);
    } catch (e) {
      return null;
    }
  }

  function playKick(outNode) {
    const t = audioCtx.currentTime;
    const osc = audioCtx.createOscillator();
    const gain = audioCtx.createGain();
    osc.type = "sine";
    osc.frequency.setValueAtTime(150, t);
    osc.frequency.exponentialRampToValueAtTime(42, t + 0.15);
    gain.gain.setValueAtTime(0.34, t);
    gain.gain.exponentialRampToValueAtTime(0.001, t + 0.17);
    osc.connect(gain);
    gain.connect(outNode);
    osc.start(t);
    osc.stop(t + 0.18);
  }

  function playHiHat(outNode) {
    const t = audioCtx.currentTime;
    const bufferSize = Math.floor(audioCtx.sampleRate * 0.05);
    const buffer = audioCtx.createBuffer(1, bufferSize, audioCtx.sampleRate);
    const data = buffer.getChannelData(0);
    for (let i = 0; i < bufferSize; i++) {
      data[i] = Math.random() * 2 - 1;
    }
    const noise = audioCtx.createBufferSource();
    noise.buffer = buffer;

    const filter = audioCtx.createBiquadFilter();
    filter.type = "highpass";
    filter.frequency.value = 5500;

    const gain = audioCtx.createGain();
    gain.gain.setValueAtTime(0.11, t);
    gain.gain.exponentialRampToValueAtTime(0.001, t + 0.048);

    noise.connect(filter);
    filter.connect(gain);
    gain.connect(outNode);
    noise.start(t);
    noise.stop(t + 0.05);
  }

  function playBass(outNode, freq) {
    const t = audioCtx.currentTime;
    const osc = audioCtx.createOscillator();
    const gain = audioCtx.createGain();
    osc.type = "triangle";
    osc.frequency.setValueAtTime(freq, t);
    gain.gain.setValueAtTime(0.22, t);
    gain.gain.exponentialRampToValueAtTime(0.001, t + 0.24);
    osc.connect(gain);
    gain.connect(outNode);
    osc.start(t);
    osc.stop(t + 0.25);
  }

  function playBackingMelodyNote(outNode, freq, durSec) {
    const t = audioCtx.currentTime;
    const osc = audioCtx.createOscillator();
    const osc2 = audioCtx.createOscillator();
    const gain = audioCtx.createGain();

    osc.type = "triangle";
    osc.frequency.setValueAtTime(freq, t);
    osc2.type = "sine";
    osc2.frequency.setValueAtTime(freq * 2, t);

    const harmGain = audioCtx.createGain();
    harmGain.gain.value = 0.25;

    gain.gain.setValueAtTime(0.24, t);
    gain.gain.exponentialRampToValueAtTime(0.001, t + durSec);

    osc.connect(gain);
    osc2.connect(harmGain);
    harmGain.connect(gain);
    gain.connect(outNode);

    osc.start(t);
    osc2.start(t);
    osc.stop(t + durSec + 0.01);
    osc2.stop(t + durSec + 0.01);
  }

  function playBeat(beatIdx) {
    const out = ensureAudio();
    if (!out || !audioCtx) return;
    if (beatIdx % 2 === 0) {
      playKick(out);
      const bassFreq = BASS_PATTERN[Math.floor(beatIdx / 2) % BASS_PATTERN.length];
      playBass(out, bassFreq);
    } else {
      playHiHat(out);
    }
  }

  function playMelodyStep(melodyIdx, stepMs) {
    const out = ensureAudio();
    if (!out || !audioCtx) return;
    const phrase = TOQUINHOS[chosenSongKey] || TOQUINHOS.twinkle;
    const freq = phrase[melodyIdx % phrase.length].freq;
    playBackingMelodyNote(out, freq, Math.max(0.14, (stepMs / 1000) * 0.88));
  }

  function playVoiceNote(freq, isPlayer) {
    const out = ensureAudio();
    if (!out || !audioCtx) return;
    const t = audioCtx.currentTime;
    const osc = audioCtx.createOscillator();
    const gain = audioCtx.createGain();

    if (isPlayer) {
      osc.type = "triangle";
      osc.frequency.setValueAtTime(freq, t);
      gain.gain.setValueAtTime(0.25, t);
    } else if (chosenOpponent === "spongebob") {
      osc.type = "square";
      osc.frequency.setValueAtTime(freq * 1.12, t);
      osc.frequency.linearRampToValueAtTime(freq * 1.18, t + 0.06);
      osc.frequency.linearRampToValueAtTime(freq * 1.12, t + 0.14);
      gain.gain.setValueAtTime(0.14, t);
    } else if (chosenOpponent === "tomjerry") {
      osc.type = "sawtooth";
      osc.frequency.setValueAtTime(freq * 0.78, t);
      gain.gain.setValueAtTime(0.15, t);
    } else {
      osc.type = "sine";
      osc.frequency.setValueAtTime(freq * 1.25, t);
      gain.gain.setValueAtTime(0.2, t);
    }

    gain.gain.exponentialRampToValueAtTime(0.001, t + 0.2);
    osc.connect(gain);
    gain.connect(out);
    osc.start(t);
    osc.stop(t + 0.21);
  }

  function playTurnAlert() {
    const out = ensureAudio();
    if (!out || !audioCtx) return;
    const t = audioCtx.currentTime;
    const osc = audioCtx.createOscillator();
    const gain = audioCtx.createGain();
    osc.type = "sine";
    osc.frequency.setValueAtTime(523.25, t);
    osc.frequency.setValueAtTime(659.25, t + 0.08);
    gain.gain.setValueAtTime(0.18, t);
    gain.gain.exponentialRampToValueAtTime(0.001, t + 0.24);
    osc.connect(gain);
    gain.connect(out);
    osc.start(t);
    osc.stop(t + 0.25);
  }

  function playMissSound() {
    const out = ensureAudio();
    if (!out || !audioCtx) return;
    const t = audioCtx.currentTime;
    const osc = audioCtx.createOscillator();
    const gain = audioCtx.createGain();
    osc.type = "sawtooth";
    osc.frequency.setValueAtTime(140, t);
    osc.frequency.exponentialRampToValueAtTime(75, t + 0.16);
    gain.gain.setValueAtTime(0.15, t);
    gain.gain.exponentialRampToValueAtTime(0.001, t + 0.17);
    osc.connect(gain);
    gain.connect(out);
    osc.start(t);
    osc.stop(t + 0.18);
  }

  soundToggleBtn.addEventListener("click", () => {
    soundEnabled = !soundEnabled;
    soundToggleBtn.textContent = soundEnabled ? "🔊 Som: ALTO" : "🔇 Som: OFF";
    if (soundEnabled) ensureAudio();
  });

  function getLaneMotion(lane, strength) {
    if (lane === "left") {
      return { dx: -17 * strength, dy: 2 * strength, tilt: -0.22 * strength, squashY: 1 };
    }
    if (lane === "down") {
      return { dx: 0, dy: 13 * strength, tilt: 0.04 * strength, squashY: 1 - 0.17 * strength };
    }
    if (lane === "up") {
      return { dx: 0, dy: -23 * strength, tilt: 0, squashY: 1 + 0.08 * strength };
    }
    return { dx: 17 * strength, dy: 2 * strength, tilt: 0.22 * strength, squashY: 1 };
  }

  function formatClock(ms) {
    const totalSec = Math.max(0, Math.min(110, Math.floor(ms / 1000)));
    const mins = Math.floor(totalSec / 60);
    const secs = totalSec % 60;
    return `${mins}:${secs < 10 ? "0" : ""}${secs}`;
  }

  function updateHUD() {
    scoreEl.textContent = score;
    hudTimeEl.textContent = `${formatClock(elapsedMs)} / 1:50`;
    hudTurnEl.textContent = currentTurnLabel;
    hudSpeedEl.textContent = SPEED_CONFIG[chosenSpeedKey]?.label || "-";
  }

  function startGame() {
    if (animId) cancelAnimationFrame(animId);
    ensureAudio();
    chosenOpponent = opponentSelect.value;
    chosenSpeedKey = speedSelect.value;
    chosenSongKey = songSelect.value;
    const cfg = SPEED_CONFIG[chosenSpeedKey];

    schedule = buildDuetSchedule(chosenSongKey, chosenSpeedKey, cfg.stepMs);
    activeNotes = [];
    effects = [];
    score = 0;
    perfectHits = 0;
    goodHits = 0;
    missedNotes = 0;
    elapsedMs = 0;
    pauseStartedAt = 0;
    grooveTime = 0;
    lastBeatIndex = -1;
    lastMelodyIndex = -1;
    yourTurnBanner = 0;
    currentTurnLabel = "Vez do Oponente";
    playerPose = { lane: "down", anim: 0, flash: 0, sing: 0 };
    opponentPose = { lane: "up", anim: 0, sing: 0 };

    gameState = "playing";
    startMenu.classList.add("hidden");
    pauseOverlay.classList.add("hidden");
    endOverlay.classList.add("hidden");
    pauseBtn.classList.remove("hidden");
    updateHUD();

    const now = performance.now();
    songStartTime = now;
    lastFrameTime = now;

    try { stageBox.focus({ preventScroll: true }); } catch (e) { stageBox.focus(); }
    animId = requestAnimationFrame(loop);
  }

  function pauseGame() {
    if (gameState !== "playing") return;
    gameState = "paused";
    pauseStartedAt = performance.now();
    if (animId) cancelAnimationFrame(animId);
    pauseOverlay.classList.remove("hidden");
    draw();
  }

  function resumeGame() {
    if (gameState !== "paused") return;
    ensureAudio();
    const now = performance.now();
    songStartTime += now - pauseStartedAt;
    lastFrameTime = now;
    gameState = "playing";
    pauseOverlay.classList.add("hidden");
    try { stageBox.focus({ preventScroll: true }); } catch (e) { stageBox.focus(); }
    animId = requestAnimationFrame(loop);
  }

  function returnToMenu() {
    if (animId) cancelAnimationFrame(animId);
    gameState = "menu";
    pauseOverlay.classList.add("hidden");
    endOverlay.classList.add("hidden");
    pauseBtn.classList.add("hidden");
    startMenu.classList.remove("hidden");
    draw();
  }

  function finishSong() {
    gameState = "ended";
    elapsedMs = SONG_DURATION_MS;
    currentTurnLabel = "Fim (1:50)";
    pauseBtn.classList.add("hidden");
    updateHUD();
    finalScoreEl.textContent = `${score} ${score === 1 ? "ponto" : "pontos"}`;
    endStatsEl.textContent = `Perfeitos: ${perfectHits} (+${perfectHits * 100}) | Bons: ${goodHits} | Perdidos: ${missedNotes}`;
    endOverlay.classList.remove("hidden");
  }

  function handlePlayerArrow(lane) {
    if (gameState !== "playing") return;
    playerPose.lane = lane;
    playerPose.anim = 1;
    playerPose.flash = 1;
    playerPose.sing = 1;

    let bestNote = null;
    let bestDist = Infinity;
    for (const n of activeNotes) {
      if (!n.hit && !n.missed && n.singer === "player" && n.lane === lane) {
        const dist = Math.abs(n.y - TARGET_Y);
        if (dist <= HIT_TOLERANCE && dist < bestDist) {
          bestDist = dist;
          bestNote = n;
        }
      }
    }

    if (bestNote) {
      bestNote.hit = true;
      playVoiceNote(bestNote.freq, true);
      if (bestDist <= PERFECT_TOLERANCE) {
        score += 100;
        perfectHits += 1;
        effects.push({ x: bestNote.x, y: TARGET_Y + 28, text: "PERFEITO! +100", color: "#4ade80", alpha: 1 });
      } else {
        score += 50;
        goodHits += 1;
        effects.push({ x: bestNote.x, y: TARGET_Y + 28, text: "BOA! +50", color: "#facc15", alpha: 1 });
      }
      updateHUD();
    } else {
      playMissSound();
      effects.push({
        x: TRACK_X + LANES.indexOf(lane) * LANE_W + LANE_W / 2,
        y: TARGET_Y + 24,
        text: "FORA DO TEMPO",
        color: "#f87171",
        alpha: 0.9
      });
    }
  }

  window.addEventListener("keydown", (e) => {
    if (["ArrowLeft", "ArrowDown", "ArrowUp", "ArrowRight"].includes(e.key)) {
      e.preventDefault();
      if (e.repeat || gameState !== "playing") return;
      if (e.key === "ArrowLeft") handlePlayerArrow("left");
      else if (e.key === "ArrowDown") handlePlayerArrow("down");
      else if (e.key === "ArrowUp") handlePlayerArrow("up");
      else if (e.key === "ArrowRight") handlePlayerArrow("right");
    }
  }, { passive: false });

  function update(now, dtSec) {
    if (gameState !== "playing") return;
    grooveTime += dtSec * 7.5;
    elapsedMs = now - songStartTime;
    const cfg = SPEED_CONFIG[chosenSpeedKey];
    const travelTimeMs = ((H - TARGET_Y) / cfg.speedPxPerSec) * 1000;

    const beatIdx = Math.floor(elapsedMs / cfg.beatMs);
    if (beatIdx > lastBeatIndex && elapsedMs < SONG_DURATION_MS - 1000) {
      lastBeatIndex = beatIdx;
      playBeat(beatIdx);
    }

    const melodyStepMs = Math.max(150, Math.round(cfg.stepMs * 0.72));
    const melodyIdx = Math.floor(elapsedMs / melodyStepMs);
    if (melodyIdx > lastMelodyIndex && elapsedMs < SONG_DURATION_MS - 1000) {
      lastMelodyIndex = melodyIdx;
      playMelodyStep(melodyIdx, melodyStepMs);
    }

    for (const item of schedule) {
      if (item.singer === "player" && item.isTurnStart && !item._announced && elapsedMs >= item.timeMs - 1150) {
        item._announced = true;
        yourTurnBanner = 1.15;
        playTurnAlert();
      }

      if (!item._spawned && elapsedMs >= item.timeMs - travelTimeMs) {
        item._spawned = true;
        const laneIdx = LANES.indexOf(item.lane);
        activeNotes.push({
          ...item,
          x: TRACK_X + laneIdx * LANE_W + LANE_W / 2,
          y: H + 32
        });
      }
    }

    if (yourTurnBanner > 0) yourTurnBanner = Math.max(0, yourTurnBanner - dtSec);
    if (playerPose.anim > 0) playerPose.anim = Math.max(0, playerPose.anim - 4.8 * dtSec);
    if (playerPose.flash > 0) playerPose.flash = Math.max(0, playerPose.flash - 5.6 * dtSec);
    if (playerPose.sing > 0) playerPose.sing = Math.max(0, playerPose.sing - 2.8 * dtSec);
    if (opponentPose.anim > 0) opponentPose.anim = Math.max(0, opponentPose.anim - 4.4 * dtSec);
    if (opponentPose.sing > 0) opponentPose.sing = Math.max(0, opponentPose.sing - 2.8 * dtSec);

    for (const n of activeNotes) {
      if (!n.hit && !n.missed) {
        n.y -= cfg.speedPxPerSec * dtSec;

        if (n.singer === "opponent") {
          currentTurnLabel = "Vez do Oponente";
          if (!n.cpuSang && n.y <= TARGET_Y + 6) {
            n.cpuSang = true;
            n.hit = true;
            opponentPose.lane = n.lane;
            opponentPose.anim = 1;
            opponentPose.sing = 1;
            playVoiceNote(n.freq, false);
            effects.push({ x: n.x, y: TARGET_Y + 26, text: "♪", color: "#c084fc", alpha: 1 });
          }
        } else {
          currentTurnLabel = "SUA VEZ!";
          if (n.y < TARGET_Y - HIT_TOLERANCE - 10) {
            n.missed = true;
            missedNotes += 1;
            playMissSound();
            effects.push({ x: n.x, y: TARGET_Y + 26, text: "PERDEU", color: "#f87171", alpha: 1 });
          }
        }
      }
    }

    activeNotes = activeNotes.filter((n) => !n.hit && !(n.missed && n.y < -45));

    for (const fx of effects) {
      fx.y -= 42 * dtSec;
      fx.alpha -= 1.45 * dtSec;
    }
    effects = effects.filter((fx) => fx.alpha > 0);

    updateHUD();

    if (elapsedMs >= SONG_DURATION_MS) {
      finishSong();
    }
  }

  function drawArrowShape(cx, cy, size, lane, fillStyle, strokeStyle) {
    ctx.save();
    ctx.translate(cx, cy);
    ctx.rotate(ANGLES[lane]);
    ctx.beginPath();
    ctx.moveTo(size, 0);
    ctx.lineTo(-size * 0.25, -size * 0.85);
    ctx.lineTo(-size * 0.25, -size * 0.36);
    ctx.lineTo(-size, -size * 0.36);
    ctx.lineTo(-size, size * 0.36);
    ctx.lineTo(-size * 0.25, size * 0.36);
    ctx.lineTo(-size * 0.25, size * 0.85);
    ctx.closePath();
    if (fillStyle) {
      ctx.fillStyle = fillStyle;
      ctx.fill();
    }
    if (strokeStyle) {
      ctx.lineWidth = 2.5;
      ctx.strokeStyle = strokeStyle;
      ctx.stroke();
    }
    ctx.restore();
  }

  function drawOpponentBackground() {
    if (chosenOpponent === "spongebob") {
      const grad = ctx.createLinearGradient(0, 0, 0, H);
      grad.addColorStop(0, "#0284c7");
      grad.addColorStop(0.55, "#0ea5e9");
      grad.addColorStop(1, "#38bdf8");
      ctx.fillStyle = grad;
      ctx.fillRect(0, 0, W, H);

      const flowers = [[68, 92, "#f472b6"], [168, 145, "#a3e635"], [570, 110, "#fde047"], [650, 195, "#c084fc"]];
      for (const [fx, fy, col] of flowers) {
        ctx.save();
        ctx.translate(fx, fy);
        ctx.strokeStyle = col;
        ctx.lineWidth = 5;
        ctx.globalAlpha = 0.45;
        for (let a = 0; a < 5; a++) {
          ctx.beginPath();
          ctx.arc(Math.cos(a * 1.256) * 14, Math.sin(a * 1.256) * 14, 9, 0, Math.PI * 2);
          ctx.stroke();
        }
        ctx.restore();
      }

      ctx.strokeStyle = "#15803d";
      ctx.lineWidth = 7;
      ctx.lineCap = "round";
      for (const ax of [32, 195, 535, 682]) {
        const sway = Math.sin(grooveTime * 0.5 + ax) * 8;
        ctx.beginPath();
        ctx.moveTo(ax, H - 86);
        ctx.quadraticCurveTo(ax + sway, H - 150, ax - sway * 0.6, H - 210);
        ctx.stroke();
      }

      ctx.fillStyle = "#f97316";
      ctx.strokeStyle = "#090d16";
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.ellipse(86, H - 140, 42, 60, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();

      ctx.strokeStyle = "#c2410c";
      ctx.lineWidth = 1.8;
      ctx.beginPath();
      ctx.moveTo(58, H - 170); ctx.lineTo(114, H - 110);
      ctx.moveTo(52, H - 140); ctx.lineTo(106, H - 90);
      ctx.moveTo(114, H - 170); ctx.lineTo(58, H - 110);
      ctx.stroke();

      ctx.fillStyle = "#22c55e";
      ctx.strokeStyle = "#090d16";
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.moveTo(86, H - 196);
      ctx.lineTo(52, H - 242);
      ctx.lineTo(74, H - 215);
      ctx.lineTo(86, H - 252);
      ctx.lineTo(98, H - 215);
      ctx.lineTo(120, H - 242);
      ctx.closePath();
      ctx.fill();
      ctx.stroke();

      ctx.fillStyle = "#94a3b8";
      ctx.beginPath();
      ctx.roundRect(72, H - 122, 28, 36, [14, 14, 0, 0]);
      ctx.fill();
      ctx.stroke();
      ctx.fillStyle = "#bae6fd";
      ctx.beginPath();
      ctx.arc(105, H - 155, 9, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();

      ctx.fillStyle = "rgba(255, 255, 255, 0.28)";
      ctx.strokeStyle = "rgba(255, 255, 255, 0.5)";
      ctx.lineWidth = 1.5;
      const bubbleY = (grooveTime * 22) % H;
      for (let i = 0; i < 8; i++) {
        const bx = 35 + i * 92;
        const by = (H - bubbleY - i * 68 + H * 2) % H;
        const r = 5 + (i % 3) * 3.5;
        ctx.beginPath();
        ctx.arc(bx, by, r, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();
      }

      ctx.fillStyle = "#fde68a";
      ctx.fillRect(0, H - 86, W, 86);
      ctx.strokeStyle = "#eab308";
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.moveTo(0, H - 86);
      ctx.lineTo(W, H - 86);
      ctx.stroke();
    } else if (chosenOpponent === "tomjerry") {
      const grad = ctx.createLinearGradient(0, 0, 0, H);
      grad.addColorStop(0, "#451a03");
      grad.addColorStop(0.5, "#78350f");
      grad.addColorStop(1, "#92400e");
      ctx.fillStyle = grad;
      ctx.fillRect(0, 0, W, H);

      ctx.fillStyle = "rgba(254, 243, 199, 0.06)";
      for (let x = 0; x < W; x += 36) {
        ctx.fillRect(x, 0, 14, H - 110);
      }

      ctx.fillStyle = "#f59e0b";
      ctx.strokeStyle = "#090d16";
      ctx.lineWidth = 3;
      ctx.fillRect(46, 130, 88, 66);
      ctx.strokeRect(46, 130, 88, 66);
      ctx.fillStyle = "#fef08a";
      ctx.fillRect(54, 138, 72, 50);

      ctx.fillStyle = "#fef3c7";
      ctx.fillRect(0, H - 112, W, 26);
      ctx.strokeStyle = "#451a03";
      ctx.lineWidth = 2.5;
      ctx.strokeRect(0, H - 112, W, 26);

      ctx.fillStyle = "#1c1917";
      ctx.beginPath();
      ctx.arc(58, H - 86, 22, Math.PI, 0);
      ctx.fill();

      ctx.fillStyle = "#7c2d12";
      ctx.fillRect(0, H - 86, W, 86);
      ctx.strokeStyle = "#431407";
      ctx.lineWidth = 2;
      for (let y = H - 68; y < H; y += 22) {
        ctx.beginPath();
        ctx.moveTo(0, y);
        ctx.lineTo(W, y);
        ctx.stroke();
      }
      ctx.strokeStyle = "#451a03";
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.moveTo(0, H - 86);
      ctx.lineTo(W, H - 86);
      ctx.stroke();
    } else {
      const grad = ctx.createLinearGradient(0, 0, 0, H);
      grad.addColorStop(0, "#0ea5e9");
      grad.addColorStop(0.58, "#7dd3fc");
      grad.addColorStop(1, "#e0f2fe");
      ctx.fillStyle = grad;
      ctx.fillRect(0, 0, W, H);

      ctx.fillStyle = "#fde047";
      ctx.beginPath();
      ctx.arc(595, 78, 30, 0, Math.PI * 2);
      ctx.fill();

      for (const [cx, cy] of [[95, 86], [560, 140]]) {
        ctx.fillStyle = "#ffffff";
        ctx.beginPath();
        ctx.arc(cx, cy, 22, 0, Math.PI * 2);
        ctx.arc(cx + 24, cy - 5, 26, 0, Math.PI * 2);
        ctx.arc(cx + 50, cy + 2, 20, 0, Math.PI * 2);
        ctx.fill();
      }

      ctx.fillStyle = "#fb7185";
      ctx.strokeStyle = "#090d16";
      ctx.lineWidth = 3;
      ctx.fillRect(26, H - 180, 82, 84);
      ctx.strokeRect(26, H - 180, 82, 84);
      ctx.fillStyle = "#e11d48";
      ctx.beginPath();
      ctx.moveTo(18, H - 180);
      ctx.lineTo(67, H - 222);
      ctx.lineTo(116, H - 180);
      ctx.closePath();
      ctx.fill();
      ctx.stroke();
      ctx.fillStyle = "#bae6fd";
      ctx.fillRect(42, H - 160, 22, 24);
      ctx.strokeRect(42, H - 160, 22, 24);

      ctx.fillStyle = "#78350f";
      ctx.fillRect(156, H - 155, 16, 59);
      ctx.fillStyle = "#22c55e";
      ctx.beginPath();
      ctx.arc(164, H - 170, 32, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();

      ctx.fillStyle = "#22c55e";
      ctx.fillRect(0, H - 96, W, 16);
      ctx.fillStyle = "#94a3b8";
      ctx.fillRect(0, H - 80, W, 80);
      ctx.strokeStyle = "#475569";
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.moveTo(0, H - 80);
      ctx.lineTo(W, H - 80);
      ctx.stroke();
    }
  }

  function drawCartoonOpponent(x, y) {
    const pulse = Math.sin(opponentPose.anim * Math.PI);
    const motion = getLaneMotion(opponentPose.lane, pulse);
    const idleBob = Math.sin(grooveTime) * 2.5;
    const isSinging = opponentPose.sing > 0.15;
    const armSwing = Math.sin(grooveTime + 1.1) * 5 + (opponentPose.lane === "up" ? -8 * pulse : 0);

    ctx.save();
    ctx.fillStyle = "rgba(0, 0, 0, 0.38)";
    ctx.beginPath();
    ctx.ellipse(x + motion.dx * 0.5, y + 42, 34, 8, 0, 0, Math.PI * 2);
    ctx.fill();

    ctx.translate(x + motion.dx, y + motion.dy - idleBob);
    ctx.rotate(motion.tilt);
    ctx.scale(1, motion.squashY);

    ctx.strokeStyle = "#090d16";
    ctx.lineWidth = 4;

    if (chosenOpponent === "spongebob") {
      ctx.fillStyle = "#facc15";
      ctx.fillRect(-14, 18, 6, 18);
      ctx.fillRect(8, 18, 6, 18);
      ctx.fillStyle = "#ffffff";
      ctx.fillRect(-14, 24, 6, 7);
      ctx.fillRect(8, 24, 6, 7);
      ctx.fillStyle = "#ef4444";
      ctx.fillRect(-14, 26, 6, 2);
      ctx.fillRect(8, 26, 6, 2);
      ctx.fillStyle = "#090d16";
      ctx.beginPath();
      ctx.ellipse(-11, 37, 10.5, 5.5, 0, 0, Math.PI * 2);
      ctx.ellipse(11, 37, 10.5, 5.5, 0, 0, Math.PI * 2);
      ctx.fill();

      ctx.strokeStyle = "#090d16";
      ctx.lineWidth = 5;
      ctx.beginPath();
      ctx.moveTo(-22, -4);
      ctx.lineTo(-34, 8 + armSwing);
      ctx.stroke();

      ctx.fillStyle = "#facc15";
      ctx.strokeStyle = "#090d16";
      ctx.lineWidth = 4;
      ctx.beginPath();
      ctx.roundRect(-25, -44, 50, 50, 8);
      ctx.fill();
      ctx.stroke();

      ctx.fillStyle = "#ca8a04";
      ctx.beginPath();
      ctx.arc(-16, -32, 3.8, 0, Math.PI * 2);
      ctx.arc(17, -26, 3.2, 0, Math.PI * 2);
      ctx.arc(-14, -10, 2.8, 0, Math.PI * 2);
      ctx.arc(15, -8, 2.6, 0, Math.PI * 2);
      ctx.fill();

      ctx.fillStyle = "#ffffff";
      ctx.fillRect(-23, 4, 46, 11);
      ctx.fillStyle = "#78350f";
      ctx.fillRect(-23, 14, 46, 9);
      ctx.fillStyle = "#090d16";
      ctx.fillRect(-23, 14, 14, 3);
      ctx.fillRect(9, 14, 14, 3);
      ctx.strokeRect(-23, 4, 46, 19);

      ctx.fillStyle = "#ef4444";
      ctx.beginPath();
      ctx.moveTo(0, 4);
      ctx.lineTo(-5, 16);
      ctx.lineTo(0, 22);
      ctx.lineTo(5, 16);
      ctx.closePath();
      ctx.fill();

      ctx.strokeStyle = "#090d16";
      ctx.lineWidth = 2.5;
      for (const cx of [-8, 8]) {
        ctx.beginPath();
        ctx.moveTo(cx, -33); ctx.lineTo(cx, -39);
        ctx.moveTo(cx - 5, -31); ctx.lineTo(cx - 8, -37);
        ctx.moveTo(cx + 5, -31); ctx.lineTo(cx + 8, -37);
        ctx.stroke();
      }

      ctx.fillStyle = "#ffffff";
      ctx.beginPath();
      ctx.arc(-8, -24, 9.5, 0, Math.PI * 2);
      ctx.arc(8, -24, 9.5, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();
      ctx.fillStyle = "#38bdf8";
      ctx.beginPath();
      ctx.arc(-8, -24, 4.6, 0, Math.PI * 2);
      ctx.arc(8, -24, 4.6, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = "#090d16";
      ctx.beginPath();
      ctx.arc(-8, -24, 2.3, 0, Math.PI * 2);
      ctx.arc(8, -24, 2.3, 0, Math.PI * 2);
      ctx.fill();

      ctx.fillStyle = "#facc15";
      ctx.beginPath();
      ctx.ellipse(0, -17, 4.5, 3.2, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();

      ctx.fillStyle = "#7f1d1d";
      ctx.beginPath();
      ctx.ellipse(0, -5, isSinging ? 8.5 : 6.5, isSinging ? 6.5 : 3.8, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();
      ctx.fillStyle = "#ffffff";
      ctx.fillRect(-5.5, -8, 4.5, 4.5);
      ctx.fillRect(1, -8, 4.5, 4.5);
    } else if (chosenOpponent === "tomjerry") {
      ctx.strokeStyle = "#64748b";
      ctx.lineWidth = 6;
      ctx.beginPath();
      ctx.moveTo(-18, 14);
      ctx.quadraticCurveTo(-40, 2, -32, -16);
      ctx.stroke();

      ctx.strokeStyle = "#090d16";
      ctx.lineWidth = 4;
      ctx.fillStyle = "#64748b";
      ctx.beginPath();
      ctx.roundRect(-16, 16, 11, 18, 5);
      ctx.roundRect(5, 16, 11, 18, 5);
      ctx.fill();
      ctx.stroke();

      ctx.fillStyle = "#f8fafc";
      ctx.beginPath();
      ctx.ellipse(-10, 35, 10, 5.5, 0, 0, Math.PI * 2);
      ctx.ellipse(10, 35, 10, 5.5, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();

      ctx.fillStyle = "#64748b";
      ctx.beginPath();
      ctx.roundRect(-22, -14, 44, 34, 12);
      ctx.fill();
      ctx.stroke();
      ctx.fillStyle = "#e2e8f0";
      ctx.beginPath();
      ctx.ellipse(0, 3, 12, 13, 0, 0, Math.PI * 2);
      ctx.fill();

      ctx.fillStyle = "#64748b";
      ctx.beginPath();
      ctx.moveTo(-18, -42); ctx.lineTo(-14, -65); ctx.lineTo(-4, -48); ctx.closePath();
      ctx.moveTo(18, -42); ctx.lineTo(14, -65); ctx.lineTo(4, -48); ctx.closePath();
      ctx.fill();
      ctx.stroke();

      ctx.beginPath();
      ctx.arc(0, -34, 19.5, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();

      ctx.strokeStyle = "#090d16";
      ctx.lineWidth = 1.8;
      ctx.beginPath();
      ctx.moveTo(-16, -28); ctx.lineTo(-30, -30);
      ctx.moveTo(-16, -24); ctx.lineTo(-29, -22);
      ctx.moveTo(16, -28); ctx.lineTo(30, -30);
      ctx.moveTo(16, -24); ctx.lineTo(29, -22);
      ctx.stroke();

      ctx.fillStyle = "#fef08a";
      ctx.strokeStyle = "#090d16";
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.arc(-6, -36, 5.8, 0, Math.PI * 2);
      ctx.arc(7, -36, 5.8, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();
      ctx.fillStyle = "#090d16";
      ctx.beginPath();
      ctx.arc(-5, -36, 2.3, 0, Math.PI * 2);
      ctx.arc(8, -36, 2.3, 0, Math.PI * 2);
      ctx.fill();

      ctx.fillStyle = "#7f1d1d";
      ctx.beginPath();
      ctx.ellipse(1, -22, isSinging ? 6.5 : 4.2, isSinging ? 6 : 2.5, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();

      ctx.save();
      ctx.translate(-42, 20);
      ctx.fillStyle = "#92400e";
      ctx.beginPath();
      ctx.arc(-6, -15, 7, 0, Math.PI * 2);
      ctx.arc(8, -15, 7, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();
      ctx.fillStyle = "#f59e0b";
      ctx.beginPath();
      ctx.arc(-6, -15, 3.5, 0, Math.PI * 2);
      ctx.arc(8, -15, 3.5, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = "#92400e";
      ctx.beginPath();
      ctx.arc(1, -4, 11, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();
      ctx.fillStyle = "#ffffff";
      ctx.beginPath();
      ctx.arc(-2, -6, 3.2, 0, Math.PI * 2);
      ctx.arc(5, -6, 3.2, 0, Math.PI * 2);
      ctx.fill();
      ctx.restore();
    } else {
      ctx.strokeStyle = "#38bdf8";
      ctx.lineWidth = 6;
      ctx.beginPath();
      ctx.moveTo(-18, 12);
      ctx.quadraticCurveTo(-36, 0, -28, -14);
      ctx.stroke();

      ctx.strokeStyle = "#090d16";
      ctx.lineWidth = 4;
      ctx.fillStyle = "#d97706";
      ctx.beginPath();
      ctx.roundRect(-15, 16, 10, 18, 4);
      ctx.roundRect(5, 16, 10, 18, 4);
      ctx.fill();
      ctx.stroke();

      ctx.fillStyle = "#38bdf8";
      ctx.beginPath();
      ctx.ellipse(-10, 35, 9.5, 5.5, 0, 0, Math.PI * 2);
      ctx.ellipse(10, 35, 9.5, 5.5, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();

      ctx.fillStyle = "#fde68a";
      ctx.beginPath();
      ctx.roundRect(-21, -13, 42, 32, 10);
      ctx.fill();
      ctx.stroke();
      ctx.fillStyle = "#92400e";
      ctx.fillRect(-19, -11, 38, 5);
      ctx.fillStyle = "#ef4444";
      ctx.fillRect(-19, 13, 38, 4);

      ctx.fillStyle = "#38bdf8";
      ctx.beginPath();
      ctx.moveTo(-17, -42); ctx.lineTo(-14, -63); ctx.lineTo(-4, -48); ctx.closePath();
      ctx.moveTo(17, -42); ctx.lineTo(14, -63); ctx.lineTo(4, -48); ctx.closePath();
      ctx.fill();
      ctx.stroke();

      ctx.beginPath();
      ctx.ellipse(0, -33, 22, 19.5, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();

      ctx.strokeStyle = "#090d16";
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(-21, -28); ctx.lineTo(-30, -30);
      ctx.moveTo(-21, -23); ctx.lineTo(-29, -22);
      ctx.moveTo(21, -28); ctx.lineTo(30, -30);
      ctx.moveTo(21, -23); ctx.lineTo(29, -22);
      ctx.stroke();

      ctx.fillStyle = "#ffffff";
      ctx.strokeStyle = "#090d16";
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.arc(-8, -35, 7.2, 0, Math.PI * 2);
      ctx.arc(8, -35, 7.2, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();
      ctx.fillStyle = "#090d16";
      ctx.beginPath();
      ctx.arc(-7, -35, 3, 0, Math.PI * 2);
      ctx.arc(9, -35, 3, 0, Math.PI * 2);
      ctx.fill();

      ctx.fillStyle = "#f97316";
      ctx.beginPath();
      ctx.arc(0, -27, 3.2, 0, Math.PI * 2);
      ctx.fill();

      ctx.fillStyle = "#7f1d1d";
      ctx.beginPath();
      ctx.ellipse(0, -19, isSinging ? 6.5 : 4.5, isSinging ? 6 : 2.5, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();
    }

    ctx.strokeStyle = "#090d16";
    ctx.lineWidth = 6;
    ctx.beginPath();
    ctx.moveTo(22, -4);
    ctx.lineTo(32, -16 - armSwing * 0.5);
    ctx.stroke();
    ctx.fillStyle = "#475569";
    ctx.strokeStyle = "#090d16";
    ctx.lineWidth = 2.5;
    ctx.beginPath();
    ctx.arc(34, -19 - armSwing * 0.5, 6.5, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();

    ctx.font = "bold 12px Arial";
    ctx.textAlign = "center";
    ctx.fillStyle = "#f8fafc";
    ctx.strokeStyle = "#090d16";
    ctx.lineWidth = 3;
    ctx.strokeText(OPPONENT_NAMES[chosenOpponent] || "OPONENTE", 0, 58);
    ctx.fillText(OPPONENT_NAMES[chosenOpponent] || "OPONENTE", 0, 58);
    ctx.restore();
  }

  function drawCartoonPlayer(x, y) {
    const pulse = Math.sin(playerPose.anim * Math.PI);
    const motion = getLaneMotion(playerPose.lane, pulse);
    const idleBob = Math.sin(grooveTime + 0.6) * 2.5;
    const isSinging = playerPose.sing > 0.15;
    const armSwing = Math.sin(grooveTime) * 5 + (playerPose.lane === "up" ? -8 * pulse : 0);

    ctx.save();
    ctx.fillStyle = "rgba(0, 0, 0, 0.38)";
    ctx.beginPath();
    ctx.ellipse(x + motion.dx * 0.5, y + 42, 32, 8, 0, 0, Math.PI * 2);
    ctx.fill();

    ctx.translate(x + motion.dx, y + motion.dy - idleBob);
    ctx.rotate(motion.tilt);
    ctx.scale(1, motion.squashY);

    ctx.strokeStyle = "#090d16";
    ctx.lineWidth = 4;
    ctx.fillStyle = "#1d4ed8";
    ctx.beginPath();
    ctx.roundRect(-17, 16, 12, 18, 5);
    ctx.roundRect(5, 16, 12, 18, 5);
    ctx.fill();
    ctx.stroke();

    ctx.fillStyle = "#facc15";
    ctx.beginPath();
    ctx.ellipse(-11, 35, 11.5, 6.5, 0, 0, Math.PI * 2);
    ctx.ellipse(11, 35, 11.5, 6.5, 0, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();

    ctx.fillStyle = "#ef4444";
    ctx.beginPath();
    ctx.roundRect(-24, -15, 48, 36, 12);
    ctx.fill();
    ctx.stroke();
    ctx.fillStyle = "#facc15";
    ctx.beginPath();
    ctx.roundRect(-7, -13, 14, 33, 4);
    ctx.fill();
    ctx.stroke();

    ctx.fillStyle = "#fed7aa";
    ctx.beginPath();
    ctx.arc(0, -34, 20, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();

    ctx.fillStyle = "#1e293b";
    ctx.beginPath();
    ctx.arc(0, -37, 20.5, Math.PI * 1.02, Math.PI * 1.98);
    ctx.lineTo(14, -42);
    ctx.lineTo(4, -36);
    ctx.lineTo(-5, -43);
    ctx.closePath();
    ctx.fill();
    ctx.stroke();

    ctx.strokeStyle = "#38bdf8";
    ctx.lineWidth = 4.5;
    ctx.beginPath();
    ctx.arc(0, -34, 22.5, Math.PI * 1.05, Math.PI * 1.95);
    ctx.stroke();
    ctx.fillStyle = "#0284c7";
    ctx.strokeStyle = "#090d16";
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.roundRect(-27, -41, 8, 15, 4);
    ctx.roundRect(19, -41, 8, 15, 4);
    ctx.fill();
    ctx.stroke();

    ctx.fillStyle = "#ffffff";
    ctx.beginPath();
    ctx.arc(-7, -34, 6, 0, Math.PI * 2);
    ctx.arc(6, -34, 6, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();
    ctx.fillStyle = "#090d16";
    ctx.beginPath();
    ctx.arc(-6, -34, 2.8, 0, Math.PI * 2);
    ctx.arc(7, -34, 2.8, 0, Math.PI * 2);
    ctx.fill();

    ctx.fillStyle = "#7f1d1d";
    ctx.beginPath();
    ctx.ellipse(-1, -21, isSinging ? 6.5 : 4.5, isSinging ? 7 : 2.8, 0, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();

    ctx.strokeStyle = "#090d16";
    ctx.lineWidth = 6;
    ctx.beginPath();
    ctx.moveTo(-21, -5);
    ctx.lineTo(-31, -18 - armSwing * 0.5);
    ctx.stroke();
    ctx.fillStyle = "#475569";
    ctx.strokeStyle = "#090d16";
    ctx.lineWidth = 2.5;
    ctx.beginPath();
    ctx.arc(-33, -21 - armSwing * 0.5, 6.5, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();

    ctx.font = "bold 12px Arial";
    ctx.textAlign = "center";
    ctx.fillStyle = "#4ade80";
    ctx.strokeStyle = "#090d16";
    ctx.lineWidth = 3;
    ctx.strokeText("VOCÊ (SETINHAS)", 0, 58);
    ctx.fillText("VOCÊ (SETINHAS)", 0, 58);
    ctx.restore();
  }

  function draw() {
    drawOpponentBackground();

    ctx.fillStyle = "rgba(11, 15, 25, 0.88)";
    ctx.fillRect(TRACK_X, 0, TRACK_W, H);
    ctx.strokeStyle = "rgba(148, 163, 184, 0.25)";
    ctx.lineWidth = 2;
    ctx.strokeRect(TRACK_X, 0, TRACK_W, H);

    LANES.forEach((lane, idx) => {
      const lx = TRACK_X + idx * LANE_W;
      const cx = lx + LANE_W / 2;

      ctx.strokeStyle = "rgba(148, 163, 184, 0.14)";
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.moveTo(lx, 0);
      ctx.lineTo(lx, H);
      ctx.stroke();

      if (playerPose.lane === lane && playerPose.flash > 0) {
        ctx.fillStyle = `rgba(255, 255, 255, ${(playerPose.flash * 0.18).toFixed(3)})`;
        ctx.fillRect(lx, 0, LANE_W, H);
      }

      ctx.save();
      ctx.beginPath();
      ctx.arc(cx, TARGET_Y, 24, 0, Math.PI * 2);
      ctx.fillStyle = "rgba(15, 23, 42, 0.9)";
      ctx.fill();
      ctx.lineWidth = 2.5;
      ctx.strokeStyle = COLORS[lane];
      ctx.stroke();
      ctx.restore();

      drawArrowShape(cx, TARGET_Y, 13, lane, "rgba(15, 23, 42, 0.92)", COLORS[lane]);
    });

    ctx.save();
    ctx.strokeStyle = "#f8fafc";
    ctx.lineWidth = 2;
    ctx.setLineDash([7, 5]);
    ctx.beginPath();
    ctx.moveTo(TRACK_X, TARGET_Y);
    ctx.lineTo(TRACK_X + TRACK_W, TARGET_Y);
    ctx.stroke();
    ctx.restore();

    for (const n of activeNotes) {
      const col = n.singer === "player" ? COLORS[n.lane] : "#c084fc";
      ctx.save();
      ctx.beginPath();
      ctx.arc(n.x, n.y, 23, 0, Math.PI * 2);
      ctx.fillStyle = n.singer === "player" ? "rgba(255, 255, 255, 0.96)" : "rgba(30, 20, 55, 0.92)";
      ctx.fill();
      ctx.lineWidth = 3;
      ctx.strokeStyle = col;
      ctx.stroke();
      ctx.restore();

      drawArrowShape(
        n.x,
        n.y,
        13,
        n.lane,
        col,
        n.singer === "player" ? "#0f172a" : "#f8fafc"
      );
    }

    for (const fx of effects) {
      ctx.save();
      ctx.globalAlpha = Math.max(0, fx.alpha);
      ctx.font = "bold 14px Arial";
      ctx.textAlign = "center";
      ctx.fillStyle = fx.color;
      ctx.fillText(fx.text, fx.x, fx.y);
      ctx.restore();
    }

    drawCartoonOpponent(115, H - 128);
    drawCartoonPlayer(W - 115, H - 128);

    if (yourTurnBanner > 0 && gameState === "playing") {
      const alpha = Math.min(1, yourTurnBanner * 2.2);
      const scale = 1 + Math.sin(yourTurnBanner * 12) * 0.05;
      ctx.save();
      ctx.globalAlpha = alpha;
      ctx.translate(W / 2, H / 2 - 20);
      ctx.scale(scale, scale);

      ctx.fillStyle = "rgba(15, 23, 42, 0.92)";
      ctx.strokeStyle = "#4ade80";
      ctx.lineWidth = 4;
      ctx.beginPath();
      ctx.roundRect(-122, -32, 244, 64, 16);
      ctx.fill();
      ctx.stroke();

      ctx.font = "900 32px Arial";
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      ctx.fillStyle = "#facc15";
      ctx.fillText("SUA VEZ!", 0, 2);
      ctx.restore();
    }
  }

  function loop(now) {
    const dtSec = Math.min(0.05, Math.max(0.001, (now - lastFrameTime) / 1000));
    lastFrameTime = now;

    update(now, dtSec);
    draw();

    if (gameState === "playing") {
      animId = requestAnimationFrame(loop);
    }
  }

  startBtn.addEventListener("click", startGame);
  pauseBtn.addEventListener("click", pauseGame);
  resumeBtn.addEventListener("click", resumeGame);
  chooseOpponentBtn.addEventListener("click", returnToMenu);
  pauseRestartBtn.addEventListener("click", startGame);
  restartBtn.addEventListener("click", returnToMenu);
  updateHUD();
  draw();
</script>
</body>
</html>
"""

components.html(GAME_HTML, height=640, scrolling=False)
