/**
 * Strawberry's core: a drawn strawberry that takes the orb's place in the HUD.
 *
 * Plain canvas 2D, no WebGL. It reacts to the same states as the neural orb
 * (see orbStates.ts): it breathes when idle, hops on the wake word, sends out
 * rings as you talk, makes its seeds shimmer while it thinks (faster the harder
 * the question), spins its leaves while a tool runs, squashes with its voice,
 * sparkles when done and shakes grey on an error.
 */

import type { OrbState } from './orbStates';

export type StrawberryFrame = {
  t: number; // seconds
  state: OrbState;
  stateAge: number; // seconds in this state
  amp: number; // 0..1 voice level while speaking
  listen: number; // 0..1 mic level while listening
  glow: string; // accent colour for the halo, any CSS colour
};

type Seed = { u: number; v: number; phase: number };

const EFFORT: Partial<Record<OrbState, number>> = { easy: 1, normal: 2, hard: 3.5 };

/** Seeds laid out in staggered rows across the body, in body-space (u: -1..1 across, v: 0 top .. 1 tip). */
function makeSeeds(): Seed[] {
  const seeds: Seed[] = [];
  const rows = 7;
  for (let r = 0; r < rows; r++) {
    const v = 0.16 + (r / (rows - 1)) * 0.72;
    const across = Math.max(2, Math.round(7 * halfWidth(v)));
    for (let i = 0; i < across; i++) {
      const u = ((i + (r % 2 ? 0.5 : 0.25)) / across) * 2 - 1;
      if (Math.abs(u) > 0.92) continue;
      seeds.push({ u, v, phase: (r * 7 + i * 13) % 17 / 17 });
    }
  }
  return seeds;
}

/** Half-width of the body at height v (0 top, 1 tip), as a share of the full half-width. */
function halfWidth(v: number): number {
  // Wide shoulders near the top, rounding off to a soft point at the tip.
  const shoulder = Math.sin(Math.min(1, v * 3.2 + 0.25) * Math.PI / 2);
  return shoulder * Math.pow(1 - v, 0.55);
}

function bodyPath(g: CanvasRenderingContext2D, w: number, h: number): void {
  // w: half-width, h: height. Top edge at y=0, tip at y=h.
  g.beginPath();
  g.moveTo(0, h);
  g.bezierCurveTo(w * 0.55, h * 0.98, w * 1.08, h * 0.55, w * 0.98, h * 0.22);
  g.bezierCurveTo(w * 0.92, h * 0.02, w * 0.45, -h * 0.04, 0, h * 0.04);
  g.bezierCurveTo(-w * 0.45, -h * 0.04, -w * 0.92, h * 0.02, -w * 0.98, h * 0.22);
  g.bezierCurveTo(-w * 1.08, h * 0.55, -w * 0.55, h * 0.98, 0, h);
  g.closePath();
}

function leaf(g: CanvasRenderingContext2D, len: number, wid: number): void {
  g.beginPath();
  g.moveTo(0, 0);
  g.quadraticCurveTo(wid, len * 0.45, 0, len);
  g.quadraticCurveTo(-wid, len * 0.45, 0, 0);
  g.closePath();
}

export class StrawberryCore {
  private seeds = makeSeeds();
  private leafSpin = 0;
  private lastT = 0;

