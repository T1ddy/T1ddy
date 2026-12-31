// "Lương làm thêm": the hook page, then paper posters slapped on top of each other, one idea each.
import React from 'react';
import {AbsoluteFill, Audio, Img, staticFile, useCurrentFrame, Easing} from 'remotion';
import {SERIF, HAND as SANS} from './fonts';
import {Page2, camera2, PAL, at, spr, box, rnd, boil, ring} from './Page2';
import {Cat, Confetti, Focus, CutIn, Hand} from './Cat';
import {HeroCat, Window, Calculator, Street, Cup, Night, BackPay, Marks18} from './Extra';
import T from './luong.json';
const {PAPER, INK, LIME, RED} = PAL, NIGHT = '#121212', W = 1080, H = 1920;
export const vnd = (n) => n.toLocaleString('de-DE');
// handwriting is wider than print: shrink a line only when it would leave the page
const cx2d = document.createElement('canvas').getContext('2d');
const fit = (lines, size, max) => { cx2d.font = `800 100px ${SANS}`; const w = Math.max(...lines.map((l) => cx2d.measureText(l).width)) / 100 * 0.965; return Math.min(size, max / w); };

// a poster flies in, hits, and everything on screen feels it
const Sheet = ({f, t, bg, x = 0, y = 0, rot = 0, how, children}) => {
  if (how === 'pull') {   // the cat drags the page in: uneven tugs, then it settles
    const T0 = t - 13; if (f < T0) return null;
    const u = Math.min(1, (f - T0) / 21), e = u < 1 ? 1 - Math.pow(1 - u, 1.7) - Math.sin(u * Math.PI * 3) * 0.035 * (1 - u) : 1, over = ring(f - t - 8, 26, 0.8, 5);
    return <div style={{position: 'absolute', inset: 0, transform: `translateX(${(1 - e) * 1230 - over}px) rotate(${Math.sin(u * Math.PI * 3) * 1.1 * (1 - u) + ring(f - t - 8, 0.6, 1, 5)}deg)`}}><div style={{position: 'absolute', inset: '-90px -90px -90px -70px', background: bg, boxShadow: '0 0 60px rgba(0,0,0,.45)'}} />{children}<Img src={staticFile('grain.png')} style={{position: 'absolute', left: -70, top: -90, width: W + 180, height: H + 180, mixBlendMode: 'multiply', opacity: 0.5}} /></div>;
  }
  if (how === 'swing') {  // hung by one corner, it swings down and sways to rest
    if (f < t - 8) return null; const a = f < t ? -78 * (1 - at(f, t - 8, t, 0, 1, Easing.in(Easing.quad))) : ring(f - t, 3.2, 0.55, 8);
    return <div style={{position: 'absolute', inset: 0, transformOrigin: '104% -6%', transform: `rotate(${-a}deg)`}}><div style={{position: 'absolute', inset: -160, background: bg, boxShadow: '0 0 60px rgba(0,0,0,.45)'}} />{children}<Img src={staticFile('grain.png')} style={{position: 'absolute', inset: -90, width: W + 180, height: H + 180, mixBlendMode: 'multiply', opacity: bg === NIGHT ? 0 : 0.5}} /></div>;
  }
  if (f < t - 7) return null;
  const off = 1 - at(f, t - 7, t, 0, 1, Easing.in(Easing.quad)), d = f - t;
  return (
    <div style={{position: 'absolute', inset: 0, transform: `translate(${x * off + ring(d, 14 * Math.sign(x), 1.8, 3.5)}px, ${y * off + ring(d, 20 * Math.sign(y), 1.8, 3.5)}px) rotate(${rot * off + ring(d, 0.7, 1.5, 4)}deg) scale(${1 + 0.05 * off})`}}>
      <div style={{position: 'absolute', inset: -90, background: bg, boxShadow: '0 0 60px rgba(0,0,0,.45)'}} />
      {children}
      <Img src={staticFile('grain.png')} style={{position: 'absolute', inset: -90, width: W + 180, height: H + 180, mixBlendMode: 'multiply', opacity: bg === NIGHT ? 0 : 0.5}} />
    </div>
  );
};
export const Words = ({f, t, text, top, size: size0, color = INK, font = SANS, left = 90, width = 880, step = 2, lh = 1.14}) => { const size = fit(text.split('\n'), size0, 905); return (
  <div style={box(left, top, {width, color, fontFamily: font, fontWeight: font === SERIF ? 900 : 800, fontSize: size, lineHeight: lh, letterSpacing: '-0.025em'})}>
    {text.split('\n').map((l, j, all) => <div key={j} style={{whiteSpace: 'nowrap'}}>{l.split(' ').map((w, k) => {
      const n = all.slice(0, j).join(' ').split(' ').filter(Boolean).length + k, q = rnd(n * 5.3 + text.length), s = spr(f, t + n * step + (q - 0.5) * 2.4, 9 + q * 4, 170 + q * 90), tw = (rnd(n * 2.9 + text.length) - 0.5) * 3;
      return <span key={k} style={{display: 'inline-block', marginRight: '0.24em', opacity: Math.min(1, s * 3), transformOrigin: '0% 100%', transform: `translateY(${(1 - s) * 70}px) rotate(${(1 - s) * (q - 0.3) * 26 + tw}deg) translateY(${tw * 1.4}px) scale(${1 + (1 - s) * 0.15}, ${0.6 + 0.4 * s})`}}>{w}</span>;
    })}</div>)}
  </div>
); };
export const Chat = ({f, t, text, top, bg = LIME, fg = INK, right = 110, left, size = 54}) => {
  if (f < t) return null;
  const s = spr(f, t, 10, 220);
  return <div style={{position: 'absolute', ...(left === undefined ? {right} : {left}), top, transformOrigin: left === undefined ? '100% 100%' : '0% 100%', transform: `scale(${s}) rotate(${(1 - s) * 16 - 2 + boil(f, 5, 0.4)}deg)`, background: bg, color: fg, border: `5px solid ${INK}`, borderRadius: left === undefined ? '44px 44px 8px 44px' : '44px 44px 44px 8px', fontFamily: SANS, fontWeight: 800, fontSize: size, lineHeight: 1.15, padding: '18px 36px 24px', letterSpacing: '-0.025em', whiteSpace: 'nowrap'}}>{text}</div>;
};
const dots = (c, s = 14) => ({backgroundImage: `radial-gradient(${c} 26%, transparent 30%)`, backgroundSize: `${s}px ${s}px`});

