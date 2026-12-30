// The richer layer of "Lương làm thêm": the cat from second zero, two extra scenes (night shift, back pay) and props for the others.
import React from 'react';
import {Easing} from 'remotion';
import {SERIF, HAND as SANS} from './fonts';
import {PAL, at, spr, box, rnd, boil, ring, tip, ink} from './Page2';
import {Cat, Hand} from './Cat';
import {Words, Chat, Bill, vnd} from './Luong';
import H2 from './hook2.json';
import T from './luong.json';
const {PAPER, INK, LIME, RED} = PAL, W = 1080, H = 1920, WHITE = '#FBF8F0';
const txt = (fontSize, extra) => ({fontFamily: SANS, fontWeight: 800, fontSize, letterSpacing: '-0.03em', whiteSpace: 'nowrap', ...extra});
const Full = ({children}) => <svg width={W} height={H} style={box(0, 0, {overflow: 'visible'})} strokeLinejoin="round" strokeLinecap="round">{children}</svg>;

// 0. he reads the ad, loses it, leaps on a giant marker, rides it through the headline, jumps down
export const HeroCat = ({f}) => {
  const SW = H2.strike, END = SW + 12, UP = SW - 10, HOME = [858, 1765];
  const inn = at(f, SW - 8, SW - 1, 0, 1, Easing.out(Easing.cubic)), out = at(f, END, H2.wrong + 5, 0, 1, Easing.in(Easing.quad));
  const [tx, ty] = tip(f < SW ? 0 : ink(f)), px = tx + (1 - inn) * 1000 + out * 1100, py = ty + (1 - inn) * 300 + out * 700;
  const lean = 0.5 - 0.9 * (tx - 130) / 820, sx = tx + Math.sin(lean) * 390, sy = ty + Math.cos(lean) * 390 + 40;
  const u = at(f, UP, SW - 1, 0, 1, Easing.inOut(Easing.sin)), d = at(f, END + 1, END + 9, 0, 1, Easing.in(Easing.sin)), on = u * (1 - d);
  const x = HOME[0] + (sx - HOME[0]) * on, y = HOME[1] + (sy - HOME[1]) * on - Math.sin(u * Math.PI) * 170 - Math.sin(d * Math.PI) * 60;
  const sq = (f > UP - 5 && f < UP ? 0.2 : 0) + ring(f - END - 9, 0.24, 1.1, 4), air = on > 0.01;
  return <>
    {f >= SW - 8 && out < 1 && <Full><g transform={`translate(${px} ${py}) rotate(${-lean * 57.3 + out * 40})`}>
      <path d="M-46 96 h92 v560 q0 26 -26 26 h-40 q-26 0 -26 -26z" fill={RED} stroke={INK} strokeWidth={11} /><path d="M-46 96 L-18 26 h36 L46 96z" fill={INK} stroke={INK} strokeWidth={11} /><path d="M-15 28 L0 -4 L15 28z" fill={RED} stroke={INK} strokeWidth={8} /><path d="M-22 140 v430" stroke="#fff" strokeWidth={13} opacity={0.75} /><path d="M-46 600 h92" stroke={INK} strokeWidth={11} />
    </g></Full>}
    <Cat f={f} x={x} y={y} s={0.86 - 0.16 * on} rot={-lean * 34 * on * (f >= SW ? 1 : inn)} squash={sq} sticker ground={!air} keys={[{t: 0, mood: 'ok', look: [-1, -0.4], lean: -4}, {t: 12, mood: 'think', arms: [[14, 10], [44, 112]], look: [-1.1, -0.6], lean: -7}, {t: 24, mood: 'wow', arms: [[40, 30], [40, 30]], look: [-1, -1], lean: 6}, {t: 33, mood: 'mad', arms: [[52, -100], [52, -100]], look: [-0.6, -1], lean: 3}, {t: UP, mood: 'mad', arms: [[120, 10], [120, 10]], look: [-0.4, -1], lean: -4}, {t: SW, mood: 'mad', arms: [[62, -30], [62, -30]], look: [-0.3, -0.8], lean: 0}, {t: END + 1, mood: 'wow', arms: [[112, 10], [112, 10]], look: [0, 1], lean: 5}, {t: END + 14, mood: 'mad', arms: [[54, -100], [14, 10]], look: [-0.6, -0.9], lean: -5}, {t: H2.flip + 3, mood: 'happy', arms: [[132, 12], [16, 10]], look: [-0.5, -0.8], lean: 4}]} />
  </>;
};

