// Episode 2 front page. Everything that moves in the hook lives here, so the later cut into cards
// (which draws this same page) and the loop back to frame 0 both stay seamless.
import React from 'react';
import {Img, staticFile, spring, interpolate, Easing} from 'remotion';
import {SERIF, SANS} from './fonts';
import {MASTHEAD} from './masthead';
import H2 from './hook2.json';

const PAPER = '#ECE6D8', INK = '#17150F', LIME = '#D4F53C', RED = '#E0341B', W = 1080, H = 1920;
export const PAL = {PAPER, INK, LIME, RED};
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'};
export const at = (f, a, b, x, y, e = Easing.inOut(Easing.cubic)) => interpolate(f, [a, b], [x, y], {...cl, easing: e});
export const spr = (f, t, damping, stiffness, mass = 0.7) => spring({frame: f - t, fps: 30, config: {damping, stiffness, mass}});
export const box = (left, top, extra) => ({position: 'absolute', left, top, ...extra});
export const rnd = (n) => { const x = Math.sin(n * 127.1 + 11.7) * 43758.5453; return x - Math.floor(x); };
export const boil = (f, n, amp) => (rnd(Math.floor(f / 2) * 3.3 + n) - 0.5) * 2 * amp;   // redrawn "on twos", like cut paper under a camera
export const ring = (d, amp, w = 1.9, tau = 5) => (d < 0 ? 0 : amp * Math.exp(-d / tau) * Math.cos(d * w));

// the marker path, sampled by arc length so the pen tip rides exactly on the end of the ink
const SEG = [[130, 742, 330, 660, 560, 700, 950, 640], [950, 640, 760, 720, 420, 730, 180, 800], [180, 800, 420, 760, 700, 760, 940, 730]];
const PTS = SEG.flatMap((s) => Array.from({length: 41}, (_, i) => { const t = i / 40, u = 1 - t, b = [u * u * u, 3 * u * u * t, 3 * u * t * t, t * t * t]; return [0, 1].map((k) => b.reduce((a, c, j) => a + c * s[j * 2 + k], 0)); }));
const LEN = PTS.reduce((a, p, i) => (a.push(i ? a[i - 1] + Math.hypot(p[0] - PTS[i - 1][0], p[1] - PTS[i - 1][1]) : 0), a), []);
export const tip = (p) => { const L = p * LEN.at(-1), i = Math.max(1, LEN.findIndex((v) => v >= L)), k = (L - LEN[i - 1]) / (LEN[i] - LEN[i - 1] || 1); return [0, 1].map((c) => PTS[i - 1][c] + (PTS[i][c] - PTS[i - 1][c]) * k); };
const SW = H2.strike, END = H2.strike + 12, HIT = H2.wrong;
export const ink = (f) => interpolate(f, [SW, SW + 4, SW + 5, SW + 8, SW + 9, END], [0, 0.34, 0.36, 0.67, 0.69, 1], cl);  // three strokes, a breath between them

