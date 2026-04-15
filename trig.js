/* TrigExplorer — all three visualisation panels */
'use strict';

// ── Shared helpers ──────────────────────────────────────────────────────────

const DPR = window.devicePixelRatio || 1;

function setupCanvas(canvas, cssW, cssH) {
  canvas.width  = cssW * DPR;
  canvas.height = cssH * DPR;
  canvas.style.width  = cssW + 'px';
  canvas.style.height = cssH + 'px';
  const ctx = canvas.getContext('2d');
  ctx.scale(DPR, DPR);
  return ctx;
}

const SIN_COLOR   = '#e05561';
const COS_COLOR   = '#4ea8de';
const TAN_COLOR   = '#61c454';
const ANGLE_COLOR = '#f0c040';
const SUM_COLOR   = '#c792ea';
const TEXT_COLOR  = '#c9d1d9';
const MUTED       = '#484f58';
const PANEL_BG    = '#161b22';

// ── Tab switching ───────────────────────────────────────────────────────────

document.querySelectorAll('.tab-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
    document.querySelectorAll('.panel').forEach(p => p.classList.remove('active'));
    btn.classList.add('active');
    document.getElementById('tab-' + btn.dataset.tab).classList.add('active');
  });
});

// ═══════════════════════════════════════════════════════════════════════════
// 1 · UNIT CIRCLE
// ═══════════════════════════════════════════════════════════════════════════