// A. the calendar sheds 31 December
const Leaf = ({head, day, sub, style}) => (
  <div style={{position: 'absolute', left: 0, top: 0, width: 620, height: 720, background: '#FBF8F0', border: `6px solid ${INK}`, boxSizing: 'border-box', textAlign: 'center', color: INK, ...style}}>
    <div style={{background: RED, color: '#fff', fontFamily: SANS, fontWeight: 800, fontSize: 66, lineHeight: '130px', height: 130, borderBottom: `6px solid ${INK}`}}>{head}</div>
    <div style={{fontFamily: SERIF, fontWeight: 900, fontSize: 400, lineHeight: '430px', fontFeatureSettings: '"lnum"'}}>{day}</div>
    <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 56}}>{sub}</div>
  </div>
);
const Calendar = ({f}) => {
  const d = f - T.tear, wind = at(f, T.tear - 9, T.tear, 0, 1, Easing.in(Easing.quad)), g = Math.max(0, d), hit = ring(f - T.a - 2, 7, 0.8, 8) + ring(d, 5, 0.9, 7), grow = ring(d - 2, 0.07, 1, 5);
  return (
    <div style={box(20, 660, {width: 620, height: 720, transformOrigin: '50% -40px', transform: `rotate(${hit - 2}deg) scale(${0.82 * (1 + grow)})`})}>
      <div style={box(22, 26, {width: 620, height: 720, background: 'rgba(23,21,15,.28)'})} />
      <Leaf head="THÁNG 1" day="1" sub="năm 2027" />
      {g < 26 && <Leaf head="THÁNG 12" day="31" sub="năm 2026" style={{transformOrigin: '0% 0%', transform: `translate(${g * 26}px, ${g * g * 3.4 - g * 16}px) rotate(${wind * 9 + g * 5}deg) skewX(${-wind * 5}deg)`}} />}
      {[120, 470].map((x) => <div key={x} style={box(x, -46, {width: 30, height: 92, borderRadius: 16, background: INK})} />)}
    </div>
  );
};
const NewYear = ({f}) => {
  const inn = spr(f, T.a + 5, 10, 90, 1), g = f - T.tear, hop = (a, n, h) => (g > a && g < a + n ? Math.sin((g - a) / n * Math.PI) * h : 0), jump = hop(9, 17, 120) + hop(28, 12, 52), sq = ring(g - 26, 0.2, 1, 4) + ring(g - 40, 0.12, 1, 4) + (g > 4 && g < 9 ? 0.16 : 0);
  return <Cat f={f} x={790 + (1 - inn) * 460} y={1444 - jump} lift={jump} squash={sq} keys={[{t: 0, mood: 'ok', look: [-0.9, -0.3], lean: -3}, {t: T.tear - 6, mood: 'wow', look: [-1.1, -0.6], arms: [[34, 40], [30, 30]], lean: 7}, {t: T.tear + 8, mood: 'happy', look: [-0.2, -0.7], arms: [[138, 16], [126, 8]], lean: -4}, {t: T.tear + 46, mood: 'happy', look: [-0.7, 0.9], arms: [[66, 34], [16, 8]], lean: -7}]} />;
};
// B. odometer and coin stacks (bar height is proportional to the wage, from zero)
const Odo = ({f, from, to, t, size}) => {
  const a = String(from).padStart(5, '0'), b = String(to), out = [];
  [...b].forEach((c, i) => {
    const A = +a[i], B = +c, turns = i === 0 ? 0 : 10 * (5 - i > 2 ? 1 : 2), p = at(f, t + (4 - i) * 2, t + 22 + (4 - i) * 4, 0, 1, Easing.bezier(0.2, 0.9, 0.25, 1.08)), v = A + (B + turns - A) * p, o = v - Math.floor(v);
    if (i === 2) out.push(<span key="dot" style={{lineHeight: `${size * 1.15}px`}}>.</span>);
    out.push(<span key={i} style={{display: 'inline-block', width: size * 0.64, height: size * 1.15, overflow: 'hidden', position: 'relative'}}>{[0, 1].map((k) => <span key={k} style={{position: 'absolute', left: 0, width: '100%', textAlign: 'center', lineHeight: `${size * 1.15}px`, top: (k - o) * size * 1.15}}>{(Math.floor(v + 1e-6) + k + 10) % 10}</span>)}</span>);
  });
  return out;
};
const PX = 0.0185, BASE = 1545;
const Stack = ({f, i, zone, value}) => {
  const n = Math.round(value / 2400), h = value * PX / n, x = 100 + i * 215, t = T.stacks[i], done = t + n * 1.4 + 6;
  return (
    <>
      {Array.from({length: n}, (_, k) => {
        const s = f - t - k * 1.4; if (s < 0) return null;
        const p = at(s, 0, 6, 0, 1, Easing.in(Easing.quad)), sq = ring(s - 6, 0.3, 1.3, 2.5), wob = (rnd(i * 20 + k) - 0.5) * 12;
        return <div key={k} style={box(x + wob, BASE - (k + 1) * h - (1 - p) * 420, {opacity: Math.min(1, p * 4), width: 176, height: h + 3, borderRadius: 14, boxSizing: 'border-box', background: k % 2 ? '#F4EEDF' : LIME, border: `5px solid ${INK}`, transformOrigin: '50% 100%', transform: `scale(${1 + sq * 0.4}, ${1 - sq})`, ...(k % 2 ? {} : {})})} />;
      })}
      <div style={box(x - 14, BASE - 116, {width: 204, textAlign: 'center', background: NIGHT, color: '#fff', padding: '2px 0 8px', fontFamily: SANS, fontWeight: 800, fontSize: 52, letterSpacing: '-0.03em', transform: `scale(${f < done - 6 ? 0 : spr(f, done - 6, 9, 220)})`})}>{vnd(value)}</div>
      <div style={box(x - 20, BASE + 8, {width: 216, textAlign: 'center', color: '#fff', fontFamily: SANS, fontWeight: 800, fontSize: 40, opacity: at(f, t - 4, t + 4, 0, 1)})}>Vùng {zone}</div>
    </>
  );
};
// the part-timer hops down the zones, one stack a jump
const Hopper = ({f, zones}) => {
  const t0 = T.stacks[3] + 6, t1 = T.line - 14, J = 9, q = Math.min(2.999, Math.max(0, (f - t1) / J)), i = Math.floor(q), p = Math.min(1, (q - i) * 1.25), top = (k) => BASE - zones[k][1] * PX + 6, done = f >= t1 + 3 * J;
  if (f < t0) return null;
  const fall = at(f, t0, t0 + 8, -900, 0, Easing.in(Easing.quad)), a = done ? 3 : i, b = done ? 3 : i + 1, u = f < t1 || done ? 0 : p;
  const x = 188 + 215 * (a + (b - a) * u), y = top(a) + (top(b) - top(a)) * u - Math.sin(u * Math.PI) * 90 + fall, sq = ring(f - t0 - 8, 0.25, 1.2, 4) + ring(f - t1 - 3 * J, 0.25, 1.2, 4), air = u > 0 || fall < 0;
  return <Cat f={f} x={x} y={y} s={0.52} squash={sq + (f >= t1 - 5 && f < t1 ? 0.18 : 0)} ground={false} sticker keys={[{t: 0, mood: 'wow', arms: [[125, 10], [118, 10]]}, {t: t0 + 9, mood: 'happy', arms: [[14, 10], [128, 12]], look: [0.4, 0.2]}, {t: t1, mood: 'wow', arms: [[120, 10], [128, 10]], look: [0.9, 0.5], lean: 9}, {t: T.line + 6, mood: 'cry', arms: [[40, 40], [36, 40]], look: [-0.3, 1.1], lean: -5}, {t: T.line + 28, mood: 'mad', arms: [[52, -100], [52, -100]], look: [-0.5, 0], lean: 4}]} />;
};
const Wage = ({f, copy}) => {
  const land = T.roll + 38, k = ring(f - land, 0.07, 1.1, 5), len = at(f, T.line, T.line + 10, 0, 1, Easing.out(Easing.cubic));
  return (
    <>
      {f < T.line - 12 ? <Words f={f} t={T.b} text={'Cả nước chia 4 vùng.\nVùng I ít nhất phải được:'} top={190} size={74} color="#fff" />
        : <Words f={f} t={T.line - 12} text={'Vùng thấp nhất\ncũng 19.400đ rồi.'} top={170} size={98} color="#fff" />}
      <div style={box(90, 450, {display: 'flex', alignItems: 'flex-end', color: LIME, fontFamily: SANS, fontWeight: 800, fontSize: 206, letterSpacing: '-0.05em', transformOrigin: '0% 80%', transform: `scale(${spr(f, T.b + 8, 12, 200) * (1 + k)})`})}>{f < T.line - 12 ? <Odo f={f} from={copy.before} to={copy.zones[0][1]} t={T.roll} size={206} /> : <Odo f={f} from={copy.zones[0][1]} to={copy.zones[3][1]} t={T.line - 12} size={206} />}<span style={{lineHeight: '237px'}}>đ</span></div>
      {f < T.line - 12 ? <Words f={f} t={land} text="cho 1 giờ làm. Năm 2026 là 25.500đ." top={715} size={46} color="#fff" step={1} />
        : <Words f={f} t={T.line} text="Đó là vùng IV. 18K còn thấp hơn nữa." top={715} size={46} color="#fff" step={1} />}
      <Hand f={f} k={2}>{copy.zones.map(([z, v], i) => <Stack key={z} f={f} i={i} zone={z} value={v} />)}</Hand>
      <Hopper f={f} zones={copy.zones} />
      {f >= land + 8 && f < T.line - 12 && <div style={box(590, 800, {background: RED, color: '#fff', border: `5px solid #fff`, fontFamily: SANS, fontWeight: 800, fontSize: 60, padding: '6px 26px 14px', letterSpacing: '-0.03em', whiteSpace: 'nowrap', transform: `scale(${spr(f, land + 8, 8, 200)}) rotate(4deg)`})}>tăng {vnd(copy.zones[0][1] - copy.before)}đ</div>}
      {len > 0 && <>
        <div style={box(70, BASE - 18000 * PX - 5, {width: 900 * len, height: 0, borderTop: `11px dashed ${RED}`})} />
        <div style={box(596, BASE - 18000 * PX + 22, {transformOrigin: '50% 0%', transform: `scale(${spr(f, T.line + 8, 9, 220)}) rotate(-3deg)`, background: RED, color: '#fff', border: `5px solid ${INK}`, fontFamily: SANS, fontWeight: 800, fontSize: 56, padding: '10px 28px 16px', letterSpacing: '-0.03em', whiteSpace: 'nowrap'})}>18K ở đây nè</div>
      </>}
    </>
  );
};
// M. what 18K costs you: one five-hour shift in zone I, then twenty of them
const Slip = ({f, t, x, rot, head, rate, color}) => {
  const p = at(f, t, t + 26, 0, 1, Easing.linear), jit = p > 0 && p < 1 ? boil(f, 6, 2) : 0, sum = spr(f, t + 28, 9, 210), row = {display: 'flex', justifyContent: 'space-between', fontSize: 40, fontWeight: 500, lineHeight: 1.5};
  return (
    <div style={box(x, 420, {width: 410, transform: `rotate(${rot}deg) translateX(${jit}px)`})}>
      <div style={{height: 470 * p, marginTop: 20, marginLeft: 20, width: 370, overflow: 'hidden', position: 'relative'}}>
        <div style={{position: 'absolute', bottom: 0, left: 0, width: 370, height: 470, boxSizing: 'border-box', background: '#FFFDF8', borderLeft: `5px solid ${INK}`, borderRight: `5px solid ${INK}`, padding: '34px 28px', fontFamily: SANS, color: INK, clipPath: `polygon(0 0, 100% 0, ${Array.from({length: 21}, (_, k) => `${100 - k * 5}% ${k % 2 ? 100 : 96.5}%`).join(', ')})`}}>
          <div style={{fontWeight: 800, fontSize: 40, letterSpacing: '-0.03em', whiteSpace: 'nowrap'}}>{head}</div>
          <div style={{borderTop: `5px dashed ${INK}`, margin: '16px 0'}} />
          <div style={row}><span>1 giờ</span><span>{vnd(rate)}</span></div>
          <div style={row}><span>số giờ</span><span>× 5</span></div>
          <div style={{borderTop: `5px solid ${INK}`, margin: '16px 0 14px'}} />
          <div style={{display: 'inline-block', background: color, color: color === RED ? '#fff' : INK, fontWeight: 800, fontSize: 60, letterSpacing: '-0.045em', padding: '0 14px 8px', whiteSpace: 'nowrap', transformOrigin: '0 50%', transform: `scale(${sum})`}}>{vnd(rate * 5)}đ</div>
        </div>
      </div>
      <div style={box(0, 0, {width: 410, height: 38, borderRadius: 20, background: INK})} />
    </div>
  );
};
export const Bill = ({x, y, r, s = 1, flap}) => <svg width={190} height={110} viewBox="0 0 190 110" style={box(x - 95, y - 55, {overflow: 'visible', transform: `rotate(${r}deg) scale(${s})`})}>
  {[-1, 1].map((k) => <path key={k} d="M0 0 C26 -46 74 -40 84 -16 C66 -16 60 -6 60 4 C44 -2 34 6 28 16 C18 12 8 10 0 0Z" fill="#fff" stroke={INK} strokeWidth={6} transform={`translate(${95 + k * 66} 34) scale(${k} ${1}) rotate(${flap * 34})`} />)}
  <rect x={26} y={20} width={138} height={72} rx={8} fill={LIME} stroke={INK} strokeWidth={7} /><circle cx={95} cy={56} r={20} fill="none" stroke={INK} strokeWidth={6} /><path d="M42 38 h16 M132 74 h16" stroke={INK} strokeWidth={6} /></svg>;