// A. a window: the old year is still dark, then the fireworks
export const Window = ({f}) => {
  const d = f - T.tear - 4, s = spr(f, T.a + 6, 11, 150);
  const boom = (k, x, y, t, c) => { const u = d - t; if (u < 0 || u > 26) return null; const r0 = at(u, 4, 26, 4, 62), r1 = at(u, 0, 14, 0, 74, Easing.out(Easing.cubic)); return <g key={k} transform={`translate(${x} ${y})`} opacity={at(u, 16, 26, 1, 0)}>{Array.from({length: 10}, (_, i) => <path key={i} d={`M0 ${-Math.min(r0, r1)} V${-r1}`} stroke={c} strokeWidth={8} transform={`rotate(${i * 36 + k * 9})`} />)}</g>; };
  return <Full><g transform={`translate(836 800) scale(${s}) rotate(${ring(f - T.a, 5, 0.8, 8) + 1.5})`}>
    <clipPath id="pane"><rect x={-140} y={-165} width={280} height={330} /></clipPath>
    <rect x={-152} y={-177} width={304} height={354} fill={WHITE} stroke={INK} strokeWidth={8} /><rect x={-140} y={-165} width={280} height={330} fill="#191919" />
    <g clipPath="url(#pane)">{[[-100, -120], [70, -135], [110, -60], [-50, -70], [20, -20]].map(([x, y], k) => <circle key={k} cx={x} cy={y} r={3 + 2 * Math.sin(f / 5 + k * 2)} fill="#fff" />)}
      <path d="M-140 165 V70 h50 v-34 h54 v54 h30 v-74 h60 v50 h36 v-26 h50 V165z" fill="#3A3A38" />{[[-76, 60], [-60, 88], [12, 40], [34, 66], [112, 84], [-118, 100]].map(([x, y], k) => <rect key={k} x={x} y={y} width={13} height={15} fill={LIME} opacity={rnd(Math.floor(f / 20) + k) > 0.3 ? 1 : 0.2} />)}
      {[boom(0, -60, -70, 0, LIME), boom(1, 62, -90, 9, '#fff'), boom(2, 0, -30, 18, RED), boom(3, -70, -90, 32, '#fff'), boom(4, 74, -50, 42, LIME), boom(5, -20, -96, 54, RED)]}
    </g><path d="M0 -165 V165 M-140 0 H140" stroke={WHITE} strokeWidth={13} /><path d="M0 -165 V165 M-140 0 H140" stroke={INK} strokeWidth={4} /><rect x={-172} y={172} width={344} height={24} rx={6} fill={WHITE} stroke={INK} strokeWidth={8} />
  </g></Full>;
};

// M. the calculator types what the receipts say
export const Calculator = ({f, n, gap}) => {
  const s = spr(f, T.m + 20, 10, 150), press = Math.floor((f - T.m) / 4), busy = f < T.m + 48 || (f >= T.twenty && f < T.twenty + 27);
  const show = f < T.m + 34 ? '18.000×5' : f < T.miss ? '27.400×5' : f < T.twenty ? vnd(gap) : `${vnd(gap)}×${n}`;
  return <div style={box(700, 1396, {width: 214, height: 268, transformOrigin: '50% 100%', transform: `translateY(${(1 - s) * 600}px) rotate(${5 + (busy ? boil(f, 4, 1.2) : 0)}deg)`})}>
    <div style={box(0, 0, {width: 214, height: 268, boxSizing: 'border-box', background: WHITE, border: `6px solid ${INK}`, borderRadius: 22, boxShadow: '12px 14px 0 rgba(23,21,15,.25)'})} />
    <div style={box(20, 20, {...txt(30), width: 174, height: 54, boxSizing: 'border-box', background: LIME, border: `5px solid ${INK}`, borderRadius: 8, textAlign: 'right', paddingRight: 8, lineHeight: '42px', color: INK})}>{show}</div>
    {Array.from({length: 12}, (_, k) => { const hot = busy && Math.floor(rnd(press) * 12) === k; return <div key={k} style={box(20 + (k % 4) * 45, 90 + Math.floor(k / 4) * 54, {width: 38, height: 42, boxSizing: 'border-box', borderRadius: 9, border: `5px solid ${INK}`, background: hot ? INK : k % 4 === 3 ? RED : '#D8D1C0', transform: `translateY(${hot ? 5 : 0}px)`})} />; })}
  </div>;
};