(function initCircle() {
  const canvas = document.getElementById('circleCanvas');
  const W = 600, H = 600;
  const ctx = setupCanvas(canvas, W, H);

  const cx = W / 2, cy = H / 2;
  const R  = 205;

  function drawGrid() {
    ctx.strokeStyle = '#21262d';
    ctx.lineWidth = 0.5;
    for (let v = -1; v <= 1; v += 0.5) {
      const px = cx + v * R, py = cy + v * R;
      ctx.beginPath(); ctx.moveTo(px, 0); ctx.lineTo(px, H); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(0, py); ctx.lineTo(W, py); ctx.stroke();
    }
  }

  function drawStatic() {
    // axes
    ctx.beginPath();
    ctx.moveTo(cx - R - 24, cy); ctx.lineTo(cx + R + 24, cy);
    ctx.moveTo(cx, cy - R - 24); ctx.lineTo(cx, cy + R + 24);
    ctx.strokeStyle = '#333'; ctx.lineWidth = 0.7; ctx.stroke();

    // circle
    ctx.beginPath();
    ctx.arc(cx, cy, R, 0, 2 * Math.PI);
    ctx.strokeStyle = '#444'; ctx.lineWidth = 1.2; ctx.stroke();

    // axis labels
    ctx.fillStyle = MUTED; ctx.font = '11px Inter, sans-serif';
    ctx.fillText('1',  cx + R + 6, cy + 14);
    ctx.fillText('-1', cx - R - 20, cy + 14);
    ctx.fillText('1',  cx + 5, cy - R - 8);
    ctx.fillText('-1', cx + 5, cy + R + 16);
  }

  function draw(angle) {
    const sin = Math.sin(angle);
    const cos = Math.cos(angle);
    const tan = Math.tan(angle);
    const deg = angle * (180 / Math.PI);

    const px = cx + R * cos;
    const py = cy - R * sin;

    ctx.clearRect(0, 0, W, H);
    drawGrid();
    drawStatic();

    // ── Cosine projection (horizontal) ──
    ctx.beginPath();
    ctx.moveTo(cx, cy);
    ctx.lineTo(px, cy);
    ctx.strokeStyle = COS_COLOR; ctx.lineWidth = 3; ctx.stroke();

    // ── Sine projection (vertical) ──
    ctx.beginPath();
    ctx.moveTo(px, cy);
    ctx.lineTo(px, py);
    ctx.strokeStyle = SIN_COLOR; ctx.lineWidth = 3; ctx.stroke();

    // ── Tangent line ──
    if (isFinite(tan) && Math.abs(tan) < 40) {
      const tx = cx + R;
      const ty = cy - R * tan;
      ctx.beginPath();
      ctx.moveTo(px, py);
      ctx.lineTo(tx, ty);
      ctx.strokeStyle = TAN_COLOR; ctx.lineWidth = 2.5; ctx.stroke();

      // dashed base
      ctx.beginPath();
      ctx.moveTo(px, cy);
      ctx.lineTo(tx, cy);
      ctx.setLineDash([4, 4]);
      ctx.strokeStyle = TAN_COLOR; ctx.lineWidth = 1; ctx.stroke();
      ctx.setLineDash([]);
    }

    // ── Radius line ──
    ctx.beginPath();
    ctx.moveTo(cx, cy);
    ctx.lineTo(px, py);
    ctx.strokeStyle = '#bbb'; ctx.lineWidth = 2; ctx.stroke();

    // ── Angle arc ──
    ctx.beginPath();
    ctx.arc(cx, cy, 38, 0, -angle, angle >= 0 ? true : false);
    ctx.strokeStyle = ANGLE_COLOR; ctx.lineWidth = 2; ctx.stroke();

    // ── Labels ──
    ctx.font = '13px Inter, sans-serif';

    const mid = angle / 2;
    ctx.fillStyle = ANGLE_COLOR;
    ctx.fillText('θ', cx + 50 * Math.cos(mid) - 5, cy - 50 * Math.sin(mid) + 5);

    ctx.fillStyle = SIN_COLOR;
    ctx.fillText('sin', px + 6, cy + (py - cy) / 2 + 4);

    ctx.fillStyle = COS_COLOR;
    ctx.fillText('cos', cx + (px - cx) / 2 - 12, cy + 18);

    if (isFinite(tan) && Math.abs(tan) < 40) {
      ctx.fillStyle = TAN_COLOR;
      ctx.fillText('tan', cx + R + 5, cy - R * tan / 2 + 4);
    }

    // ── Point on circle ──
    ctx.beginPath();
    ctx.arc(px, py, 5.5, 0, 2 * Math.PI);
    ctx.fillStyle = '#fff'; ctx.fill();
    ctx.strokeStyle = '#aaa'; ctx.lineWidth = 1.5; ctx.stroke();

    // ── Coordinate label ──
    ctx.fillStyle = TEXT_COLOR; ctx.font = '11px JetBrains Mono, monospace';
    ctx.fillText(`(${cos.toFixed(2)}, ${sin.toFixed(2)})`, px + 9, py - 9);

    // ── Update stat cards ──
    document.getElementById('sinVal').textContent = sin.toFixed(4);
    document.getElementById('cosVal').textContent = cos.toFixed(4);
    document.getElementById('tanVal').textContent = isFinite(tan) ? tan.toFixed(4) : '∞';
    document.getElementById('degVal').textContent = deg.toFixed(1) + '°';
  }

  // Initial state (θ = 0)
  draw(0);

  canvas.addEventListener('mousemove', e => {
    const rect = canvas.getBoundingClientRect();
    const dx = (e.clientX - rect.left) - cx;
    const dy = cy - (e.clientY - rect.top);
    let angle = Math.atan2(dy, dx);
    if (angle < 0) angle += 2 * Math.PI;
    draw(angle);
  });
})();

// ═══════════════════════════════════════════════════════════════════════════
// 2 · WAVE PLOTTER
// ═══════════════════════════════════════════════════════════════════════════