const SAY = [['share liền!', 800, 1160, 64, 0], ['gấp gấp!', 236, 1120, 60, 1], ['chuyển 10 người!', 760, 1330, 58, 2], ['hot!!!', 214, 1330, 80, 0], ['xem ngay!', 850, 1500, 66, 1], ['trời ơi!!', 250, 1540, 72, 2], ['sắp bị xóa!', 760, 1680, 66, 0], ['share đi!', 230, 1740, 74, 1], ['nhanh lên!', 560, 1800, 78, 2], ['100% thật!', 330, 1230, 74, 0], ['tin nóng!', 700, 1420, 88, 1], ['share share!', 380, 1420, 84, 2], ['ai cũng share!', 560, 1590, 82, 0], ['GẤP!!!', 540, 1270, 132, 1]];
const SKIN = [['#fff', INK], [RED, '#fff'], [INK, '#fff']];
const FROM = [400, 1330];
const Bubble = ({f, i, say, spot}) => {
  const [t0_, x0, y0, size, k] = SAY[i], [x, y] = spot?.[i] ?? [x0, y0], t = say?.[i] ?? t0_, t0 = H2.pops[i];
  if (f < t0 || (say && !say[i])) return null;
  const p = at(f, t0, t0 + 8, 0, 1, Easing.out(Easing.cubic)), s = spr(f, t0, 9, 190), d = Math.max(0, f - HIT);
  const dx = x - 540, dy = y - 1290, r = Math.hypot(dx, dy) || 1, v = 30 + 16 * rnd(i + 3);
  const bx = FROM[0] + (x - FROM[0]) * p + (dx / r + (rnd(i) - 0.5) * 0.7) * v * d;
  const by = FROM[1] + (y - FROM[1]) * p - Math.sin(p * Math.PI) * 190 + (dy / r * v * 0.7 - 24) * d + 3.8 * d * d;
  if (by > H + 260) return null;
  const crowd = f < HIT ? boil(f, i, at(f, 24, 46, 1, 7)) : 0;                       // the pile gets more agitated as it grows
  const rot = (rnd(i + 9) - 0.5) * 16 + (1 - p) * 40 * (x < 540 ? -1 : 1) + d * (rnd(i + 5) - 0.5) * 34;
  return <div style={box(bx, by, {transform: `translate(-50%,-50%) translate(${crowd}px,${-crowd}px) rotate(${rot}deg) scale(${s * (1 + 0.16 * (1 - p))}, ${s * (1 - 0.2 * Math.sin(p * Math.PI))})`, background: SKIN[k][0], color: SKIN[k][1], border: `5px solid ${INK}`, fontFamily: SANS, fontWeight: 800, fontSize: size, lineHeight: 1.1, padding: '16px 32px 22px', borderRadius: 40, borderBottomLeftRadius: x > 400 ? 6 : 40, borderBottomRightRadius: x > 400 ? 40 : 6, whiteSpace: 'nowrap', letterSpacing: '-0.03em'})}>{t}</div>;
};
const Phone = ({f}) => {
  const buzz = f < 2 || f >= HIT ? 0 : at(f, 2, 44, 0.5, 1);
  const kick = H2.pops.reduce((a, t) => a + ring(f - t, 0.045, 1.2, 3), 0);         // recoils each time it fires a message
  const fall = ring(f - HIT, 16, 0.9, 7), roll = Math.min(f, 46) * 9;
  return (
    <div style={box(120, 1062, {width: 560, height: 900, transformOrigin: '55% 100%', transform: `translate(${boil(f, 1, 9 * buzz)}px, ${boil(f, 2, 6 * buzz)}px) rotate(${-5 + boil(f, 3, 2.4 * buzz) + fall}deg) scale(${1 + kick}, ${1 - kick})`})}>
      <div style={box(146, 56, {width: 268, height: 558, overflow: 'hidden', background: '#FAF7EE'})}>
        {Array.from({length: 14}, (_, i) => <div key={i} style={box(i % 3 === 1 ? 62 : 8, 16 + i * 74 - roll, {width: 130 + 42 * rnd(i + 2), height: 52, borderRadius: 22, background: i % 3 === 1 ? RED : INK})} />)}
      </div>
      <Img src={staticFile('phone.png')} style={box(0, 0, {width: 560, height: 900})} />
    </div>
  );
};
const Head = ({f, copy}) => copy.headline.map((t, i) => {
  const thump = [15, 30].reduce((a, b) => a + ring(f - b - i, 0.05, 1.1, 3), 0) + ring(f - HIT - i, 0.05, 1.3, 4);
  let n = 0;
  return (
    <div key={t} style={box(84, copy.tops[i], {width: 912, textAlign: 'center', fontFamily: SERIF, fontWeight: 900, fontSize: copy.sizes[i], lineHeight: 1.12, whiteSpace: 'pre', letterSpacing: '-0.02em', transformOrigin: '50% 85%', transform: `scale(${1 + thump}, ${1 - thump * 1.6})`})}>
      {[...t].map((c, k) => {
        const s = f - 1 - i * 4 - n++ * 0.9, up = s > 0 && s < 11 ? Math.sin((s / 11) * Math.PI) : 0, land = ring(s - 11, 0.1, 1.2, 2.5);
        const bang = c === '!' && f < HIT ? boil(f, k, 5) * at(f, 8, 40, 0, 1.6) : 0;
        return <span key={k} style={{display: 'inline-block', transformOrigin: '50% 82%', transform: `translateY(${-up * (i ? 20 : 34)}px) rotate(${bang}deg) scale(${1 - up * 0.05 + land}, ${1 + up * 0.1 - land})`}}>{c === ' ' ? '\u00a0' : c}</span>;
      })}
    </div>
  );
});
const Hand = ({f}) => {
  if (f < SW - 8 || f > HIT + 6) return null;
  const [sx, sy] = tip(0), inn = at(f, SW - 8, SW - 2, 0, 1, Easing.out(Easing.cubic)), out = at(f, END, HIT + 5, 0, 1, Easing.in(Easing.quad));
  const [tx, ty] = f < SW ? [sx - 30 * Math.sin(inn * Math.PI), sy] : tip(ink(f));
  const x = tx + (1 - inn) * 1000 + out * 900, y = ty + (1 - inn) * 900 + out * 500, lean = (tx - 540) / 60;
  return <Img src={staticFile('pen.png')} style={box(x - 40, y - 40, {width: 900, height: 1000, transformOrigin: '40px 40px', transform: `rotate(${lean - 6 + out * 14}deg)`, filter: 'drop-shadow(22px 30px 0 rgba(23,21,15,0.28))'})} />;
};
const Tag = ({bg, fg, size, children}) => <div style={{background: bg, color: fg, fontFamily: SANS, fontWeight: 800, fontSize: size, lineHeight: 1.2, padding: '22px 48px 32px', whiteSpace: 'nowrap', letterSpacing: '-0.03em', boxShadow: '14px 16px 0 rgba(23,21,15,0.85)'}}>{children}</div>;
const Verdict = ({f, copy}) => {
  if (f < HIT - 4) return null;
  const fl = H2.flip, place = {display: 'flex', justifyContent: 'center', width: W, perspective: 1400};
  if (f < fl) {
    const drop = at(f, HIT - 4, HIT, 3.4, 1, Easing.in(Easing.quad)), sq = ring(f - HIT, 0.16, 1.25, 3.5), wind = at(f, fl - 6, fl - 3, 0, 1), turn = at(f, fl - 3, fl, 0, 1, Easing.in(Easing.quad));
    return <div style={box(0, 1180, place)}><div style={{opacity: at(f, HIT - 4, HIT - 2, 0, 1), transform: `rotate(${-7 + ring(f - HIT, 4, 1.4, 5)}deg) scale(${drop * (1 + sq)}, ${drop * (1 - sq)}) rotateX(${-14 * wind * (1 - turn) + 90 * turn}deg)`}}><Tag bg={RED} fg="#fff" size={214}>{copy.wrong}</Tag></div></div>;
  }
  const s = spr(f, fl, 8, 170), words = copy.different.slice(0, -1), last = copy.different.at(-1);
  return <div style={box(0, 1216, place)}><div style={{transform: `rotate(${-7 + 10 * s}deg) rotateX(${-90 * (1 - s)}deg)`}}><Tag bg={LIME} fg={INK} size={copy.tagSize ?? 108}>{words}<span style={{display: 'inline-block', transformOrigin: '50% 90%', transform: `rotate(${ring(f - fl - 5, 26, 0.75, 7)}deg) scale(${1 + ring(f - fl - 5, 0.3, 0.75, 6)})`}}>{last}</span></Tag></div></div>;
};
const Burst = ({f}) => {
  const d = f - HIT; if (d < 0 || d > 8) return null;
  return <svg width={W} height={H} style={box(0, 0)}>{Array.from({length: 22}, (_, i) => { const a = (i / 22) * 6.283 + rnd(i) * 0.2, r0 = 330 + d * 95, r1 = r0 + (260 + 200 * rnd(i + 40)) * (1 - d / 9); return <line key={i} x1={540 + Math.cos(a) * r0 * 1.15} y1={1320 + Math.sin(a) * r0 * 0.8} x2={540 + Math.cos(a) * r1 * 1.15} y2={1320 + Math.sin(a) * r1 * 0.8} stroke={i % 3 ? INK : RED} strokeWidth={20 * (1 - d / 9)} strokeLinecap="round" />; })}</svg>;
};
const Bars = ({x, y, w, n, seed}) => Array.from({length: n}, (_, i) => <div key={i} style={box(x, y + i * 27, {height: 9, width: w * (i % 6 === 5 ? 0.55 : 0.9 + 0.1 * Math.abs(Math.sin(i * 7.3 + seed))), background: INK, opacity: 0.6})} />);

