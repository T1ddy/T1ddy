// "Lương làm thêm": the hook page, then five retro posters slapped on top of each other, one idea each.
// Poster layout: plain-words line on top, credits row, one giant word cut out of the same sky as the picture under it.
import React from 'react';
import {AbsoluteFill, Audio, Img, staticFile, useCurrentFrame, Easing} from 'remotion';
import {SERIF, SANS} from './fonts';
import {Page2, camera2, PAL, at, spr, box, rnd, boil, ring} from './Page2';
import T from './luong.json';
const {RED} = PAL, INK = '#14202B', CREAM = '#FDEFEA', SUN = '#F7A35C', W = 1080, H = 1920, TOP = 800, X0 = 60, X1 = 1020;
const vnd = (n) => n.toLocaleString('de-DE');

// a poster flies in, hits, and everything on screen feels it
const Sheet = ({f, t, bg, x = 0, y = 0, rot = 0, children}) => {
  if (f < t - 7) return null;
  const off = 1 - at(f, t - 7, t, 0, 1, Easing.in(Easing.quad)), d = f - t;
  return (
    <div style={{position: 'absolute', inset: 0, transform: `translate(${x * off + ring(d, 14 * Math.sign(x), 1.8, 3.5)}px, ${y * off + ring(d, 20 * Math.sign(y), 1.8, 3.5)}px) rotate(${rot * off + ring(d, 0.7, 1.5, 4)}deg) scale(${1 + 0.05 * off})`}}>
      <div style={{position: 'absolute', inset: -90, background: bg, boxShadow: '0 0 60px rgba(0,0,0,.45)'}} />
      {children}
      <Img src={staticFile('grain.png')} style={{position: 'absolute', inset: -90, width: W + 180, height: H + 180, mixBlendMode: 'multiply', opacity: 0.45}} />
    </div>
  );
};
const Words = ({f, t, text, top, size, color = INK, font = SANS, left = 90, width = 880, step = 2, lh = 1.14}) => (
  <div style={box(left, top, {width, color, fontFamily: font, fontWeight: font === SERIF ? 900 : 800, fontSize: size, lineHeight: lh, letterSpacing: '-0.035em'})}>
    {text.split('\n').map((l, j, all) => <div key={j} style={{whiteSpace: 'nowrap'}}>{l.split(' ').map((w, k) => {
      const n = all.slice(0, j).join(' ').split(' ').filter(Boolean).length + k, s = spr(f, t + n * step, 11, 230);
      return <span key={k} style={{display: 'inline-block', marginRight: '0.24em', opacity: Math.min(1, s * 3), transformOrigin: '0% 100%', transform: `translateY(${(1 - s) * 70}px) rotate(${(1 - s) * 9}deg) scale(1, ${0.6 + 0.4 * s})`}}>{w}</span>;
    })}</div>)}
  </div>
);
const Chat = ({f, t, text, top, bg = CREAM, fg = INK, right = 110, size = 54}) => {
  if (f < t) return null;
  const s = spr(f, t, 10, 220);
  return <div style={{position: 'absolute', right, top, transformOrigin: '100% 100%', transform: `scale(${s}) rotate(${(1 - s) * 16 - 2 + boil(f, 5, 0.4)}deg)`, background: bg, color: fg, border: `5px solid ${INK}`, borderRadius: '44px 44px 8px 44px', fontFamily: SANS, fontWeight: 800, fontSize: size, lineHeight: 1.15, padding: '18px 36px 24px', letterSpacing: '-0.025em', whiteSpace: 'nowrap'}}>{text}</div>;
};
// letters are born out of the picture: they rise from its top edge, one after another. `swap` drops the last letter and grows a new one.
const wordOffsets = (f, t, word, swap) => [...word].map((c, i, all) => {
  const last = swap && i === all.length - 1;
  if (last && f >= swap.at) return {c: swap.to, y: (1 - spr(f, swap.at + 3, 10, 190)) * 420};
  if (last && f >= swap.at - 7) return {c, y: at(f, swap.at - 7, swap.at, 0, 420, Easing.in(Easing.quad))};
  return {c, y: (1 - spr(f, t + i * 2.2, 11, 170)) * 420 + ring(f - t - 16 - i * 2, 5, 0.5, 9)};
});
const Bars = ({x, y, w, h, seed}) => {
  const out = []; let k = 0, q = 0;
  while (q < w - 10) { const a = 2 + Math.floor(rnd(seed * 100 + k) * 4) * 2, b = 2 + Math.floor(rnd(seed * 100 + k + 50) * 3) * 2; out.push(<rect key={k} x={q} width={a} height={h} fill={INK} />); q += a + b; k++; }
  return <div style={box(x - 12, y - 10, {width: w + 20, height: h + 16, background: CREAM})}><svg width={w} height={h} style={box(12, 10)}>{out}</svg></div>;
};
const CREDITS = [['Chuyện', 'Lương làm thêm', 60], ['Áp dụng', '01.01.2027', 318], ['Nguồn', 'NĐ 399/2026', 520], ['Kể bởi', 'Thời Báo Ủa Alo', 744]];
const Poster = ({f, t, n, word, size, cap, swap, ground, x = X0 - 6, children}) => {
  const letters = wordOffsets(f, t + 1, word, swap), zoom = 1 + 0.16 * (1 - spr(f, t, 30, 60)), d = f - t, id = `cut${n}`;
  let prev = 0;
  return (
    <>
      <svg width={0} height={0} style={{position: 'absolute'}}><defs><clipPath id={id} clipPathUnits="userSpaceOnUse">
        <rect x={X0} y={TOP} width={X1 - X0} height={H - TOP + 90} />
        <text x={x} y={TOP + 5} fontFamily="Be Vietnam Pro" fontWeight={800} fontSize={size} letterSpacing="-0.05em">{letters.map(({c, y}, i) => { const dy = y - prev; prev = y; return <tspan key={i} dy={dy}>{c === ' ' ? '\u00a0' : c}</tspan>; })}</text>
      </clipPath></defs></svg>
      <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H + 90, clipPath: `url(#${id})`}}>
        <div style={{position: 'absolute', inset: 0, transformOrigin: '50% 60%', transform: `scale(${zoom})`}}>
          <Img src={staticFile(`sky${n}.jpg`)} style={box(-75, 400, {width: 1250, height: 1616})} />
          <Img src={staticFile(`cloud${n}.png`)} style={box(-85 + d * (n % 2 ? 0.42 : -0.42), 400 - d * 0.16 + (zoom - 1) * 300, {width: 1250, height: 1616})} />
        </div>
      </div>
      {[[62, 62], [958, 62]].map(([cx, cy], k) => <svg key={k} width={60} height={60} style={box(cx, cy, {transform: `rotate(${(1 - spr(f, t + 3, 12, 130)) * 180}deg)`})}><path d="M30 2V58M2 30H58" stroke={INK} strokeWidth={5} /></svg>)}
      {CREDITS.map(([a, b, cx], k) => <div key={a} style={box(cx, TOP - cap - 104, {fontFamily: SANS, fontSize: 27, lineHeight: 1.3, letterSpacing: '0.02em', color: INK, whiteSpace: 'nowrap', opacity: at(f, t + 4 + k * 2, t + 9 + k * 2, 0, 1)})}><b style={{fontWeight: 800}}>{a} -</b><br /><span style={{fontWeight: 500}}>{b}</span></div>)}
      {ground && <div style={box(X0, ground, {width: X1 - X0, height: H, background: INK, opacity: 0.88})} />}
      <Bars x={400} y={1668} w={280} h={66} seed={n} />
      <div style={box(388, 1742, {width: 300, textAlign: 'center', background: CREAM, color: INK, fontFamily: SANS, fontWeight: 500, fontSize: 24, lineHeight: '34px'})}>poster số 00{n}/005</div>
      {children}
    </>
  );
};
const Tag = ({x, y, size, s = 1, rot = 0, children, bg = CREAM, fg = INK, center}) => <div style={box(x, y, {transform: `${center ? 'translateX(-50%) ' : ''}scale(${s}) rotate(${rot}deg)`, background: bg, color: fg, fontFamily: SANS, fontWeight: 800, fontSize: size, lineHeight: 1.2, padding: '3px 16px 7px', letterSpacing: '-0.025em', whiteSpace: 'nowrap'})}>{children}</div>;