(function initWaves() {
  const canvas = document.getElementById('waveCanvas');
  const W = 660, H = 320;
  const ctx = setupCanvas(canvas, W, H);

  const PADDING = { top: 24, bottom: 32, left: 40, right: 18 };
  const plotW = W - PADDING.left - PADDING.right;
  const plotH = H - PADDING.top - PADDING.bottom;
  const midY  = PADDING.top + plotH / 2;

  function xToCanvas(x) { return PADDING.left + (x / (2 * Math.PI)) * plotW; }
  function yToCanvas(y) { return midY - y * (plotH / 2) * 0.82; }

  const N = 400;
  const xs = Array.from({ length: N }, (_, i) => (i / (N - 1)) * 2 * Math.PI);

  function getParams() {
    return {
      w1: { A: +w1A.value, f: +w1F.value, p: +w1P.value * Math.PI / 180 },
      w2: { A: +w2A.value, f: +w2F.value, p: +w2P.value * Math.PI / 180 },
    };
  }

  function drawAxes() {
    ctx.strokeStyle = '#333'; ctx.lineWidth = 0.5;
    // horizontal gridlines
    [-1, -0.5, 0, 0.5, 1].forEach(v => {
      const y = yToCanvas(v);
      ctx.beginPath(); ctx.moveTo(PADDING.left, y); ctx.lineTo(PADDING.left + plotW, y); ctx.stroke();
      if (v !== 0) {
        ctx.fillStyle = MUTED; ctx.font = '10px JetBrains Mono, monospace';
        ctx.fillText(v.toString(), 2, y + 4);
      }
    });
    // x-axis
    ctx.strokeStyle = '#444'; ctx.lineWidth = 0.8;
    ctx.beginPath();
    ctx.moveTo(PADDING.left, midY); ctx.lineTo(PADDING.left + plotW, midY); ctx.stroke();

    // x tick labels
    [[0,'0'],[Math.PI/2,'π/2'],[Math.PI,'π'],[3*Math.PI/2,'3π/2'],[2*Math.PI,'2π']].forEach(([v, lbl]) => {
      const x = xToCanvas(v);
      ctx.fillStyle = MUTED; ctx.font = '10px Inter, sans-serif';
      ctx.fillText(lbl, x - 8, H - 6);
    });
  }

  function drawCurve(ys, color, lw = 2) {
    ctx.beginPath();
    xs.forEach((x, i) => {
      const cx2 = xToCanvas(x), cy2 = yToCanvas(ys[i]);
      i === 0 ? ctx.moveTo(cx2, cy2) : ctx.lineTo(cx2, cy2);
    });
    ctx.strokeStyle = color; ctx.lineWidth = lw; ctx.stroke();
  }

  function render() {
    const { w1, w2 } = getParams();
    const y1 = xs.map(x => w1.A * Math.sin(w1.f * x + w1.p));
    const y2 = xs.map(x => w2.A * Math.sin(w2.f * x + w2.p));
    const yS = y1.map((v, i) => v + y2[i]);

    ctx.clearRect(0, 0, W, H);
    drawAxes();
    drawCurve(yS, SUM_COLOR, 2.5);
    drawCurve(y1, SIN_COLOR, 2);
    drawCurve(y2, COS_COLOR, 2);
  }

  // Slider wiring
  function wire(id, displayId, fmt) {
    const el = document.getElementById(id);
    const dsp = document.getElementById(displayId);
    el.addEventListener('input', () => { dsp.textContent = fmt(el.value); render(); });
  }

  wire('w1A', 'w1AVal',  v => (+v).toFixed(2));
  wire('w1F', 'w1FVal',  v => (+v).toFixed(2));
  wire('w1P', 'w1PVal',  v => v + '°');
  wire('w2A', 'w2AVal',  v => (+v).toFixed(2));
  wire('w2F', 'w2FVal',  v => (+v).toFixed(2));
  wire('w2P', 'w2PVal',  v => v + '°');

  const [w1A, w1F, w1P, w2A, w2F, w2P] = ['w1A','w1F','w1P','w2A','w2F','w2P'].map(
    id => document.getElementById(id)
  );

  render();
})();

// ═══════════════════════════════════════════════════════════════════════════
// 3 · FOURIER SERIES
// ═══════════════════════════════════════════════════════════════════════════