// C. a street, not a diagram
export const Street = ({f}) => {
  const s = spr(f, T.c + 7, 10, 150), sway = Math.sin(f / 13) * 2.5;
  return <Full>
    {[0, 1, 2].map((k) => { const x = 1180 - (f - T.c) * (5 + k) - k * 150, y = 640 + k * 46 + Math.sin(f / 9 + k) * 12, w = Math.sin(f * 0.7 + k * 2) * 15; return <path key={k} d={`M${x - 28} ${y - w} Q${x - 10} ${y - 13} ${x} ${y} Q${x + 10} ${y - 13} ${x + 28} ${y - w}`} fill="none" stroke={INK} strokeWidth={7} />; })}
    <g transform={`translate(452 1402) scale(${s})`}><path d="M0 0 V-120" stroke={INK} strokeWidth={17} /><g transform={`rotate(${sway} 0 -90)`}><path d="M-46 -112 C-86 -128 -78 -186 -44 -190 C-44 -240 40 -246 44 -194 C84 -186 84 -122 44 -112 C22 -96 -22 -96 -46 -112Z" fill="#9BB52C" stroke={INK} strokeWidth={7} /><path d="M-30 -150 q14 14 28 0 M8 -180 q12 12 24 0" fill="none" stroke={INK} strokeWidth={5} /></g></g>
    <g transform={`translate(962 1402) scale(${s})`}><path d="M-30 0 l-7 -52 h74 l-7 52z" fill={WHITE} stroke={INK} strokeWidth={6} /><path d={`M0 -52 Q${-24 + sway} -100 -40 -112 M0 -52 Q${sway * 2} -110 ${sway * 3} -132 M0 -52 Q${24 + sway} -96 42 -104`} fill="none" stroke={INK} strokeWidth={10} /></g>
  </Full>;
};
// D. a cup gone cold while he reads the small print
export const Cup = ({f}) => { const s = spr(f, T.d + 18, 9, 150); return <Full><g transform={`translate(860 1690) scale(${s})`}><ellipse cx={0} cy={6} rx={92} ry={14} fill={INK} opacity={0.18} /><path d="M58 -84 q48 -4 42 30 q-6 32 -54 24" fill="none" stroke={INK} strokeWidth={11} /><path d="M-64 -104 h128 l-14 104 h-100z" fill={WHITE} stroke={INK} strokeWidth={8} /><path d="M-60 -74 h120 l-4 28 h-112z" fill={RED} />{[-24, 18].map((x, k) => <path key={k} d={`M${x} -122 q${12 * Math.sin(f / 8 + k)} -20 0 -36 q${-12 * Math.sin(f / 8 + k)} -18 0 -34`} fill="none" stroke={INK} strokeWidth={6} opacity={0.45} />)}</g></Full>; };