// A. the calendar sheds 31 December
const Leaf = ({head, day, sub, style}) => (
  <div style={{position: 'absolute', left: 0, top: 0, width: 620, height: 720, background: '#FFF9F2', border: `6px solid ${INK}`, boxSizing: 'border-box', textAlign: 'center', color: INK, ...style}}>
    <div style={{background: RED, color: '#fff', fontFamily: SANS, fontWeight: 800, fontSize: 66, lineHeight: '130px', height: 130, borderBottom: `6px solid ${INK}`}}>{head}</div>
    <div style={{fontFamily: SERIF, fontWeight: 900, fontSize: 400, lineHeight: '430px', fontFeatureSettings: '"lnum"'}}>{day}</div>
    <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 56}}>{sub}</div>
  </div>
);
const Calendar = ({f}) => {
  const d = f - T.tear, wind = at(f, T.tear - 9, T.tear, 0, 1, Easing.in(Easing.quad)), g = Math.max(0, d), hit = ring(f - T.a - 2, 7, 0.8, 8) + ring(d, 5, 0.9, 7), grow = ring(d - 2, 0.07, 1, 5);
  return (
    <div style={box(430, 985, {width: 620, height: 720, transformOrigin: '50% -40px', transform: `rotate(${hit + 3 + Math.sin(f / 16) * 1.4}deg) scale(${0.68 * (1 + grow)})`})}>
      <div style={box(22, 26, {width: 620, height: 720, background: 'rgba(23,21,15,.28)'})} />
      <Leaf head="THÁNG 1" day="1" sub="năm 2027" />
      {g < 26 && <Leaf head="THÁNG 12" day="31" sub="năm 2026" style={{transformOrigin: '0% 0%', transform: `translate(${g * 26}px, ${g * g * 3.4 - g * 16}px) rotate(${wind * 9 + g * 5}deg) skewX(${-wind * 5}deg)`}} />}
      {[120, 470].map((x) => <div key={x} style={box(x, -46, {width: 30, height: 92, borderRadius: 16, background: INK})} />)}
    </div>
  );
};
const WIRES = [[60, 905, 1020, 985, 60], [60, 960, 1020, 1090, 70], [60, 1100, 1020, 1240, 60]];
const wireY = ([x0, y0, x1, y1, sag], x) => { const u = (x - x0) / (x1 - x0); return y0 + (y1 - y0) * u + sag * 2 * u * (1 - u); };
const Pole = ({f}) => {
  const sway = ring(f - T.a, 16, 0.7, 9) + ring(f - T.tear, 12, 0.8, 8), g = f - T.tear;
  return (
    <svg width={W} height={H} style={box(0, 0)}>
      <defs><clipPath id="blk"><rect x={X0} y={TOP} width={X1 - X0} height={H - TOP} /></clipPath></defs>
      <g clipPath="url(#blk)" stroke={INK} fill="none">
        {WIRES.map((w, k) => <path key={k} d={`M${w[0]} ${w[1]} Q540 ${(w[1] + w[3]) / 2 + w[4] + sway * (1 + k * 0.3)} ${w[2]} ${w[3]}`} strokeWidth={6} />)}
        <path d="M262 850 L214 2000" strokeWidth={34} /><path d="M120 918 L400 946" strokeWidth={20} /><path d="M140 1078 L380 1100" strokeWidth={18} />
        {[140, 200, 320, 380].map((x) => <path key={x} d={`M${x} ${912 + (x - 120) * 0.1} v-32`} strokeWidth={14} strokeLinecap="round" />)}
        <rect x={286} y={1140} width={74} height={116} rx={10} fill={INK} />
      </g>
      {[455, 505, 548, 960].map((x, k) => {
        const u = Math.max(0, g - k * 2), y0 = wireY(WIRES[0], x) + sway * 0.4, fly = u > 0, fx = x + (k % 2 ? 1 : 0.75) * u * 13, fy = y0 - 12 - u * 9 - u * u * 0.32, flap = Math.sin(f * 1.7 + k) * 20;
        if (u > 34) return null;
        return fly ? <path key={k} d={`M${fx - 30} ${fy - flap} Q${fx - 10} ${fy - 8} ${fx} ${fy + 4} Q${fx + 10} ${fy - 8} ${fx + 30} ${fy - flap}`} fill="none" stroke={INK} strokeWidth={9} strokeLinecap="round" />
          : <g key={k} transform={`translate(${x} ${y0 - 12 + (rnd(Math.floor(f / 9) + k * 7) > 0.8 ? -4 : 0)})`} fill={INK}><ellipse rx={12} ry={17} transform="rotate(18)" /><circle cx={7} cy={-17} r={9} /><path d="M14 -20 l12 4 l-12 4z M-6 10 l-12 20 l14 -8z" /></g>;
      })}
    </svg>
  );
};
// B. the wage counts up inside the giant number; coin stacks (bar height is proportional to the wage, from zero)
const PX = 0.0185, BASE = 1545;
const Stack = ({f, i, zone, value}) => {
  const n = Math.round(value / 2400), h = value * PX / n, x = 100 + i * 215, t = T.stacks[i], done = t + n * 1.4 + 6;
  return (
    <>
      {Array.from({length: n}, (_, k) => {
        const s = f - t - k * 1.4; if (s < 0) return null;
        const p = at(s, 0, 6, 0, 1, Easing.in(Easing.quad)), sq = ring(s - 6, 0.3, 1.3, 2.5), wob = (rnd(i * 20 + k) - 0.5) * 12;
        return <div key={k} style={box(x + wob, BASE - (k + 1) * h - (1 - p) * 420, {opacity: Math.min(1, p * 4), width: 176, height: h + 3, borderRadius: 14, boxSizing: 'border-box', background: k % 2 ? '#FFF3E2' : SUN, border: `5px solid ${INK}`, transformOrigin: '50% 100%', transform: `scale(${1 + sq * 0.4}, ${1 - sq})`, ...(k % 2 ? {} : {})})} />;
      })}
      <Tag x={x + 88} y={BASE - value * PX - 74} size={46} center s={f < done - 6 ? 0 : spr(f, done - 6, 9, 220)}>{vnd(value)}</Tag>
      <Tag x={x + 88} y={BASE + 16} size={36} center bg={INK} fg={CREAM} s={spr(f, t - 4, 12, 200)}>Vùng {zone}</Tag>
    </>
  );
};
const Wage = ({f, copy}) => {
  const [hi, lo] = [copy.zones[0][1], copy.zones[3][1]], sw = T.line - 12, low = f >= sw, len = at(f, T.line, T.line + 10, 0, 1, Easing.out(Easing.cubic)), e = Easing.out(Easing.cubic);
  const v = low ? at(f, sw, sw + 16, hi, lo, e) : at(f, T.roll, T.roll + 34, copy.before, hi, e), land = low ? sw + 16 : T.roll + 34, k = ring(f - land, 5, 1.1, 5);
  return (
    <Poster f={f} t={T.b} n={2} word={vnd(Math.round(v / 100) * 100) + 'đ'} size={233 + k} cap={172}>
      <Words f={f} t={low ? sw : T.b} text={low ? 'Vùng thấp nhất cũng\n19.400đ một giờ rồi.' : 'Cả nước chia 4 vùng.\nVùng I thì một giờ làm\nít nhất phải được:'} top={150} size={low ? 88 : 80} />
      <Tag x={90} y={TOP + 38} size={40} s={spr(f, low ? T.line : land, 11, 200)}>{low ? '18K còn thấp hơn cả vùng IV' : 'năm 2026 là 25.500đ'}</Tag>
      {copy.zones.map(([z, w], i) => <Stack key={z} f={f} i={i} zone={z} value={w} />)}
      {len > 0 && <>
        <div style={box(X0, BASE - 18000 * PX - 5, {width: (X1 - X0) * len, height: 0, borderTop: `11px dashed ${RED}`})} />
        <Tag x={640} y={BASE - 18000 * PX + 24} size={52} bg={RED} fg="#fff" rot={-3} s={spr(f, T.line + 8, 9, 220)}>18K ở đây nè</Tag>
      </>}
    </Poster>
  );
};
// C. the pin jumps from the rented room to the workplace
const Building = ({x, w, h, kind, name, f, t, dim}) => {
  const s = spr(f, t, 10, 190);
  return (
    <div style={box(x, 1400 - h, {width: w, height: h, transformOrigin: '50% 100%', transform: `scale(${2 - s}, ${s}) `, opacity: s < 0.02 ? 0 : 1})}>
      <div style={{position: 'absolute', inset: 0, background: dim ? '#8E93A0' : '#FFF6EA', border: `7px solid ${INK}`, boxSizing: 'border-box'}}>
        {kind === 'room' ? [0, 1, 2, 3].map((k) => <div key={k} style={box(38 + (k % 2) * 150, 60 + Math.floor(k / 2) * 130, {width: 96, height: 84, border: `6px solid ${INK}`, background: dim ? '#747B8C' : k === 1 ? SUN : '#CFC6BE'})} />)
          : <><div style={box(36, 150, {width: w - 210, height: 180, border: `6px solid ${INK}`, background: SUN})} /><div style={box(w - 150, 150, {width: 100, height: h - 164, border: `6px solid ${INK}`, borderBottom: 0, background: INK})} /></>}
      </div>
      {kind === 'room' ? <svg width={w + 60} height={130} style={box(-30, -124)}><polygon points={`8,126 ${(w + 60) / 2},8 ${w + 52},126`} fill={dim ? '#5D6476' : INK} stroke={INK} strokeWidth={7} /></svg>
        : <div style={box(-24, 20, {width: w + 48, height: 96, border: `7px solid ${INK}`, boxSizing: 'border-box', background: `repeating-linear-gradient(90deg, ${RED} 0 56px, #FFF6EA 56px 112px)`})} />}
      <Tag x={w / 2} y={h + 18} size={50} center bg={dim ? CREAM : INK} fg={dim ? INK : CREAM}>{name}</Tag>
    </div>
  );
};
const Place = ({f}) => {
  const p = at(f, T.hop, T.hop + 13, 0, 1, Easing.inOut(Easing.quad)), crouch = at(f, T.hop - 8, T.hop, 0, 1) * (p > 0 ? 0 : 1), land = ring(f - T.hop - 13, 0.28, 1.1, 4), drop = at(f, T.c + 6, T.c + 14, -900, 0, Easing.in(Easing.quad)) , first = ring(f - T.c - 14, 0.25, 1.2, 3.5);
  const x = 245 + (715 - 245) * p, y = 936 + 118 * p - Math.sin(p * Math.PI) * 190 + drop, sq = crouch * 0.3 + land + first;
  return (
    <Poster f={f} t={T.c} n={3} word="chỗ làm" ground={1400} size={262} cap={262}>
      <Words f={f} t={T.c} text={'Thuộc vùng nào thì tính\ntheo chỗ làm,'} top={134} size={76} />
      <Words f={f} t={T.hop + 6} text="không phải chỗ trọ." top={307} size={76} color={RED} />
      <Building x={90} w={310} h={340} kind="room" name="chỗ trọ" f={f} t={T.c + 4} dim={p > 0.5} />
      <Building x={500} w={430} h={360} kind="shop" name="chỗ làm" f={f} t={T.c + 8} />
      <svg width={170} height={230} viewBox="0 0 170 230" style={box(x - 85, y - 230, {transformOrigin: '50% 100%', transform: `rotate(${Math.sin(p * Math.PI * 2) * -20}deg) scale(${1 + sq * 0.6}, ${1 - sq})`})}><path d="M85 222 C40 150 12 122 12 82 A73 73 0 0 1 158 82 C158 122 130 150 85 222Z" fill={RED} stroke={INK} strokeWidth={9} /><circle cx={85} cy={82} r={27} fill={CREAM} /></svg>
      <Chat f={f} t={T.hop + 24} text="trọ một nơi, làm một nẻo" top={1520} size={46} />
    </Poster>
  );
};
// D. signing the contract
const SIG = 'M 250 1290 C 300 1180 350 1180 330 1280 C 315 1350 380 1330 420 1260 C 450 1205 470 1300 520 1280 C 570 1255 560 1215 610 1250 C 650 1280 690 1240 760 1235';
const SP = [[250, 1290], [310, 1205], [334, 1260], [345, 1322], [420, 1260], [455, 1250], [520, 1280], [565, 1245], [610, 1250], [670, 1262], [760, 1235]];
const Contract = ({f}) => {
  const s = spr(f, T.d + 3, 12, 150), p = at(f, T.sign, T.sign + 24, 0, 1, Easing.linear), inn = at(f, T.sign - 9, T.sign - 1, 0, 1, Easing.out(Easing.cubic)), out = at(f, T.sign + 27, T.sign + 38, 0, 1, Easing.in(Easing.quad));
  const q = p * (SP.length - 1), i = Math.min(SP.length - 2, Math.floor(q)), hx = SP[i][0] + (SP[i + 1][0] - SP[i][0]) * (q - i), hy = SP[i][1] + (SP[i + 1][1] - SP[i][1]) * (q - i);
  return (
    <Poster f={f} t={T.d} n={4} word="hỏi nha" size={258} cap={250}>
      <div style={{position: 'absolute', inset: 0, transformOrigin: '530px 1400px', transform: 'translateY(130px) scale(0.86)'}}>
      <div style={{position: 'absolute', inset: 0, transformOrigin: '50% 100%', transform: `translateY(${(1 - s) * 1300}px) rotate(${(1 - s) * -14 - 2}deg)`}}>
        <div style={box(176, 716, {width: 760, height: 720, background: 'rgba(23,21,15,.28)'})} />
        <div style={box(150, 690, {width: 760, height: 720, background: '#FFF9F2', border: `6px solid ${INK}`, boxSizing: 'border-box'})}>
          <div style={{textAlign: 'center', marginTop: 40, fontFamily: SERIF, fontWeight: 900, fontSize: 62, color: INK}}>Hợp đồng lao động</div>
          {[0, 1, 2, 3, 4].map((k) => <div key={k} style={box(60, 170 + k * 52, {width: 640 * [1, 0.94, 0.98, 0.9, 0.55][k], height: 16, background: INK, opacity: 0.55})} />)}
          <div style={box(60, 636, {width: 640, height: 5, background: INK})} />
        </div>
        <svg width={W} height={H} style={box(0, 0)}><path d={SIG} fill="none" stroke={RED} strokeWidth={17} strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - p} opacity={p > 0 ? 1 : 0} /></svg>
      </div>
      {f >= T.sign - 9 && out < 1 && <Img src={staticFile('pen.png')} style={box(hx - 40 + (1 - inn + out) * 900, hy - 40 + (1 - inn + out) * 800, {width: 900, height: 1000, transformOrigin: '40px 40px', transform: `rotate(${2 + boil(f, 8, 1.5)}deg)`, filter: 'drop-shadow(22px 30px 0 rgba(23,21,15,0.28))'})} />}
      </div>
      <Words f={f} t={T.d} text={'Mức này dành cho ai làm\ntheo hợp đồng lao động.\nChưa rõ mình có không thì'} top={140} size={72} step={1.6} />
      <Chat f={f} t={T.sign + 34} text="hỏi trước, đừng ngại" top={1545} size={46} />
    </Poster>
  );
};
// E. the punchline
const End = ({f}) => {
  const a = spr(f, T.alo, 8, 190), c = spr(f, T.src, 13, 130);
  return (
    <Poster f={f} t={T.e} n={5} word="ủa alo" size={344} cap={330}>
      <Words f={f} t={T.e} text={'18K một giờ là thấp hơn\ncả 4 vùng luôn rồi.'} top={150} size={78} step={1.6} />
      <div style={box(0, 850, {width: W, display: 'flex', justifyContent: 'center'})}><div style={{opacity: Math.min(1, a * 4), transform: `scale(${a}) rotate(${-5 + (1 - a) * 30}deg)`, background: RED, color: '#fff', fontFamily: SANS, fontWeight: 800, fontSize: 214, lineHeight: 1.1, padding: '6px 54px 26px', letterSpacing: '-0.05em', whiteSpace: 'nowrap', boxShadow: `14px 16px 0 ${INK}`}}>18K{[0, 1, 2].map((k) => <span key={k} style={{display: 'inline-block', transformOrigin: '50% 90%', transform: `rotate(${ring(f - T.alo - 4 - k * 3, 28, 0.7, 12) + boil(f, k, 3)}deg) translateY(${-Math.abs(ring(f - T.alo - 4 - k * 3, 40, 0.5, 9))}px)`}}>?</span>)}</div></div>
      <div style={box(130, 1190, {width: 800, transformOrigin: '50% 0%', transform: `translateY(${(1 - c) * 900}px) rotate(${(1 - c) * 9 + 1.2}deg)`, background: CREAM, color: INK, fontFamily: SANS, padding: '26px 40px 34px', boxSizing: 'border-box', boxShadow: '16px 18px 0 rgba(10,18,40,.45)'})}>
        <div style={{fontWeight: 800, fontSize: 66, letterSpacing: '-0.035em', lineHeight: 1.2}}>Hỏi lại lương liền nha!</div>
        <div style={{borderTop: `5px dashed ${INK}`, margin: '20px 0 18px'}} />
        <div style={{fontWeight: 500, fontSize: 38, lineHeight: 1.4}}>Nguồn: Nghị định 399/2026/NĐ-CP<br />Hiệu lực từ 1/1/2027. Tin 18K là ví dụ.</div>
      </div>
    </Poster>
  );
};
export const Luong = (copy) => {
  const f = useCurrentFrame(), drop = spr(f, T.loop, 15, 120, 0.8), over = f >= T.loop + 26;
  return (
    <AbsoluteFill style={{background: '#E3DDCF', overflow: 'hidden'}}>
      {f < T.a + 1 && <AbsoluteFill style={camera2(f)}><Page2 f={f} copy={copy} /></AbsoluteFill>}
      {f < T.b + 1 && <Sheet f={f} t={T.a} bg={CREAM} y={2000} rot={8}>
        <Poster f={f} t={T.a} n={1} word="2026" size={378} cap={276} swap={{at: T.tear, to: '7'}}>
          <Words f={f} t={T.a} text={'Từ 1/1/2027, nhà nước\nnâng mức lương thấp nhất\ncho mỗi giờ làm.'} top={134} size={74} step={1.6} />
          <Pole f={f} /><Calendar f={f} />
          <Tag x={X0 + 30} y={1540} size={54} bg={RED} fg="#fff" s={spr(f, T.tear + 18, 11, 190)}>Chủ không được trả thấp hơn</Tag>
        </Poster>
      </Sheet>}
      {f < T.c + 1 && <Sheet f={f} t={T.b} bg="#EAF1EF" x={1200} rot={-7}><Wage f={f} copy={copy} /></Sheet>}
      {f < T.d + 1 && <Sheet f={f} t={T.c} bg="#FBE7D3" y={-2000} rot={-6}><Place f={f} /></Sheet>}
      {f < T.e + 1 && <Sheet f={f} t={T.d} bg="#F2E6F1" x={-1200} rot={7}><Contract f={f} /></Sheet>}
      {!over && <Sheet f={f} t={T.e} bg={CREAM} y={2000} rot={-8}><End f={f} /></Sheet>}
      {f >= T.loop && <AbsoluteFill style={over ? {} : {transform: `translateY(${(1 - drop) * -H * 1.1}px) rotate(${(1 - drop) * -7}deg)`}}><Page2 f={0} copy={copy} /></AbsoluteFill>}
      <Audio src={staticFile('sound3.wav')} />
    </AbsoluteFill>
  );
};