(function initFourier() {
  const canvas = document.getElementById('fourierCanvas');
  const W = 660, H = 320;
  const ctx = setupCanvas(canvas, W, H);

  const PADDING = { top: 24, bottom: 32, left: 40, right: 18 };
  const plotW = W - PADDING.left - PADDING.right;
  const plotH = H - PADDING.top - PADDING.bottom;
  const midY  = PADDING.top + plotH / 2;

  const N  = 600;
  const ts = Array.from({ length: N }, (_, i) => -Math.PI + (i / (N - 1)) * 2 * Math.PI);

  function xToCanvas(t) { return PADDING.left + ((t + Math.PI) / (2 * Math.PI)) * plotW; }
  function yToCanvas(y) { return midY - y * (plotH / 2) * 0.82; }

  function drawAxes() {
    ctx.strokeStyle = '#333'; ctx.lineWidth = 0.5;
    [-1, -0.5, 0, 0.5, 1].forEach(v => {
      const y = yToCanvas(v);
      ctx.beginPath(); ctx.moveTo(PADDING.left, y); ctx.lineTo(PADDING.left + plotW, y); ctx.stroke();
      if (v !== 0) {
        ctx.fillStyle = MUTED; ctx.font = '10px JetBrains Mono, monospace';
        ctx.fillText(v.toString(), 2, y + 4);
      }
    });
    ctx.strokeStyle = '#444'; ctx.lineWidth = 0.8;
    ctx.beginPath();
    ctx.moveTo(PADDING.left, midY); ctx.lineTo(PADDING.left + plotW, midY); ctx.stroke();

    [['-π', -Math.PI],['−π/2', -Math.PI/2],['0', 0],['π/2', Math.PI/2],['π', Math.PI]].forEach(([lbl, v]) => {
      const x = xToCanvas(v);
      ctx.fillStyle = MUTED; ctx.font = '10px Inter, sans-serif';
      ctx.fillText(lbl, x - 8, H - 6);
    });
  }

  function drawCurve(ys, color, lw, dash = []) {
    ctx.beginPath();
    ctx.setLineDash(dash);
    ts.forEach((t, i) => {
      const cx2 = xToCanvas(t), cy2 = yToCanvas(ys[i]);
      i === 0 ? ctx.moveTo(cx2, cy2) : ctx.lineTo(cx2, cy2);
    });
    ctx.strokeStyle = color; ctx.lineWidth = lw; ctx.stroke();
    ctx.setLineDash([]);
  }

  function targetWave(type) {
    if (type === 'square')   return ts.map(t => Math.sign(Math.sin(t)));
    if (type === 'sawtooth') return ts.map(t => t / Math.PI);
    // triangle
    return ts.map(t => (2 / Math.PI) * Math.asin(Math.sin(t)));
  }

  function fourierApprox(type, n) {
    const acc = new Float64Array(N);
    if (type === 'square') {
      for (let k = 1; k <= 2 * n - 1; k += 2) {
        ts.forEach((t, i) => { acc[i] += (4 / (Math.PI * k)) * Math.sin(k * t); });
      }
    } else if (type === 'sawtooth') {
      for (let k = 1; k <= n; k++) {
        const coeff = 2 * (k % 2 === 1 ? 1 : -1) / (Math.PI * k);
        ts.forEach((t, i) => { acc[i] += coeff * Math.sin(k * t); });
      }
    } else { // triangle
      for (let k = 1; k <= 2 * n - 1; k += 2) {
        const idx = (k - 1) / 2;
        const coeff = (8 / (Math.PI * Math.PI * k * k)) * (idx % 2 === 0 ? 1 : -1);
        ts.forEach((t, i) => { acc[i] += coeff * Math.sin(k * t); });
      }
    }
    return acc;
  }

  let currentWave = 'square';

  function render() {
    const n = +document.getElementById('fourierN').value;
    const target = targetWave(currentWave);
    const approx  = fourierApprox(currentWave, n);

    ctx.clearRect(0, 0, W, H);
    drawAxes();
    drawCurve(Array.from(target), '#3a4048', 1.5, [6, 4]);
    drawCurve(Array.from(approx),  COS_COLOR, 2.2);

    // term count badge
    ctx.fillStyle = TEXT_COLOR; ctx.font = '11px Inter, sans-serif';
    const termWord = n === 1 ? 'term' : 'terms';
    ctx.fillText(`${n} ${termWord}`, PADDING.left + 8, PADDING.top + 16);
  }

  // Waveform buttons
  document.querySelectorAll('.wave-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('.wave-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      currentWave = btn.dataset.wave;
      render();
    });
  });

  // Terms slider
  const slider = document.getElementById('fourierN');
  const display = document.getElementById('fourierNVal');
  slider.addEventListener('input', () => { display.textContent = slider.value; render(); });

  render();
})();
