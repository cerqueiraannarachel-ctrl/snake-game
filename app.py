import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Jogo da Cobrinha", page_icon="🐍", layout="centered")

st.title("🐍 Jogo da Cobrinha")
st.caption("Mova o mouse (ou toque e arraste no celular) para guiar a cobrinha. "
           "Coma as frutas e não bata em você mesma!")

GAME_HTML = """
<!DOCTYPE html>
<html lang="pt-br">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    font-family: 'Segoe UI', Arial, sans-serif;
    display: flex; flex-direction: column; align-items: center;
    background: transparent; user-select: none;
  }
  #placar {
    font-size: 24px; font-weight: bold; margin: 8px 0;
    color: #2e7d32;
  }
  #wrap { position: relative; }
  canvas {
    background: #1b1f2a; border-radius: 12px;
    box-shadow: 0 4px 16px rgba(0,0,0,.35);
    touch-action: none; display: block; cursor: crosshair;
  }
  #overlay {
    position: absolute; inset: 0; display: none;
    flex-direction: column; justify-content: center; align-items: center;
    background: rgba(0,0,0,.75); border-radius: 12px; color: #fff;
  }
  #overlay h2 { font-size: 36px; color: #ff5252; margin-bottom: 10px; }
  #overlay p  { font-size: 22px; margin-bottom: 20px; }
  #btn {
    padding: 12px 28px; font-size: 18px; font-weight: bold;
    border: none; border-radius: 8px; cursor: pointer;
    background: #43a047; color: #fff;
  }
  #btn:hover { background: #2e7d32; }
</style>
</head>
<body>
  <div id="placar">Placar: 0</div>
  <div id="wrap">
    <canvas id="tela"></canvas>
    <div id="overlay">
      <h2>FIM DE JOGO</h2>
      <p id="final">Placar final: 0</p>
      <button id="btn">🔄 Reiniciar</button>
    </div>
  </div>

<script>
  const canvas  = document.getElementById("tela");
  const ctx     = canvas.getContext("2d");
  const placar  = document.getElementById("placar");
  const overlay = document.getElementById("overlay");
  const finalTx = document.getElementById("final");
  const btn     = document.getElementById("btn");

  const CELULAS = 20;                       // grade 20x20
  const tamanho = Math.min(window.innerWidth - 20, 500);
  canvas.width = canvas.height = tamanho;
  const C = tamanho / CELULAS;              // tamanho de cada célula

  const FRUTAS = ["🍎","🍌","🍇","🍓","🍒","🍍","🥝","🍉","🍑","🍋"];
  const VEL_INICIAL = 200;                  // ms por passo (lento no início)
  const VEL_MINIMA  = 60;                   // limite de velocidade máxima
  const ACELERACAO  = 8;                    // ms a menos por fruta

  let cobra, dir, fruta, frutaIdx, pontos, velocidade, alvo, rodando, timer;

  function iniciar() {
    cobra = [{x:10,y:10},{x:9,y:10},{x:8,y:10}];
    dir = {x:1, y:0};
    pontos = 0;
    velocidade = VEL_INICIAL;
    frutaIdx = 0;
    alvo = null;
    rodando = true;
    placar.textContent = "Placar: 0";
    overlay.style.display = "none";
    novaFruta();
    clearTimeout(timer);
    loop();
  }

  function novaFruta() {
    let p;
    do {
      p = { x: Math.floor(Math.random()*CELULAS),
            y: Math.floor(Math.random()*CELULAS) };
    } while (cobra.some(s => s.x === p.x && s.y === p.y));
    fruta = p;
  }

  // Converte posição do mouse/toque em célula da grade
  function atualizarAlvo(clientX, clientY) {
    const r = canvas.getBoundingClientRect();
    alvo = {
      x: Math.floor((clientX - r.left) / C),
      y: Math.floor((clientY - r.top)  / C)
    };
  }

  canvas.addEventListener("mousemove", e => atualizarAlvo(e.clientX, e.clientY));
  canvas.addEventListener("touchstart", e => {
    e.preventDefault();
    const t = e.touches[0]; atualizarAlvo(t.clientX, t.clientY);
  }, {passive:false});
  canvas.addEventListener("touchmove", e => {
    e.preventDefault();
    const t = e.touches[0]; atualizarAlvo(t.clientX, t.clientY);
  }, {passive:false});

  // Escolhe a direção da cabeça rumo ao ponteiro (sem dar ré)
  function decidirDirecao() {
    if (!alvo) return;
    const cab = cobra[0];
    const dx = alvo.x - cab.x, dy = alvo.y - cab.y;
    if (dx === 0 && dy === 0) return;

    const horiz = {x: Math.sign(dx), y: 0};
    const vert  = {x: 0, y: Math.sign(dy)};
    const prim = Math.abs(dx) >= Math.abs(dy) ? horiz : vert;
    const sec  = prim === horiz ? vert : horiz;

    const valida = d => (d.x !== 0 || d.y !== 0) &&
                        !(d.x === -dir.x && d.y === -dir.y);
    if (valida(prim)) dir = prim;
    else if (valida(sec)) dir = sec;
  }

  function passo() {
    decidirDirecao();
    // Sem obstáculos: a cobrinha atravessa as bordas
    const cab = {
      x: (cobra[0].x + dir.x + CELULAS) % CELULAS,
      y: (cobra[0].y + dir.y + CELULAS) % CELULAS
    };

    const comeu = cab.x === fruta.x && cab.y === fruta.y;
    const corpo = comeu ? cobra : cobra.slice(0, -1);

    if (corpo.some(s => s.x === cab.x && s.y === cab.y)) {
      fimDeJogo();
      return;
    }

    cobra.unshift(cab);
    if (comeu) {
      pontos++;
      placar.textContent = "Placar: " + pontos;
      velocidade = Math.max(VEL_MINIMA, velocidade - ACELERACAO);
      frutaIdx = (frutaIdx + 1) % FRUTAS.length;   // troca a fruta
      novaFruta();
    } else {
      cobra.pop();
    }
  }

  function desenhar() {
    ctx.clearRect(0, 0, tamanho, tamanho);

    // fruta
    ctx.font = (C * 0.9) + "px serif";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText(FRUTAS[frutaIdx], fruta.x*C + C/2, fruta.y*C + C/2 + 1);

    // cobra
    cobra.forEach((s, i) => {
      ctx.fillStyle = i === 0 ? "#76ff03" : (i % 2 ? "#43a047" : "#4caf50");
      ctx.beginPath();
      ctx.roundRect(s.x*C + 1, s.y*C + 1, C - 2, C - 2, C/4);
      ctx.fill();
    });

    // olhos
    const h = cobra[0];
    ctx.fillStyle = "#000";
    const ox = dir.y !== 0 ? C/4 : 0, oy = dir.x !== 0 ? C/4 : 0;
    [[-1],[1]].forEach(([k]) => {
      ctx.beginPath();
      ctx.arc(h.x*C + C/2 + dir.x*C/5 + k*ox,
              h.y*C + C/2 + dir.y*C/5 + k*oy, C/9, 0, Math.PI*2);
      ctx.fill();
    });
  }

  function loop() {
    if (!rodando) return;
    passo();
    if (rodando) {
      desenhar();
      timer = setTimeout(loop, velocidade);
    }
  }

  function fimDeJogo() {
    rodando = false;
    desenhar();
    finalTx.textContent = "Placar final: " + pontos;
    overlay.style.display = "flex";
  }

  btn.addEventListener("click", iniciar);
  btn.addEventListener("touchend", e => { e.preventDefault(); iniciar(); });

  iniciar();
</script>
</body>
</html>
"""

components.html(GAME_HTML, height=600, scrolling=False)
