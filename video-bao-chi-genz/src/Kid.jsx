// The part-timer who walks through every scene: a chibi with milk-tea hair, two buns and an apron, drawn as a sticker.
// (x, y) is where the feet stand; about 470 px tall at s = 1. Arms are [shoulder, elbow] angles, 0 = hanging down, + = outwards.
import React from 'react';
import {boil, rnd} from './Page2';
const INK = '#2B2622', SKIN = '#FCE6D3', HAIR = '#C99A6B', HAIR2 = '#A97B50', TEE = '#FFF8EA', LIME = '#D4F53C', RED = '#E0341B';
const RAD = Math.PI / 180;
const SHADE = '#EDB592', LIGHT = '#F0CFA2';
// anime eye, drawn for the right-hand side; the left one is mirrored. `o` = how open (0..1), `iris` = iris size, `wet` = tears welling up
const Eye = ({f, cx, side, mood, o}) => {
  const look = mood === 'think' ? [side * 5, -7] : [0, 0], iris = {wow: 0.52, cry: 1.02, mad: 0.86}[mood] ?? 1, h = {wow: 36, mad: 25, cry: 32}[mood] ?? 31, wob = mood === 'cry' || mood === 'wow' ? boil(f, 30 + side, 1.6) : 0, id = `eye${mood}${side}`;
  return (
    <g transform={`translate(${cx} 325) scale(${side * 1.16} 1.14)`}>
      <defs><clipPath id={id}><path d={mood === 'mad' ? 'M-24 -14 L28 -27 C32 0 24 24 2 26 C-18 26 -26 8 -24 -14Z' : `M-25 -2 C-25 ${-h * 1.1} 27 ${-h * 1.2} 28 -4 C29 ${h * 0.85} 16 ${h} 0 ${h} C-17 ${h} -25 ${h * 0.7} -25 -2Z`} /></clipPath></defs>
      <g transform={`scale(1 ${Math.max(0.06, o)})`}>
        <g clipPath={`url(#${id})`}>
          <rect x={-34} y={-46} width={70} height={92} fill="#fff" />
          <g transform={`translate(${look[0] * side + wob} ${look[1]}) scale(${iris})`}>
            <ellipse cx={2} cy={0} rx={21} ry={30} fill="#5A2A16" /><ellipse cx={2} cy={9} rx={17} ry={21} fill="#B4571F" /><ellipse cx={2} cy={17} rx={12} ry={12} fill="#F5A83C" /><ellipse cx={2} cy={-1} rx={8} ry={12} fill="#2A120B" />
            <ellipse cx={side * -7} cy={-13} rx={8} ry={10} fill="#fff" /><circle cx={side * 9} cy={12} r={4.5} fill="#fff" /><path d="M-9 21 q11 8 22 0" stroke="#FFE3A0" strokeWidth={4} fill="none" />
          </g>
          <path d="M-34 -50 h70 v24 q-36 -12 -70 4z" fill="#8C6A6A" opacity={0.38} />
          {mood === 'cry' && <path d={`M-30 ${20 + boil(f, 31, 1.5)} q15 -9 30 0 t30 0 v30 h-60z`} fill="#BFE6FF" opacity={0.92} />}
        </g>
        {mood === 'mad' ? <path d="M-28 -17 L31 -34 L35 -21 L25 -21 Q0 -18 -28 -11Z" fill={INK} stroke={INK} strokeWidth={5} />
          : <path d={`M-27 -5 C-26 ${-h * 1.28} 26 ${-h * 1.42} 31 -9 L38 -13 L34 0 C28 0 28 -4 26 -8 C20 ${-h * 0.92} -16 ${-h * 0.86} -27 -5Z`} fill={INK} stroke={INK} strokeWidth={4} />}
        <path d={`M-12 ${h + (mood === 'mad' ? 2 : 2)} Q4 ${h + 6} 18 ${h - 5}`} fill="none" stroke={INK} strokeWidth={4.5} />
      </g>
    </g>
  );
};
// manga marks that pop beside the head: the feeling reads even with the sound off
const Marks = ({f, mood}) => {
  const p = 1 + 0.12 * Math.sin(f * 0.7), st = {stroke: INK, strokeWidth: 6, strokeLinejoin: 'round', strokeLinecap: 'round'};
  if (mood === 'mad') return <><g transform={`translate(296 146) scale(${p * 1.15}) rotate(8)`} fill="none" stroke="#fff" strokeWidth={22} strokeLinecap="round"><path d="M-8 -26 Q-8 -8 -26 -8 M8 -26 Q8 -8 26 -8 M-8 26 Q-8 8 -26 8 M8 26 Q8 8 26 8" /><path d="M-8 -26 Q-8 -8 -26 -8 M8 -26 Q8 -8 26 -8 M-8 26 Q-8 8 -26 8 M8 26 Q8 8 26 8" stroke={RED} strokeWidth={10} /></g>
    {[-1, 1].map((k) => { const u = (f * 1.4 + (k > 0 ? 12 : 0)) % 26; return <g key={k} transform={`translate(${150 + k * (178 + u * 2)} ${238 - u * 2.4}) scale(${0.5 + u / 30})`} opacity={1 - u / 30}><circle r={17} fill="#fff" {...st} /><circle cx={-k * 17} cy={12} r={10} fill="#fff" {...st} /></g>; })}</>;
  if (mood === 'wow') return <>{[-46, -24, 0, 24, 46].map((a, k) => <path key={k} d={`M0 -${222 + 8 * rnd(Math.floor(f / 2) + k)} L-7 -${278 + 12 * rnd(Math.floor(f / 2) + k + 9)} L7 -${280}Z`} fill="#fff" {...st} strokeWidth={5} transform={`translate(150 300) rotate(${a})`} />)}<path d="M288 200 q-19 30 0 38 q19 -8 0 -38z" fill="#BFE6FF" {...st} transform={`translate(0 ${(f * 1.3) % 20})`} /></>;
  if (mood === 'cry') return <>{[-1, 1].map((k) => [0, 1].map((j) => { const u = (f * 1.3 + j * 11 + (k > 0 ? 5 : 0)) % 22; return <path key={`${k}${j}`} d="M0 -15 q-14 22 0 27 q14 -5 0 -27z" fill="#8FD3FF" {...st} strokeWidth={5} opacity={Math.min(1, (22 - u) / 6)} transform={`translate(${150 + k * (104 + u * 4.6)} ${340 - u * 5 + u * u * 0.36}) rotate(${k * (60 - u * 4)}) scale(1.1)`} />; }))}</>;
  if (mood === 'think') return <g transform={`translate(312 176) scale(${p})`}>{[0, 1, 2].map((k) => <circle key={k} cx={k * 24 - 20} cy={(f / 7 | 0) % 4 === k ? -8 : 0} r={8} fill={INK} stroke="#fff" strokeWidth={5} />)}</g>;
  if (mood === 'happy') return <>{[[-46, 168, 1], [344, 150, 1.25], [366, 236, 0.7]].map(([x, y, k], i) => { const q = 0.55 + 0.45 * Math.sin(f * 0.42 + i * 2.1); return <path key={i} d="M0 -26 Q4 -4 26 0 Q4 4 0 26 Q-4 4 -26 0 Q-4 -4 0 -26Z" fill="#FFE14D" {...st} strokeWidth={5} transform={`translate(${x} ${y}) scale(${k * q}) rotate(${Math.sin(f / 8 + i) * 14})`} />; })}</>;
  return null;
};
export const Kid = ({f, x, y, s = 1, rot = 0, mood = 'ok', arms = [[12, 10], [12, 10]], walk = 0, flip = false, apron = RED, phone = false, squash = 0, marks = true}) => {
  const blink = f % 74 < 4 || f % 74 === 9, ph = walk * 0.62, step = walk ? Math.sin(ph) : 0, bob = walk ? -Math.abs(Math.cos(ph)) * 12 : Math.sin(f / 9) * 2.5, waddle = walk ? Math.sin(ph) * 5 : Math.sin(f / 15) * 0.8;
  const lag = walk ? Math.sin(ph - 1) * 8 : Math.sin(f / 9 - 0.9) * 2.5 + boil(f, 21, 0.8);   // hair follows a little late
  // raised arms go out past the big head and reach a little further, or the hands would cover the cheeks
  const arm = ([a0, b0], side) => { const up = Math.min(1, Math.max(0, (a0 - 70) / 40)), a = a0 > 116 ? 116 + (a0 - 116) * 0.3 : a0, b = b0 + 14 * up, l1 = 44 + 22 * up, l2 = 46 + 22 * up, sx = 150 + side * 60, sy = 428, x1 = sx + side * Math.sin(a * RAD) * l1, y1 = sy + Math.cos(a * RAD) * l1; return {sx, sy, x1, y1, x2: x1 + side * Math.sin((a + b) * RAD) * l2, y2: y1 + Math.cos((a + b) * RAD) * l2, r: side * -(a + b)}; };
  const A = [arm(arms[0], -1), arm(arms[1], 1)];
  const body = (halo) => {
    const L = (c, w = 9) => (halo ? {fill: '#fff', stroke: '#fff', strokeWidth: 32} : {fill: c, stroke: INK, strokeWidth: w}), limb = (w, c) => ({fill: 'none', stroke: halo ? '#fff' : c, strokeWidth: halo ? w + 24 : w});
    const tuft = (side) => <g transform={`rotate(${side * lag} ${150 + side * 140} 270)`}><path transform={side > 0 ? '' : 'translate(300 0) scale(-1 1)'} d="M286 250 C336 258 344 304 362 330 C350 342 334 340 326 334 C340 362 336 386 322 400 C312 384 300 376 288 372Z" {...L(HAIR)} /></g>;
    return (
      <g strokeLinejoin="round" strokeLinecap="round" transform={`rotate(${waddle} 150 550)`}>
        {[-1, 1].map((k) => <g key={k} transform={`translate(${k * step * 20} ${walk ? -Math.max(0, Math.cos(ph) * k) * 16 : 0})`}><path d={`M${150 + k * 33 - 27} 494 v44 q0 12 12 12 h${36} q14 0 12 -16 l-4 -40z`} {...L('#5F7E92')} />{!halo && <path d={`M${150 + k * 33 - 25} 528 h56 v8 q0 14 -12 14 h-32 q-12 0 -12 -12z`} {...L(TEE, 8)} />}</g>)}
        <g transform={`translate(0 ${bob})`}>
          <path d="M94 392 H206 L222 506 Q150 522 78 506Z" {...L(TEE)} />
          {!halo && <><path d="M112 392 V436 H188 V392 M112 436 L98 512 Q150 522 202 512 L188 436" {...L(apron, 8)} /><path d="M136 464 q1 -14 15 -14 q14 1 13 13 q-1 9 -13 13 v5 M151 496 v0.5" fill="none" stroke="#fff" strokeWidth={7} /><path d="M100 400 Q150 420 200 400 L200 414 Q150 434 100 414Z M206 400 L220 502 Q208 507 200 508 L190 436Z" fill="#7A3B2A" opacity={0.28} /></>}
          <g transform={`rotate(${boil(f, 3, 0.7) - waddle * 0.5} 150 400)`}>
            {[-1, 1].map((k) => <g key={k} transform={`translate(${150 + k * 92} ${116 + lag * k * 0.5})`}><circle r={40} {...L(HAIR)} />{!halo && <path d="M-16 -14 q16 -14 30 2 M-8 8 q12 8 22 -4" fill="none" stroke={HAIR2} strokeWidth={6} />}<path d={`M${-k * 34 - 20} 26 q20 20 44 6`} fill="none" stroke={halo ? '#fff' : INK} strokeWidth={halo ? 40 : 25} />{!halo && <path d={`M${-k * 34 - 20} 26 q20 20 44 6`} fill="none" stroke={LIME} strokeWidth={11} />}</g>)}
            {tuft(-1)}{tuft(1)}
            <path d="M12 290 C4 344 12 390 56 402 C110 412 190 412 244 402 C288 390 296 344 288 290 C280 200 20 200 12 290Z" {...L(SKIN)} />
            {!halo && <><clipPath id="kidface"><path d="M12 290 C4 344 12 390 56 402 C110 412 190 412 244 402 C288 390 296 344 288 290 C280 200 20 200 12 290Z" /></clipPath><path clipPath="url(#kidface)" transform="translate(0 17)" d="M4 338 C-14 190 50 110 150 110 C250 110 314 190 296 338 C284 318 276 286 270 256 C246 278 204 276 178 240 C160 278 92 286 60 252 C46 280 26 318 4 338Z" fill={SHADE} /></>}
            <path d="M4 338 C-14 190 50 110 150 110 C250 110 314 190 296 338 C284 318 276 286 270 256 C246 278 204 276 178 240 C160 278 92 286 60 252 C46 280 26 318 4 338Z" {...L(HAIR)} />
            {!halo && <>
              <path d="M4 338 C-2 262 8 206 34 168 C26 220 34 238 46 246 C32 272 20 312 4 338Z M296 338 C302 262 294 206 268 166 C272 216 262 244 252 254 C246 266 238 268 270 256 C276 286 284 318 296 338Z M178 240 C196 262 214 268 232 266 C214 250 204 232 200 206 C196 222 188 234 178 240Z M60 252 C84 272 112 274 134 266 C116 254 106 236 102 212 C92 234 76 248 60 252Z" fill={HAIR2} opacity={0.75} />
              <path d="M52 192 L74 162 L88 180 L112 146 L130 170 L152 140 L174 168 L194 146 L212 178 L228 162 L248 192 C236 158 198 128 150 128 C102 128 64 158 52 192Z" fill={LIGHT} />
              <path d="M118 208 q8 24 -2 46 M226 216 q4 20 16 34 M178 240 q-4 -18 -2 -34 M60 252 q-2 -18 6 -34" fill="none" stroke={INK} strokeWidth={5} />
              <g transform="translate(236 226) rotate(28)"><rect x={-30} y={-10} width={60} height={20} rx={10} fill={LIME} stroke={INK} strokeWidth={7} /></g>
              {[92, 208].map((ex, k) => mood === 'happy' && f % 74 < 52 ? <g key={k}><path d={`M${ex - 25} 336 Q${ex} 292 ${ex + 25} 336`} stroke={INK} strokeWidth={11} fill="none" /><path d={k ? `M${ex + 25} 336 l12 -5` : `M${ex - 25} 336 l-12 -5`} stroke={INK} strokeWidth={8} /></g> : <Eye key={k} f={f} cx={ex} side={k ? 1 : -1} mood={mood} o={blink && mood !== 'wow' && mood !== 'happy' ? 0.06 : 1} />)}
              {{mad: <path d="M62 276 L118 300 M238 276 L182 300" stroke={INK} strokeWidth={13} />, think: <path d="M66 286 Q88 272 114 282 M186 268 Q212 256 236 272" fill="none" stroke={INK} strokeWidth={8} />, cry: <path d="M64 290 Q84 270 112 272 M236 290 Q216 270 188 272" fill="none" stroke={INK} strokeWidth={9} />, wow: <path d="M64 266 Q90 250 114 262 M186 262 Q210 250 236 266" fill="none" stroke={INK} strokeWidth={8} />}[mood] ?? <path d="M68 280 Q92 266 114 276 M186 276 Q208 266 232 280" fill="none" stroke={INK} strokeWidth={8} />}
              <path d="M148 352 l4 3" stroke={SHADE} strokeWidth={7} />
              {{happy: <><path d="M116 358 Q150 368 184 358 Q180 400 150 400 Q120 400 116 358Z" fill="#A8322F" stroke={INK} strokeWidth={7} /><path d="M130 392 Q150 374 170 392 Q150 402 130 392Z" fill="#F58A80" /><path d="M124 364 Q150 372 176 364 l-3 8 Q150 378 127 372Z" fill="#fff" /></>,
                wow: <path d={`M136 366 Q150 ${356 + boil(f, 8, 2)} 164 366 L170 392 Q150 402 130 392Z`} fill="#A8322F" stroke={INK} strokeWidth={7} />,
                mad: <><path d="M112 372 Q150 352 188 372 L182 396 Q150 384 118 396Z" fill="#fff" stroke={INK} strokeWidth={7} /><path d="M132 366 v22 M150 363 v22 M168 366 v22" stroke={INK} strokeWidth={4} /></>,
                cry: <path d={`M118 392 Q112 362 132 366 Q150 ${354 + boil(f, 8, 2)} 168 366 Q188 362 182 392 Q166 380 150 386 Q134 380 118 392Z`} fill="#A8322F" stroke={INK} strokeWidth={7} />,
                think: <path d="M140 376 Q154 362 170 372" fill="none" stroke={INK} strokeWidth={7} />}[mood] ?? <path d="M132 366 Q150 384 168 366" fill="none" stroke={INK} strokeWidth={7} />}
              {[46, 254].map((bx) => <g key={bx}><ellipse cx={bx} cy={366} rx={22} ry={12} fill={RED} opacity={mood === 'mad' ? 0.5 : 0.3} /><path d={`M${bx - 11} 371 l5 -10 M${bx - 1} 372 l5 -10 M${bx + 9} 371 l5 -10`} stroke={RED} strokeWidth={4} opacity={0.75} /></g>)}
              {mood === 'wow' && <path d="M30 262 v46 M48 266 v34 M252 266 v34 M270 262 v46" stroke="#6E7FA8" strokeWidth={5} opacity={0.8} />}
            </>}
          </g>
          {A.map((a, i) => <g key={i}>
            {i === 1 && phone && <g transform={`translate(${a.x2} ${a.y2}) rotate(8)`}><rect x={-22} y={-78} width={50} height={86} rx={10} {...L(INK)} />{!halo && <rect x={-13} y={-68} width={32} height={56} rx={4} fill={LIME} />}</g>}
            <path d={`M${a.sx} ${a.sy} L${a.x1} ${a.y1} L${a.x2} ${a.y2}`} {...limb(48, INK)} />{!halo && <path d={`M${a.sx} ${a.sy} L${a.x1} ${a.y1} L${a.x2} ${a.y2}`} {...limb(31, TEE)} />}
            <ellipse cx={a.x2} cy={a.y2} rx={25} ry={28} transform={`rotate(${a.r} ${a.x2} ${a.y2})`} {...L(SKIN)} />
          </g>)}
        </g>
      </g>
    );
  };
  return (
    <svg width={500} height={640} viewBox="-100 -50 500 640" style={{position: 'absolute', left: x - 250, top: y - 600, overflow: 'visible', transformOrigin: '250px 600px', transform: `rotate(${rot}deg) scale(${(flip ? -s : s) * (1 + squash * 0.6)}, ${s * (1 - squash)})`, filter: 'drop-shadow(10px 12px 0 rgba(23,21,15,.25))'}}>
      {body(true)}{body(false)}{marks && <Marks f={f} mood={mood} />}
    </svg>
  );
};
export const Confetti = ({f, t, x, y, n = 34, colors}) => {
  const d = f - t; if (d < 0 || d > 60) return null;
  return Array.from({length: n}, (_, i) => {
    const a = -Math.PI * (0.08 + 0.84 * rnd(i + 900)), v = 26 + 34 * rnd(i + 950), k = 1 - Math.exp(-d * 0.13), px = x + Math.cos(a) * v * k * 9, py = y + Math.sin(a) * v * k * 11 + d * d * 0.42;
    return <div key={i} style={{position: 'absolute', left: px, top: py, width: 24 + 22 * rnd(i + 970), height: 24 + 16 * rnd(i + 990), background: colors[i % colors.length], border: `4px solid ${INK}`, borderRadius: i % 3 ? 3 : 20, transform: `rotate(${d * (rnd(i + 910) - 0.5) * 40}deg) scaleX(${Math.cos(d * 0.3 + i)})`}} />;
  });
};