// N. the night shift: the clock runs from 22:00 to 6:00, the moon crosses, the town goes dark
export const Night = ({f, copy}) => {
  const t = T.n, go = at(f, t + 14, t + 78, 0, 1, Easing.inOut(Easing.sin)), hour = 22 + go * 8, hh = Math.floor(hour) % 24, base = copy.zones[0][1], add = base * 0.3, p = at(f, T.plus, T.plus + 16, 0, 1, Easing.out(Easing.cubic)), k = 0.0225, cs = spr(f, t + 6, 10, 150), sum = spr(f, T.plus + 22, 9, 200), late = f >= T.plus - 6;
  const mx = 600 + 290 * go, my = 690 - Math.sin(go * Math.PI) * 60, on = (i) => rnd(i * 3.7) > go * 0.95 - 0.05;
  return <>
    <Full>
      {Array.from({length: 26}, (_, i) => { const r = 2.5 + 3 * rnd(i) + 2 * Math.sin(f / 7 + i * 1.9); return <path key={i} transform={`translate(${40 + rnd(i + 3) * 1000} ${450 + rnd(i + 60) * 560}) scale(${Math.max(0.2, r / 6)})`} d="M0 -12 Q1 -1 12 0 Q1 1 0 12 Q-1 1 -12 0 Q-1 -1 0 -12Z" fill="#fff" opacity={0.75} />; })}
      <g transform={`translate(${mx} ${my}) rotate(${-14 + go * 20}) scale(${cs})`}><path d="M24 -92 A92 92 0 1 0 84 48 A76 76 0 0 1 24 -92Z" fill="#F4EEDF" stroke="#F4EEDF" strokeWidth={6} /><circle cx={-34} cy={12} r={12} fill="#D3CBB6" /><circle cx={-8} cy={56} r={8} fill="#D3CBB6" /></g>
      {/* the town */}
      {[[-20, 190, 330], [160, 150, 250], [300, 170, 390], [900, 220, 360]].map(([x, w, h], b) => <g key={b}><rect x={x} y={1560 - h} width={w} height={h} fill="#262623" stroke="#000" strokeWidth={6} />{Array.from({length: 12}, (_, i) => { const wy = 1560 - h + 30 + Math.floor(i / 3) * 62; return wy > 1500 ? null : <rect key={i} x={x + 24 + (i % 3) * (w - 60) / 2.4} y={wy} width={26} height={34} fill={on(b * 12 + i) ? '#F4EEDF' : '#3A3A36'} />; })}</g>)}
    </Full>
    <Hand f={f} k={6}><Full>
      {/* the shop that never sleeps */}
      <rect x={500} y={1240} width={390} height={320} fill={WHITE} stroke={INK} strokeWidth={8} /><rect x={530} y={1366} width={330} height={194} fill={LIME} stroke={INK} strokeWidth={7} />
      <path d="M530 1476 h330" stroke={INK} strokeWidth={8} />{[0, 1, 2, 3].map((i) => <g key={i} transform={`translate(${575 + i * 40 + (i > 1 ? 120 : 0)} 1472)`}><path d="M-13 -44 h26 l-5 44 h-16z" fill="#fff" stroke={INK} strokeWidth={5} /><path d="M2 -44 l7 -24" stroke={RED} strokeWidth={6} /></g>)}
      {Array.from({length: 8}, (_, i) => <path key={i} d={`M${476 + i * 54.8} 1262 h54.8 v62 a27.4 24 0 0 1 -54.8 0z`} fill={i % 2 ? WHITE : RED} stroke={INK} strokeWidth={7} />)}
      <rect x={560} y={1182} width={270} height={74} fill={f % 47 < 3 ? '#8E8778' : '#fff'} stroke={INK} strokeWidth={7} />
      {/* street lamp */}
      <path d="M430 1562 V1200 q0 -44 44 -44" fill="none" stroke="#000" strokeWidth={22} /><path d="M430 1562 V1200 q0 -44 44 -44" fill="none" stroke="#8E8778" strokeWidth={13} /><path d="M462 1144 h52 l14 34 h-80z" fill="#8E8778" stroke={INK} strokeWidth={6} />
      {[0, 1].map((i) => <circle key={i} cx={488 + Math.cos(f / 5 + i * 3) * (34 + i * 12)} cy={1214 + Math.sin(f / 3.4 + i * 2) * 22} r={6} fill="#fff" />)}
      <path d="M-60 1562 H1140" stroke="#F4EEDF" strokeWidth={8} />
    </Full><div style={box(560, 1190, {...txt(44), width: 270, textAlign: 'center', color: INK})}>TRÀ SỮA</div></Hand>
    <svg width={W} height={H} style={box(0, 0)}><path d="M454 1180 h68 L640 1558 H310z" fill={LIME} opacity={f % 61 < 2 ? 0.05 : 0.17} /></svg>
    {!late ? <Words f={f} t={t} text={'Làm ca đêm từ 22h\ntới 6h sáng thì sao?'} top={170} size={94} color="#fff" /> : <Words f={f} t={T.plus - 6} text={'Mỗi giờ phải cộng\nthêm ít nhất 30%!'} top={170} size={102} color="#fff" />}
    {/* clock */}
    <Full><g transform={`translate(270 640) scale(${cs}) rotate(${(f - t) % 8 < 2 && go > 0 && go < 1 ? 2 : -1})`}>
      <circle r={158} fill={WHITE} stroke={INK} strokeWidth={8} /><circle r={158} fill="none" stroke={RED} strokeWidth={18} />
      <path d={`M0 0 L${(118 * Math.sin(-Math.PI / 3)).toFixed(1)} ${(-118 * Math.cos(Math.PI / 3)).toFixed(1)} A118 118 0 ${go > 0.75 ? 1 : 0} 1 ${118 * Math.sin(-Math.PI / 3 + go * Math.PI * 4 / 3)} ${-118 * Math.cos(-Math.PI / 3 + go * Math.PI * 4 / 3)}Z`} fill={LIME} opacity={go > 0.005 ? 1 : 0} />
      {Array.from({length: 12}, (_, i) => <path key={i} d={`M0 -${i % 3 ? 126 : 112} V-140`} stroke={INK} strokeWidth={i % 3 ? 7 : 11} transform={`rotate(${i * 30})`} />)}
      <path d="M0 12 V-72" stroke={INK} strokeWidth={17} transform={`rotate(${hour * 30})`} /><path d="M0 18 V-108" stroke={INK} strokeWidth={10} transform={`rotate(${hour * 360})`} /><circle r={14} fill={RED} stroke={INK} strokeWidth={6} />
    </g></Full>
    <div style={box(170, 762, {...txt(50), width: 200, textAlign: 'center', background: INK, color: LIME, border: `5px solid ${WHITE}`, borderRadius: 14, padding: '0 0 6px', transform: `scale(${cs}) rotate(-2deg)`})}>{String(hh).padStart(2, '0')}:{String(Math.floor((hour % 1) * 6) * 10).padStart(2, '0')}</div>
    {/* the extra 30%, drawn to scale */}
    {late && <div style={box(90, 880, {transform: `translateY(${(1 - spr(f, T.plus - 6, 11, 170)) * 80}px)`, opacity: at(f, T.plus - 6, T.plus - 1, 0, 1)})}>
      <div style={{display: 'flex', height: 96}}>
        <div style={{...txt(52), width: base * k, boxSizing: 'border-box', background: WHITE, color: INK, border: `6px solid ${INK}`, outline: '4px solid #fff', lineHeight: '80px', paddingLeft: 18}}>{vnd(base)}đ ban ngày</div>
        <div style={{...txt(52), width: add * k * p, overflow: 'hidden', boxSizing: 'border-box', background: LIME, color: INK, border: p > 0.05 ? `6px solid ${INK}` : 0, lineHeight: '80px', textAlign: 'center', transformOrigin: '0 50%', transform: `rotate(${ring(f - T.plus - 14, 7, 0.8, 7)}deg)`}}>+30%</div>
      </div>
    </div>}
    {f >= T.plus + 22 && <div style={box(90, 996, {display: 'flex', alignItems: 'baseline', transformOrigin: '0 50%', transform: `scale(${sum}) rotate(-1.5deg)`})}><span style={txt(118, {color: LIME, letterSpacing: '-0.05em'})}>{vnd(base * 1.3)}đ</span><span style={txt(42, {color: '#fff', marginLeft: 20})}>1 giờ đêm, vùng I</span></div>}
    <Cat f={f} x={250} y={1575} s={0.86} sticker ground={false} keys={[{t: 0, mood: 'ok', look: [0.4, -1], lean: 3}, {t: t + 26, mood: 'sleepy', arms: [[14, 10], [46, 112]], look: [0, 0.6], lean: -6}, {t: t + 50, mood: 'sleepy', arms: [[14, 10], [14, 10]], look: [0.4, 1], lean: 9}, {t: T.plus, mood: 'wow', arms: [[40, 30], [40, 30]], look: [0.7, -1.2], lean: -5}, {t: T.plus + 22, mood: 'happy', arms: [[136, 12], [130, 12]], look: [0.5, -0.9], lean: 4}, {t: T.plus + 50, mood: 'happy', arms: [[60, 40], [126, 12]], look: [0.6, -0.6], lean: -4}]} />
  </>;
};