export const Page2 = ({f, copy, hero}) => (
  <div style={{position: 'absolute', width: W, height: H, background: PAPER, color: INK, overflow: 'hidden'}}>
    <div style={box(84, 128, {width: 912, textAlign: 'center', fontFamily: SERIF, fontWeight: 900, fontSize: 74, lineHeight: 1.1})}>{MASTHEAD}</div>
    <div style={box(84, 226, {width: 912, height: 14, borderTop: `7px solid ${INK}`, borderBottom: `2px solid ${INK}`})} />
    <div style={box(84, 1012, {width: 912, textAlign: 'center', fontFamily: SANS, fontWeight: 500, fontSize: 28, lineHeight: 1.3})}>{copy.label ?? 'Báo hư cấu, chỉ để minh họa'}</div>
    <div style={box(84, 1060, {width: 912, height: 3, background: INK})} />
    <div style={box(84, 1092, {width: 590, height: 828, background: RED})} />
    <Bars x={710} y={1096} w={286} n={31} seed={1} />
    <Head f={f} copy={copy} />
    <svg width={W} height={H} style={box(0, 0)}><polyline points={PTS.map((p) => p.join(',')).join(' ')} fill="none" stroke={RED} strokeWidth={30} strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - ink(f)} opacity={ink(f) > 0 ? 1 : 0} /></svg>
    <Phone f={f} />
    {SAY.map((_, i) => <Bubble key={i} f={f} i={i} say={copy.say} spot={copy.spot} />)}
    <Burst f={f} />{hero ? null : <Hand f={f} />}<Verdict f={f} copy={copy} />{hero}
    <Img src={staticFile('grain.png')} style={box(0, 0, {width: W, height: H, mixBlendMode: 'multiply', opacity: 0.5})} />
  </div>
);
// camera: leans in on the phone, whips up to the pen, gets knocked back by the slam, then rests at 1:1 for the cut
export const camera2 = (f) => {
  const a = at(f, 0, 42, 0, 1, Easing.in(Easing.quad)), b = at(f, 41, 47, 0, 1), c = at(f, HIT - 3, HIT, 0, 1, Easing.in(Easing.quad)), e = f - HIT;
  const z = 1 + 0.12 * a * (1 - b) + 0.09 * b * (1 - c) - ring(e, 0.05, 1.1, 5) * (e >= 0 ? 1 : 0);
  const oy = 1400 + (720 - 1400) * b + (960 - 720) * c, tremble = f < 41 ? a * 5 : 0;
  return {transformOrigin: `50% ${oy}px`, transform: `translate(${ring(e, 26, 2.3, 4) + boil(f, 21, tremble)}px, ${ring(e, 34, 1.7, 4) + boil(f, 22, tremble)}px) scale(${Math.max(1, z)}) rotate(${ring(e, 1.1, 1.6, 4)}deg)`};
};