// focus lines: spikes from the edges towards (cx, cy), redrawn on twos
export const Focus = ({f, a, b, cx, cy, r = 430, color = INK, n = 54}) => {
  if (f < a || f >= b) return null;
  const k = Math.floor(f / 2);
  return <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}>{Array.from({length: n}, (_, i) => { const g = (i + rnd(k * 31 + i) * 0.8) / n * Math.PI * 2, w = 0.012 + 0.03 * rnd(k * 17 + i + 400), q = r * (0.95 + 0.4 * rnd(k * 13 + i + 800)), P = (an, d) => `${cx + Math.cos(an) * d},${cy + Math.sin(an) * d}`; return <polygon key={i} points={`${P(g, q)} ${P(g - w, 2400)} ${P(g + w, 2400)}`} fill={color} />; })}</svg>;
};
// the cut-in: a slanted strip slams across the screen with only the eyes in it
export const CutIn = ({f, a, b, y, h = 330, mood, bg = RED}) => {
  if (f < a || f >= b + 6) return null;
  const i = Math.min(1, (f - a) / 5), o = Math.max(0, (f - b) / 6), x = (1 - i) * (1 - i) * 1200 - o * o * 1300, d = f - a, z = 3.1 + d * 0.006;
  return (
    <div style={{position: 'absolute', left: -60, top: y - h / 2, width: 1200, height: h, transform: `translateX(${x}px) rotate(-3deg)`, overflow: 'hidden', background: bg, borderTop: `12px solid ${INK}`, borderBottom: `12px solid ${INK}`, boxSizing: 'border-box', boxShadow: '0 0 0 10px #fff'}}>
      {Array.from({length: 20}, (_, k) => <div key={k} style={{position: 'absolute', top: rnd(k + 60) * h, left: 1200 - ((d * (46 + 30 * rnd(k)) + rnd(k + 20) * 1900) % 2000), width: 260 + 300 * rnd(k + 40), height: 4 + 7 * rnd(k + 80), background: '#fff', opacity: 0.75}} />)}
      <Kid f={f} x={600 + (1 - i) * 200 - d * 0.8} y={h / 2 - 12 + 226 * z + boil(f, 60, 3)} s={z} mood={mood} marks={false} />
    </div>
  );
};