// R. underpaid already? the till has to give it back, with interest
const Keep = ({f, i, name, children}) => { const t = T.keep[i], s = spr(f, t, 9, 190); return f < t ? null : <div style={box(436 + i * 187, 1330, {width: 180, transformOrigin: '50% 100%', transform: `translateY(${(1 - s) * 160}px) rotate(${[-4, 2, 5][i] + (1 - s) * 20}deg)`})}>
  <div style={{height: 220, boxSizing: 'border-box', background: WHITE, border: `6px solid ${INK}`, borderRadius: 16, boxShadow: `9px 10px 0 ${INK}`}}><svg width={168} height={150} viewBox="0 0 168 150" strokeLinejoin="round" strokeLinecap="round">{children}</svg><div style={txt(31, {textAlign: 'center', color: INK, lineHeight: 1.1})}>{name}</div></div></div>; };
export const BackPay = ({f, copy}) => {
  const t = T.r, gap = (copy.zones[0][1] - 18000) * 100, open = spr(f, T.till, 8, 180), s = spr(f, t + 5, 11, 150), jolt = ring(f - T.till, 0.12, 1.1, 5), a = spr(f, T.till + 12, 9, 200), b = spr(f, T.till + 30, 8, 190), keep = f >= T.keep[0] - 10;
  return <>
    <Full>{[0, 1, 2, 3, 4, 5].map((i) => <path key={i} d={`M${-40 + i * 230} 460 v${40} m115 60 v40`} stroke="#B92612" strokeWidth={14} />)}<path d="M-60 1420 H1140" stroke={INK} strokeWidth={8} /></Full>
    {!keep ? <Words f={f} t={t} text={'Lỡ bị trả thiếu rồi?\nChủ phải trả lại đủ.'} top={170} size={98} color="#fff" /> : <Words f={f} t={T.keep[0] - 10} text={'Muốn đòi thì nhớ\ngiữ mấy thứ này:'} top={170} size={104} color="#fff" />}
    <Hand f={f} k={7}><Full><g transform={`translate(700 ${830 + (1 - s) * 900}) scale(${1 + jolt}, ${1 - jolt})`}>
      <path d="M-150 -10 L-120 -190 H150 L190 -10z" fill={WHITE} stroke={INK} strokeWidth={9} /><rect x={-104} y={-286} width={240} height={100} rx={12} fill={INK} stroke={INK} strokeWidth={9} />
      {Array.from({length: 12}, (_, i) => <rect key={i} x={-98 + (i % 6) * 40} y={-150 + Math.floor(i / 6) * 48} width={29} height={32} rx={6} fill={i === 11 ? RED : i % 5 === 2 ? LIME : '#D8D1C0'} stroke={INK} strokeWidth={5} transform={`translate(0 ${f > t + 18 && f < T.till && Math.floor(rnd(Math.floor(f / 3)) * 12) === i ? 6 : 0})`} />)}
      <rect x={-196} y={-10} width={426} height={112} fill="#8E8778" stroke={INK} strokeWidth={9} /><g transform={`translate(${-60 * open} ${26 * open})`}><rect x={-186} y={8} width={406} height={78} fill={WHITE} stroke={INK} strokeWidth={9} />{[-120, -30, 60, 150].map((x, i) => <path key={i} d={`M${x} 14 v60`} stroke={INK} strokeWidth={5} />)}<circle cx={17} cy={48} r={12} fill={INK} /></g>
    </g></Full><div style={box(608, 558 + (1 - s) * 900, {...txt(58), width: 216, textAlign: 'right', color: LIME})}>{f < T.till ? '18.000' : 'TRẢ BÙ'}</div></Hand>
    {f >= T.till && Array.from({length: 9}, (_, i) => { const u = (f - T.till - i * 4) / 24; if (u < 0 || u > 1) return null; return <Bill key={i} x={620 - 390 * u + Math.sin(u * 6 + i) * 30} y={860 + 460 * u * u - Math.sin(u * Math.PI) * (230 + 60 * rnd(i))} r={-20 + Math.sin(u * 9 + i) * 24} s={0.85 - 0.3 * u} flap={Math.sin(f * 1.2 + i)} />; })}
    {f >= T.till + 12 && <div style={box(90, 980, {display: 'flex', alignItems: 'center', color: INK})}>
      <div style={{...txt(66), background: LIME, border: `6px solid ${INK}`, padding: '8px 24px 16px', boxShadow: `10px 12px 0 ${INK}`, transform: `scale(${a}) rotate(-2deg)`}}>phần thiếu</div>
      <div style={txt(120, {color: '#fff', margin: '0 24px', lineHeight: 0.8, transform: `scale(${b}) rotate(${(1 - b) * 180}deg)`})}>+</div>
      <div style={{...txt(66), background: WHITE, border: `6px solid ${INK}`, padding: '8px 24px 16px', boxShadow: `10px 12px 0 ${INK}`, transform: `scale(${b}) rotate(2deg)`}}>tiền lãi</div></div>}
    {f >= T.till + 34 && <div style={box(90, 1126, {...txt(46), color: '#fff', opacity: at(f, T.till + 34, T.till + 40, 0, 1)})}>20 ca kia là {vnd(gap)}đ, cộng lãi nữa</div>}
    <Keep f={f} i={0} name="lịch làm"><rect x={36} y={34} width={96} height={92} fill="#fff" stroke={INK} strokeWidth={7} /><path d="M36 60 h96" stroke={RED} strokeWidth={16} /><path d="M58 24 v20 M110 24 v20" stroke={INK} strokeWidth={9} />{[0, 1, 2, 3, 4, 5].map((k) => <rect key={k} x={48 + (k % 3) * 27} y={78 + Math.floor(k / 3) * 22} width={16} height={13} fill={k % 2 ? LIME : INK} />)}</Keep>
    <Keep f={f} i={1} name="tin nhắn"><path d="M26 28 h94 a14 14 0 0 1 14 14 v30 a14 14 0 0 1 -14 14 h-66 l-24 20 v-20 h-4 z" fill={INK} stroke={INK} strokeWidth={6} /><path d="M46 48 h66 M46 66 h40" stroke="#fff" strokeWidth={8} /><rect x={78} y={98} width={68} height={34} rx={14} fill={LIME} stroke={INK} strokeWidth={6} /></Keep>
    <Keep f={f} i={2} name="bảng lương"><path d="M42 22 h84 v110 l-14 -10 l-14 10 l-14 -10 l-14 10 l-14 -10 l-14 10z" fill="#fff" stroke={INK} strokeWidth={7} /><path d="M58 46 h52 M58 66 h34" stroke={INK} strokeWidth={7} /><rect x={56} y={82} width={56} height={20} fill={RED} /></Keep>
    <Cat f={f} x={192} y={1600} s={0.8} keys={[{t: 0, mood: 'cry', arms: [[14, 10], [14, 10]], look: [0.8, 0.2], lean: -4}, {t: t + 20, mood: 'mad', arms: [[52, -100], [100, -6]], look: [0.9, -1], lean: 9}, {t: T.till + 3, mood: 'wow', arms: [[118, 14], [118, 14]], look: [0.8, -1.2], lean: -7}, {t: T.till + 20, mood: 'happy', arms: [[128, 14], [122, 14]], look: [0.4, -1], lean: 5}, {t: T.keep[0] - 2, mood: 'ok', arms: [[14, 10], [84, 4]], look: [1, 0.1], lean: 6}, {t: T.keep[2] + 8, mood: 'happy', arms: [[16, 10], [88, 4]], look: [0.9, 0], lean: -4}]} />
  </>;
};
// E. leftover question marks drift up behind the punchline
export const Marks18 = ({f}) => <>{Array.from({length: 9}, (_, i) => { const u = ((f - T.e) * (2 + 2 * rnd(i)) + rnd(i + 20) * 1900) % 2100; return f < T.alo ? null : <div key={i} style={box(40 + rnd(i + 5) * 960, 2000 - u, {fontFamily: SERIF, fontWeight: 900, fontSize: 90 + 90 * rnd(i + 9), color: INK, opacity: 0.1, transform: `rotate(${Math.sin(f / 14 + i) * 18}deg)`})}>?</div>; })}</>;