  /** Draw one frame centred at (c, c) in a canvas `size` CSS pixels wide. */
  draw(g: CanvasRenderingContext2D, size: number, f: StrawberryFrame): void {
    const dt = this.lastT ? Math.min(0.1, f.t - this.lastT) : 0;
    this.lastT = f.t;
    const c = size / 2;
    const s = f.state;
    const effort = EFFORT[s] ?? 0;
    const thinking = effort > 0 || s === 'tool';

    // Body motion: breathe, hop on wake, squash with the voice, shake on error.
    const breathe = 1 + 0.025 * Math.sin(f.t * (thinking ? 3 : 1.6));
    const hop = s === 'wake' ? Math.sin(Math.min(1, f.stateAge / 0.5) * Math.PI) : 0;
    const squash = s === 'speak' ? f.amp * 0.12 : 0;
    const shake = s === 'error' ? Math.sin(f.t * 45) * 6 * Math.max(0, 1 - f.stateAge / 0.8) : 0;
    const sway = Math.sin(f.t * 0.7) * (thinking ? 0.03 + effort * 0.015 : 0.04);

    const W = size * 0.2 * breathe * (1 + squash);
    const H = size * 0.42 * breathe * (1 - squash * 0.7);
    const top = c - H * 0.42 - hop * size * 0.05;

    g.save();
    g.clearRect(0, 0, size, size);

    // Halo: brighter while active, rings travel out while listening.
    const halo = s === 'idle' ? 0.25 : s === 'error' ? 0.15 : 0.45 + 0.4 * (f.amp + f.listen) + (s === 'success' ? 0.3 : 0);
    const hg = g.createRadialGradient(c, c, size * 0.08, c, c, size * 0.48);
    hg.addColorStop(0, withAlpha(f.glow, 0.35 * halo));
    hg.addColorStop(1, withAlpha(f.glow, 0));
    g.fillStyle = hg;
    g.fillRect(0, 0, size, size);
    if (s === 'listen' || s === 'wake') {
      for (let i = 0; i < 3; i++) {
        const k = (f.t * 0.6 + i / 3) % 1;
        g.beginPath();
        g.arc(c, c, size * (0.24 + k * 0.22), 0, Math.PI * 2);
        g.strokeStyle = withAlpha(f.glow, (1 - k) * (0.25 + f.listen * 0.6));
        g.lineWidth = 2;
        g.stroke();
      }
    }

    g.translate(c + shake, top);
    g.rotate(sway);

    // Body.
    const grey = s === 'error' ? Math.max(0, 1 - f.stateAge / 2.6) : 0;
    const bg = g.createRadialGradient(-W * 0.35, H * 0.3, W * 0.1, 0, H * 0.45, H * 0.75);
    bg.addColorStop(0, mix('#ff6b7a', '#8a8a8a', grey));
    bg.addColorStop(0.45, mix('#e8253c', '#6c6c6c', grey));
    bg.addColorStop(1, mix('#8e0f22', '#3a3a3a', grey));
    bodyPath(g, W, H);
    g.fillStyle = bg;
    g.shadowColor = withAlpha(f.glow, 0.6 * halo);
    g.shadowBlur = size * 0.05;
    g.fill();
    g.shadowBlur = 0;

    // Shine.
    g.save();
    g.beginPath();
    g.ellipse(-W * 0.42, H * 0.3, W * 0.14, H * 0.16, -0.35, 0, Math.PI * 2);
    g.fillStyle = 'rgba(255,255,255,0.18)';
    g.fill();
    g.restore();

    // Seeds: shimmer in a wave while thinking, faster with effort; twinkle with the voice.
    for (const seed of this.seeds) {
      const x = seed.u * W * halfWidth(seed.v) * 0.85;
      const y = seed.v * H;
      let lit = 0.15;
      if (thinking) lit = 0.5 + 0.5 * Math.sin(f.t * (2 + effort * 2.2) - seed.v * 9 + seed.phase * 2);
      else if (s === 'speak') lit = 0.2 + f.amp * (0.5 + 0.5 * Math.sin(f.t * 12 + seed.phase * 6));
      else if (s === 'success') lit = 0.6 + 0.4 * Math.sin(f.t * 10 + seed.phase * 6);
      const r = size * 0.0075;
      g.save();
      g.translate(x, y);
      g.rotate(seed.u * 0.6);
      g.beginPath();
      g.ellipse(0, 0, r * 0.75, r * 1.25, 0, 0, Math.PI * 2);
      g.fillStyle = mix('#f4d35e', '#b0b0b0', grey);
      g.shadowColor = '#fff3b0';
      g.shadowBlur = lit * size * 0.02;
      g.globalAlpha = 0.65 + 0.35 * lit;
      g.fill();
      g.restore();
    }

    // Leaves: spin while a tool runs, flutter with the voice.
    const spinRate = s === 'tool' ? 4 : thinking ? 0.6 : 0;
    this.leafSpin += spinRate * dt;
    const flutter = Math.sin(f.t * 8) * 0.06 * (s === 'speak' ? f.amp * 3 : 0.3);
    g.save();
    g.translate(0, H * 0.05);
    g.scale(1, 0.42); // the calyx lies flat on top, seen from slightly above
    const leaves = 6;
    for (let i = 0; i < leaves; i++) {
      const a = this.leafSpin + (i / leaves) * Math.PI * 2 + flutter;
      g.save();
      g.rotate(a);
      leaf(g, W * 0.95, W * 0.26);
      const lg = g.createLinearGradient(0, 0, 0, W * 0.95);
      lg.addColorStop(0, mix('#2f9e44', '#777777', grey));
      lg.addColorStop(1, mix('#69db7c', '#999999', grey));
      g.fillStyle = lg;
      g.fill();
      g.restore();
    }
    g.restore();

    // Stem.
    g.beginPath();
    g.moveTo(0, H * 0.05);
    g.quadraticCurveTo(W * 0.08, -H * 0.06, W * 0.02, -H * 0.13);
    g.strokeStyle = mix('#2b8a3e', '#777777', grey);
    g.lineWidth = Math.max(3, size * 0.014);
    g.lineCap = 'round';
    g.stroke();

    g.restore();

    // Success sparkles.
    if (s === 'success' && f.stateAge < 1.8) {
      const k = f.stateAge / 1.8;
      for (let i = 0; i < 10; i++) {
        const a = (i / 10) * Math.PI * 2 + 0.3;
        const d = size * (0.22 + k * 0.18);
        star(g, c + Math.cos(a) * d, c + Math.sin(a) * d, size * 0.012 * (1 - k), withAlpha('#fff3b0', 1 - k));
      }
    }
  }
}

function star(g: CanvasRenderingContext2D, x: number, y: number, r: number, col: string): void {
  g.beginPath();
  for (let i = 0; i < 8; i++) {
    const a = (i / 8) * Math.PI * 2;
    const d = i % 2 ? r * 0.4 : r;
    g.lineTo(x + Math.cos(a) * d, y + Math.sin(a) * d);
  }
  g.closePath();
  g.fillStyle = col;
  g.fill();
}

function parse(col: string): [number, number, number] {
  const m = col.trim().match(/^#?([0-9a-f]{6})$/i);
  if (m) {
    const n = parseInt(m[1], 16);
    return [(n >> 16) & 255, (n >> 8) & 255, n & 255];
  }
  const rgb = col.match(/(\d+)\D+(\d+)\D+(\d+)/);
  return rgb ? [Number(rgb[1]), Number(rgb[2]), Number(rgb[3])] : [255, 64, 96];
}

function withAlpha(col: string, a: number): string {
  const [r, g, b] = parse(col);
  return `rgba(${r},${g},${b},${Math.max(0, Math.min(1, a)).toFixed(3)})`;
}

function mix(a: string, b: string, k: number): string {
  if (k <= 0) return a;
  const pa = parse(a);
  const pb = parse(b);
  const m = pa.map((v, i) => Math.round(v + (pb[i] - v) * k));
  return `rgb(${m[0]},${m[1]},${m[2]})`;
}