const Miss = ({f, copy}) => {
  const hi = copy.zones[0][1], gap = (hi - 18000) * 5, a = spr(f, T.miss, 9, 210), n = Math.round(at(f, T.twenty, T.twenty + 26, 1, 20, Easing.out(Easing.quad))), b = spr(f, T.twenty, 11, 200), k = ring(f - T.twenty - 26, 0.09, 1.1, 5), late = f >= T.miss;
  return (
    <>
      <Focus f={f} a={T.twenty + 26} b={T.twenty + 44} cx={560} cy={1250} r={640} color="rgba(224,52,27,.55)" />
      <Words f={f} t={T.m} text={'Tính thử 1 ca 5 tiếng\nở vùng I nha:'} top={160} size={92} />
      {f >= T.twenty && Array.from({length: 7}, (_, i) => { const u = f - T.twenty - i * 7; if (u < 0) return null; return <Bill key={i} x={330 + u * (7 + 3 * rnd(i)) + Math.sin(u / 6 + i) * 26} y={1420 - u * (8 + 3 * rnd(i + 5))} r={-14 + Math.sin(u / 5 + i) * 12} s={0.55 + 0.35 * Math.min(1, u / 14)} flap={Math.sin(f * 1.1 + i)} />; })}
      <Hand f={f} k={3} amp={3.5}><Slip f={f} t={T.m + 10} x={90} rot={-2} head="Trả 18K/giờ" rate={18000} color={RED} /><Slip f={f} t={T.m + 18} x={530} rot={1.5} head="Mức thấp nhất" rate={hi} color={LIME} /></Hand>
      <div style={box(0, 950, {width: W, display: 'flex', justifyContent: 'center'})}><div style={{opacity: Math.min(1, a * 4), transform: `scale(${2.2 - 1.2 * a}) rotate(-3deg)`, background: RED, color: '#fff', fontFamily: SANS, fontWeight: 800, fontSize: 80, letterSpacing: '-0.04em', padding: '10px 34px 20px', whiteSpace: 'nowrap', boxShadow: `12px 14px 0 ${INK}`}}>Mỗi ca thiếu {vnd(gap)}đ</div></div>
      {f >= T.twenty && <div style={box(420, 1150, {color: INK, fontFamily: SANS, fontWeight: 800, transformOrigin: '0 50%', transform: `scale(${b})`})}>
        <span style={{display: 'inline-block', background: PAPER, padding: '0 14px 4px', fontSize: 60, letterSpacing: '-0.03em', whiteSpace: 'nowrap'}}>Làm {n} ca là mất</span><br />
        <span style={{display: 'inline-block', background: LIME, border: `6px solid ${INK}`, padding: '0 20px 12px', fontSize: 106, lineHeight: 1.15, letterSpacing: '-0.05em', whiteSpace: 'nowrap', transformOrigin: '0 50%', transform: `scale(${1 + k})`}}>{vnd(gap * n)}đ</span></div>}
      <Cat f={f} x={232 - ring(f - T.m - 8, 20, 0.8, 5)} y={1600} s={0.88} walk={f < T.m + 8 ? f - T.m + 30 : 0} keys={[{t: 0, mood: 'mad', arms: [[30, 20], [96, -10]], look: [-0.9, 0.1], lean: -13}, {t: T.m + 13, mood: 'think', arms: [[14, 10], [44, 110]], look: [0.1, -1.2], lean: 3}, {t: T.m + 32, mood: 'think', arms: [[14, 10], [44, 118]], look: [1.1, -1.1], lean: 6}, {t: T.miss + 2, mood: 'mad', arms: [[54, -100], [54, -100]], look: [0.5, -0.8], lean: -3}, {t: T.twenty + 2, mood: 'wow', arms: [[118, 20], [108, 20]], look: [1.1, -0.3], lean: -8}, {t: T.twenty + 26, mood: 'cry', arms: [[58, 100], [122, 14]], look: [0.8, -0.9], lean: 8}, {t: T.twenty + 52, mood: 'cry', arms: [[60, 118], [60, 118]], look: [0, 0.8], lean: -2}]} />
      <Calculator f={f} n={n} gap={gap} />
      <CutIn f={f} a={T.miss + 9} b={T.twenty - 5} y={1330} mood="mad" />
    </>
  );
};
// C. the pin jumps from the rented room to the workplace
const Building = ({x, w, h, kind, name, f, t, dim}) => {
  const s = spr(f, t, 10, 190);
  return (
    <div style={box(x, 1400 - h, {width: w, height: h, transformOrigin: '50% 100%', transform: `scale(${2 - s}, ${s}) `, opacity: s < 0.02 ? 0 : 1})}>
      <div style={{position: 'absolute', inset: 0, background: dim ? '#B9B2A2' : '#FBF8F0', border: `7px solid ${INK}`, boxSizing: 'border-box'}}>
        {kind === 'room' ? [0, 1, 2, 3].map((k) => <div key={k} style={box(38 + (k % 2) * 150, 60 + Math.floor(k / 2) * 130, {width: 96, height: 84, border: `6px solid ${INK}`, background: k === 1 && !dim ? LIME : '#D8D1C0'})} />)
          : <><div style={box(36, 150, {width: w - 210, height: 180, border: `6px solid ${INK}`, background: LIME})} /><div style={box(w - 150, 150, {width: 100, height: h - 164, border: `6px solid ${INK}`, borderBottom: 0, background: INK})} /></>}
      </div>
      {kind === 'room' ? <svg width={w + 60} height={130} style={box(-30, -124)}><polygon points={`8,126 ${(w + 60) / 2},8 ${w + 52},126`} fill={dim ? '#8E8778' : INK} stroke={INK} strokeWidth={7} /></svg>
        : <div style={box(-24, 20, {width: w + 48, height: 96, border: `7px solid ${INK}`, boxSizing: 'border-box', background: `repeating-linear-gradient(90deg, ${INK} 0 56px, #FBF8F0 56px 112px)`})} />}
      {kind === 'shop' && <><div style={box(70, -62, {width: w - 140, height: 76, border: `7px solid ${INK}`, boxSizing: 'border-box', background: '#FBF8F0', textAlign: 'center', fontFamily: SANS, fontWeight: 800, fontSize: 44, lineHeight: '56px', color: INK, transform: `rotate(${ring(f - t - 8, 6, 0.9, 8)}deg)`})}>TRÀ SỮA</div>
        <div style={box(58, 176, {width: 176, height: 116, background: RED, color: '#fff', fontFamily: SANS, fontWeight: 800, fontSize: 38, lineHeight: 1.12, textAlign: 'center', paddingTop: 14, boxSizing: 'border-box', transform: 'rotate(-4deg)'})}>TUYỂN<br />GẤP</div></>}
      {kind === 'room' && <svg width={w} height={120} style={box(0, 210, {overflow: 'visible'})}><path d={`M20 6 Q${w / 2} 30 ${w - 20} 6`} fill="none" stroke={INK} strokeWidth={5} />{[60, 135, 215].map((q, k) => <path key={k} d="M-24 0 h48 l10 18 l-14 8 v34 h-40 v-34 l-14 -8z" fill={[RED, '#fff', LIME][k]} stroke={INK} strokeWidth={5} transform={`translate(${q} 18) rotate(${Math.sin(f / 7 + k) * 7})`} />)}</svg>}
      <div style={box(-20, h + 14, {width: w + 40, textAlign: 'center', color: '#fff', fontFamily: SANS, fontWeight: 800, fontSize: 56, letterSpacing: '-0.03em'})}>{name}</div>
    </div>
  );
};
const Place = ({f}) => {
  const p = at(f, T.hop, T.hop + 13, 0, 1, Easing.inOut(Easing.quad)), crouch = at(f, T.hop - 8, T.hop, 0, 1) * (p > 0 ? 0 : 1), land = ring(f - T.hop - 13, 0.28, 1.1, 4), drop = at(f, T.c + 6, T.c + 14, -900, 0, Easing.in(Easing.quad)) , first = ring(f - T.c - 14, 0.25, 1.2, 3.5);
  const x = 245 + (715 - 245) * p, y = 936 + 26 * p - Math.sin(p * Math.PI) * 190 + drop, sq = crouch * 0.3 + land + first;
  return (
    <>
      <Words f={f} t={T.c} text={'Vùng nào thì tính\ntheo chỗ làm,'} top={170} size={108} color="#fff" />
      <Words f={f} t={T.hop + 8} text="không phải chỗ trọ." top={426} size={92} color={INK} />
      <div style={box(-60, 1400, {width: 1200, height: 8, background: INK})} />
      {[[60, 640, 1], [640, 590, 0.8]].map(([cx, cy, cs], k) => <svg key={k} width={260} height={110} viewBox="0 0 260 110" style={box(cx + (f - T.c) * (0.6 + k * 0.4), cy, {transform: `scale(${cs * spr(f, T.c + 6 + k * 4, 11, 160)})`})}><path d="M40 96 a34 34 0 0 1 8 -66 a52 52 0 0 1 96 -8 a42 42 0 0 1 62 32 a24 24 0 0 1 4 42z" fill="#F0604A" stroke={INK} strokeWidth={6} /></svg>)}
      <Hand f={f} k={4}><Street f={f} /><Building x={90} w={310} h={340} kind="room" name="chỗ trọ" f={f} t={T.c + 4} dim={p > 0.5} />
      <Building x={500} w={430} h={360} kind="shop" name="chỗ làm" f={f} t={T.c + 8} /></Hand>
      <svg width={170} height={230} viewBox="0 0 170 230" style={box(x - 85, y - 230, {transformOrigin: '50% 100%', transform: `rotate(${Math.sin(p * Math.PI * 2) * -20}deg) scale(${1 + sq * 0.6}, ${1 - sq})`})}><path d="M85 222 C40 150 12 122 12 82 A73 73 0 0 1 158 82 C158 122 130 150 85 222Z" fill={LIME} stroke={INK} strokeWidth={9} /><circle cx={85} cy={82} r={27} fill={INK} /></svg>
      <Cat f={f} x={250 + 580 * at(f, T.hop + 9, T.hop + 40, 0, 1, Easing.bezier(0.5, 0, 0.35, 1.06))} y={1408 - (1 - spr(f, T.c + 12, 11, 170)) * -500} s={0.58} walk={f > T.hop + 9 && f < T.hop + 38 ? f - T.hop - 9 : 0} keys={[{t: 0, mood: 'think', arms: [[14, 10], [44, 112]], look: [0, -1.2]}, {t: T.hop + 1, mood: 'wow', arms: [[40, 20], [40, 20]], look: [1, -1.1], lean: -9}, {t: T.hop + 10, mood: 'happy', arms: [[34, 30], [60, 20]], look: [1, 0], lean: 12}, {t: T.hop + 39, mood: 'happy', arms: [[16, 10], [130, 12]], look: [-0.3, 0], lean: -5}, {t: T.hop + 56, mood: 'happy', arms: [[60, 40], [16, 8]], look: [-0.5, 0.8], lean: -6}]} />
      <Chat f={f} t={T.hop + 34} text="tra theo phường, xã của chỗ làm" top={1512} size={43} />
    </>
  );
};
// D. signing the contract
const SIG = 'M 250 1290 C 300 1180 350 1180 330 1280 C 315 1350 380 1330 420 1260 C 450 1205 470 1300 520 1280 C 570 1255 560 1215 610 1250 C 650 1280 690 1240 760 1235';
const SP = [[250, 1290], [310, 1205], [334, 1260], [345, 1322], [420, 1260], [455, 1250], [520, 1280], [565, 1245], [610, 1250], [670, 1262], [760, 1235]];
const Contract = ({f}) => {
  const s = spr(f, T.d + 3, 12, 150), p = at(f, T.sign, T.sign + 24, 0, 1, Easing.linear), inn = at(f, T.sign - 9, T.sign - 1, 0, 1, Easing.out(Easing.cubic)), out = at(f, T.sign + 27, T.sign + 38, 0, 1, Easing.in(Easing.quad));
  const q = p * (SP.length - 1), i = Math.min(SP.length - 2, Math.floor(q)), hx = SP[i][0] + (SP[i + 1][0] - SP[i][0]) * (q - i), hy = SP[i][1] + (SP[i + 1][1] - SP[i][1]) * (q - i);
  return (
    <>
      <Hand f={f} k={5} amp={3.5}><div style={{position: 'absolute', inset: 0, transformOrigin: '50% 100%', transform: `translateY(${(1 - s) * 1300}px) rotate(${(1 - s) * -14 - 2}deg)`}}>
        <div style={box(176, 716, {width: 760, height: 720, background: 'rgba(23,21,15,.28)'})} />
        <div style={box(150, 690, {width: 760, height: 720, background: '#FBF8F0', border: `6px solid ${INK}`, boxSizing: 'border-box'})}>
          <div style={{textAlign: 'center', marginTop: 40, fontFamily: SERIF, fontWeight: 900, fontSize: 62, color: INK}}>Hợp đồng lao động</div>
          {['Lương mỗi giờ bao nhiêu?', 'Làm ca nào, mấy tiếng?', 'Ngày nào trả lương?'].map((w, k) => { const c = spr(f, T.ticks[k], 8, 230); return <div key={k} style={box(56, 166 + k * 88, {display: 'flex', alignItems: 'center', color: INK, fontFamily: SANS, fontWeight: 800, fontSize: 48, letterSpacing: '-0.03em', whiteSpace: 'nowrap'})}>
            <svg width={64} height={64} viewBox="0 0 64 64" style={{marginRight: 24, overflow: 'visible'}}><rect x={5} y={5} width={54} height={54} fill="#fff" stroke={INK} strokeWidth={6} />{c > 0 && <path d="M14 32 L28 48 L62 2" fill="none" stroke={RED} strokeWidth={13} strokeLinecap="round" strokeLinejoin="round" transform={`translate(32 32) scale(${c}) translate(-32 -32)`} />}</svg>{w}</div>; })}
          <div style={box(60, 636, {width: 640, height: 5, background: INK})} />
        </div>
        <svg width={W} height={H} style={box(0, 0)}><path d={SIG} fill="none" stroke={RED} strokeWidth={17} strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - p} opacity={p > 0 ? 1 : 0} /></svg>
      </div></Hand>
      {f >= T.sign - 9 && out < 1 && <Img src={staticFile('pen.png')} style={box(hx - 40 + (1 - inn + out) * 900, hy - 40 + (1 - inn + out) * 800, {width: 900, height: 1000, transformOrigin: '40px 40px', transform: `rotate(${2 + boil(f, 8, 1.5)}deg)`, filter: 'drop-shadow(22px 30px 0 rgba(23,21,15,0.28))'})} />}
      <Words f={f} t={T.d} text={'Nhớ hỏi hợp đồng nha,'} top={170} size={82} />
      <Words f={f} t={T.d + 14} text={'vì mức này dành cho\nngười làm theo\nhợp đồng lao động.'} top={290} size={92} />
      <Cat f={f} x={195 - (1 - spr(f, T.d + 14, 10, 90, 1)) * 480} y={1720} s={0.78} keys={[{t: 0, mood: 'think', arms: [[14, 10], [46, 108]], look: [0.6, -0.9], lean: 5}, ...T.ticks.map((t, i) => ({t: t + 1, mood: i === 2 ? 'ok' : 'think', arms: [[14, 10], [[70, 30], [62, 34], [54, 36]][i]], look: [0.7, -1.1 + i * 0.25], lean: [2, 6, 3][i]})), {t: T.sign + 2, mood: 'ok', arms: [[20, 30], [20, 30]], look: [1.1, -0.5], lean: 9}, {t: T.sign + 30, mood: 'happy', arms: [[14, 10], [128, 12]], look: [0.6, 0], lean: -5}]} />
      <Cup f={f} />
      <Chat f={f} t={T.sign + 34} text="hỏi trước, đừng ngại nha" top={1470} left={385} size={46} />
    </>
  );
};
// E. the punchline
const End = ({f, copy}) => {
  const slam = at(f, T.e - 4, T.e, 2.6, 1, Easing.in(Easing.quad)), sq = ring(f - T.e, 0.12, 1.25, 4), a = spr(f, T.alo, 8, 190);
  return (
    <>
      <div style={{position: 'absolute', inset: -90, ...dots('rgba(23,21,15,.16)', 30), transform: `rotate(12deg) translate(${f % 30}px, 0)`}} />
      <Marks18 f={f} />
      <Focus f={f} a={T.e} b={T.alo + 14} cx={540} cy={600} r={520} color={INK} />
      <div style={box(0, 210, {width: W, textAlign: 'center', fontFamily: SERIF, fontWeight: 900, fontSize: 420, lineHeight: 1, color: INK, letterSpacing: '-0.03em', fontFeatureSettings: '"lnum"', transform: `scale(${slam * (1 + sq)}, ${slam * (1 - sq)})`})}>18K?</div>
      <div style={box(0, 700, {width: W, display: 'flex', justifyContent: 'center'})}><div style={{opacity: Math.min(1, a * 4), transform: `scale(${a}) rotate(${-5 + (1 - a) * 30}deg)`, background: RED, color: '#fff', fontFamily: SANS, fontWeight: 800, fontSize: 168, lineHeight: 1.15, padding: '18px 48px 34px', letterSpacing: '-0.04em', whiteSpace: 'nowrap', boxShadow: `14px 16px 0 ${INK}`}}>Ủa alo{[0, 1, 2].map((k) => <span key={k} style={{display: 'inline-block', transformOrigin: '50% 90%', transform: `rotate(${ring(f - T.alo - 4 - k * 3, 28, 0.7, 12) + boil(f, k, 3)}deg) translateY(${-Math.abs(ring(f - T.alo - 4 - k * 3, 40, 0.5, 9))}px)`}}>?</span>)}</div></div>
      <Words f={f} t={T.src - 6} text={'Thấp hơn mọi vùng.\nHỏi lại lương liền nha!'} top={1040} size={84} step={1} />
      <div style={box(90, 1330, {width: 640, borderTop: `6px solid ${INK}`, paddingTop: 22, color: INK, fontFamily: SANS, fontWeight: 500, whiteSpace: 'nowrap', fontSize: 32, lineHeight: 1.35, opacity: at(f, T.src + 2, T.src + 8, 0, 1), transform: `translateY(${at(f, T.src + 2, T.src + 12, 40, 0, Easing.out(Easing.cubic))}px)`})}>Nguồn: Nghị định 399/2026 và 283/2026,<br />Bộ luật Lao động 2019 (Điều 98).<br />Mức mới từ 1/1/2027. Tin 18K là ví dụ.</div>
      <Cat f={f} x={898} y={1625 + (1 - spr(f, T.src + 2, 9, 110, 1)) * 700} s={0.6} phone keys={[{t: 0, mood: 'mad', arms: [[52, -100], [96, 30]], look: [-0.7, -0.9], lean: -6}, {t: T.src + 22, mood: 'mad', arms: [[52, -100], [122, 6]], look: [0.9, -0.2], lean: 7}, {t: T.src + 46, mood: 'happy', arms: [[60, 30], [120, 10]], look: [-0.6, -0.4], lean: -5}, {t: T.src + 78, mood: 'happy', arms: [[126, 10], [124, 10]], look: [0, 0], lean: 3}]} />
    </>
  );
};
export const Luong = (copy) => {
  const f = useCurrentFrame(), drop = spr(f, T.loop, 15, 120, 0.8), over = f >= T.loop + 26;
  return (
    <AbsoluteFill style={{background: '#E3DDCF', overflow: 'hidden'}}>
      {f < T.a + 1 && <AbsoluteFill style={camera2(f)}><Page2 f={f} copy={copy} hero={<HeroCat f={f} />} /></AbsoluteFill>}
      {f < T.b + 1 && <Sheet f={f} t={T.a} bg={LIME} y={2000} rot={8}>
        <Words f={f} t={T.a} text={'Từ 1/1/2027, nhà nước\nnâng mức lương thấp\nnhất cho mỗi giờ làm.'} top={180} size={82} />
        <svg width={1300} height={1300} viewBox="-650 -650 1300 1300" style={box(-320, 260, {opacity: 0.16, transform: `rotate(${f * 0.5}deg) scale(${1.5 * spr(f, T.tear, 20, 60)})`})}>{Array.from({length: 14}, (_, k) => <polygon key={k} points="0,0 -62,-650 62,-650" fill={INK} transform={`rotate(${k * 360 / 14})`} />)}</svg>
        <Hand f={f} k={1}><Window f={f} /><Calendar f={f} /><div style={box(-60, 1436, {width: 1200, height: 8, background: INK})} /></Hand>
        <NewYear f={f} />
        <Words f={f} t={T.tear + 27} text={'Chủ không được trả thấp hơn.'} top={1476} size={62} step={2} />
        <Confetti f={f} t={T.tear + 4} x={800} y={1080} colors={[RED, '#fff', PAPER, INK]} />
      </Sheet>}
      {f < T.m + 10 && <Sheet f={f} t={T.b} bg={NIGHT} how="swing"><Wage f={f} copy={copy} /></Sheet>}
      {f < T.c + 1 && <Sheet f={f} t={T.m} bg={PAPER} how="pull"><Miss f={f} copy={copy} /></Sheet>}
      {f < T.n + 1 && <Sheet f={f} t={T.c} bg={RED} y={-2000} rot={-6}><Place f={f} /></Sheet>}
      {f >= T.n - 9 && f < T.d + 1 && <Sheet f={f} t={T.n} bg={NIGHT} how="swing"><Night f={f} copy={copy} /></Sheet>}
      {f < T.r + 1 && <Sheet f={f} t={T.d} bg={PAPER} x={-1200} rot={7}><Contract f={f} /></Sheet>}
      {f >= T.r - 9 && f < T.e + 1 && <Sheet f={f} t={T.r} bg={RED} x={1200} rot={6}><BackPay f={f} copy={copy} /></Sheet>}
      {!over && <Sheet f={f} t={T.e} bg={LIME} y={2000} rot={-8}><End f={f} copy={copy} /></Sheet>}
      {f >= T.loop && <AbsoluteFill style={over ? {} : {transform: `translateY(${(1 - drop) * -H * 1.1}px) rotate(${(1 - drop) * -7}deg)`}}><Page2 f={0} copy={copy} hero={<HeroCat f={0} />} /></AbsoluteFill>}
      <Audio src={staticFile('sound3.wav')} />
    </AbsoluteFill>
  );
};
