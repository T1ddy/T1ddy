// The cat in glasses who walks through every scene. Black, white and grey only, solid black eyes, wobbly pen line.
// (x, y) is where the feet stand; about 400 px tall and 380 px wide at s = 1. Arms are [shoulder, elbow] angles, 0 = down, + = outwards.
import React from 'react';
import {boil, rnd, spr, at, ring} from './Page2';
const INK = '#111111', GREY = '#BEBEBE', RED = '#E0341B', RAD = Math.PI / 180;
const HEAD = 'M-37 304 C-38 244 -32 190 -16 160 C-9 146 8 148 26 157 C50 168 72 181 88 197 C126 186 170 183 212 197 C226 182 244 172 264 165 C284 158 299 158 308 173 C325 200 335 246 337 304 C341 372 274 428 154 427 C36 427 -34 378 -37 304Z';
const EYES = [80, 220], EY = 338, R = 50;
// Acting. `keys` = [{t, mood, arms, look: [x, y], lean}]: he dips and blinks, then springs into the next pose; joints arrive one after another.
const REST = [[12, 10], [12, 10]];
const act = (f, keys) => {
  let v = {a: [12, 10, 12, 10], look: [0, 0], lean: 0}, mood = keys[0].mood, dip = 0, last = -99;
  const mix = (a, b, p) => a + (b - a) * p;
  keys.forEach((k, i) => {
    if (i && f < k.t - 3) return;
    const arms = (k.arms ?? REST).flat(), look = k.look ?? [0, 0], first = i === 0, go = (lag, d = 9, st = 130) => (first ? 1 : spr(f, k.t + lag, d, st));
    v = {a: [mix(v.a[0], arms[0], go(1)), mix(v.a[1], arms[1], go(3, 7)), mix(v.a[2], arms[2], go(0)), mix(v.a[3], arms[3], go(2.5, 7))], look: [mix(v.look[0], look[0], go(-2, 14, 190)), mix(v.look[1], look[1], go(-2, 14, 190))], lean: mix(v.lean, k.lean ?? 0, go(1, 8, 90))};
    if (f >= k.t || first) { mood = k.mood ?? mood; last = first ? -99 : k.t; }
    if (!first) dip += f < k.t ? at(f, k.t - 3, k.t, 0, 0.13) : ring(f - k.t, 0.13, 0.75, 5) * (f - k.t < 30 ? 1 : 0);
  });
  // small life of its own: the eyes dart to something every second or so
  const g = Math.floor((f + 11) / 34), dart = f - last > 24 ? spr((f + 11) % 34, 0, 16, 260) : 0, pick = (n) => (rnd(n * 7.7) > 0.45 ? (rnd(n * 3.1) - 0.5) * 0.9 : 0);
  v.look = [v.look[0] + mix(pick(g - 1), pick(g), dart) * (dart ? 1 : 0), v.look[1] + mix(pick(g + 40), pick(g + 41), dart) * 0.4 * (dart ? 1 : 0)];
  return {...v, mood, dip, since: f - last};
};
const Eyes = ({f, mood, o, look}) => {
  const [dx, dy] = look.map((q) => Math.max(-1.2, Math.min(1.2, q)) * 13), w = mood === 'cry' ? boil(f, 30, 1.6) : 0;
  return EYES.map((cx, k) => {
    const side = k ? 1 : -1;
    if (o < 0.5 || mood === 'sleepy') return <path key={k} d={`M${cx - 20} ${EY + 3} h40`} stroke={INK} strokeWidth={10} />;
    if (mood === 'happy') return <path key={k} d={`M${cx - 23} ${EY + 10} Q${cx} ${EY - 26} ${cx + 23} ${EY + 10}`} fill="none" stroke={INK} strokeWidth={12} />;
    if (mood === 'mad') return <g key={k}><path d={`M${cx - side * 23} ${EY - 2} L${cx + side * 23} ${EY - 18} Q${cx + side * 26} ${EY + 18} ${cx} ${EY + 18} Q${cx - side * 22} ${EY + 16} ${cx - side * 23} ${EY - 2}Z`} fill={INK} /><circle cx={cx - 6} cy={EY + 2} r={4.5} fill="#fff" /></g>;
    const [rx, ry] = {wow: [28, 32], cry: [27, 26]}[mood] ?? [26, 22];
    return <g key={k} transform={`translate(${cx + dx + w} ${EY + dy})`}><ellipse rx={rx} ry={ry} fill={INK} /><circle cx={-7} cy={-ry * 0.38} r={mood === 'cry' || mood === 'wow' ? 7.5 : 5.5} fill="#fff" />{mood === 'cry' && <circle cx={9} cy={10} r={5} fill="#fff" />}</g>;
  });
};
const MOUTH = {
  ok: <path d="M118 388 Q126 398 138 390 Q148 384 152 380 Q158 388 168 392 Q178 396 184 388" fill="none" stroke={INK} strokeWidth={9} />,
  happy: <><path d="M116 380 Q134 390 150 380 Q166 390 184 380 Q182 416 150 416 Q118 416 116 380Z" fill={INK} stroke={INK} strokeWidth={8} /><path d="M132 408 Q150 392 168 408 Q150 418 132 408Z" fill={GREY} /></>,
  wow: <ellipse cx={150} cy={396} rx={12} ry={15} fill={INK} />,
  mad: <><path d="M114 402 Q132 380 150 390 Q168 380 186 402" fill="none" stroke={INK} strokeWidth={10} /><path d="M126 391 l7 15 l8 -16z" fill="#fff" stroke={INK} strokeWidth={5} /></>,
  sleepy: <ellipse cx={150} cy={397} rx={14} ry={12} fill={INK} />,
  think: <path d="M134 394 Q150 382 170 390" fill="none" stroke={INK} strokeWidth={9} />,
};
// manga marks beside the head, black and white
const Marks = ({f, mood}) => {
  const p = 1 + 0.12 * Math.sin(f * 0.7), st = {stroke: INK, strokeWidth: 7, strokeLinejoin: 'round', strokeLinecap: 'round'};
  if (mood === 'mad') { const v = 'M-8 -26 Q-8 -8 -26 -8 M8 -26 Q8 -8 26 -8 M-8 26 Q-8 8 -26 8 M8 26 Q8 8 26 8'; return <><g transform={`translate(262 216) scale(${p}) rotate(8)`} fill="none" strokeLinecap="round"><path d={v} stroke={INK} strokeWidth={10} /></g>
    {[-1, 1].map((k) => { const u = (f * 1.4 + (k > 0 ? 12 : 0)) % 26; return <g key={k} transform={`translate(${150 + k * (188 + u * 1.6)} ${206 - u * 2.6}) scale(${0.5 + u / 30})`} opacity={1 - u / 30}><circle r={17} fill="#fff" {...st} /><circle cx={-k * 17} cy={12} r={10} fill="#fff" {...st} /></g>; })}</>; }
  if (mood === 'wow') return <>{[-40, -20, 0, 20, 40].map((a, k) => <path key={k} d={`M0 -${186 + 8 * rnd(Math.floor(f / 2) + k)} L-8 -${246 + 12 * rnd(Math.floor(f / 2) + k + 9)} L8 -248Z`} fill="#fff" {...st} strokeWidth={6} transform={`translate(150 330) rotate(${a})`} />)}<path d="M300 226 q-17 27 0 34 q17 -7 0 -34z" fill="#fff" {...st} strokeWidth={6} transform={`translate(0 ${(f * 1.3) % 18})`} /></>;
  if (mood === 'cry') return <>{[-1, 1].map((k) => [0, 1].map((j) => { const u = (f * 1.3 + j * 11 + (k > 0 ? 5 : 0)) % 22; return <path key={`${k}${j}`} d="M0 -16 q-15 24 0 29 q15 -5 0 -29z" fill="#fff" {...st} strokeWidth={6} opacity={Math.min(1, (22 - u) / 6)} transform={`translate(${150 + k * (128 + u * 4.4)} ${330 - u * 6 + u * u * 0.36}) rotate(${k * (60 - u * 4)}) scale(1.15)`} />; }))}</>;
  if (mood === 'sleepy') return <>{[0, 1, 2].map((k) => { const u = ((f * 0.7 + k * 14) % 42) / 42; return <path key={k} d="M-13 -13 H13 L-13 13 H13" fill="none" stroke="#fff" strokeWidth={9} strokeLinejoin="round" strokeLinecap="round" opacity={Math.min(1, (1 - u) * 3, u * 6)} transform={`translate(${318 + u * 80 + Math.sin(u * 9) * 10} ${190 - u * 130}) scale(${0.6 + u}) rotate(${-12 + u * 20})`} />; })}</>;
  if (mood === 'think') return <g transform={`translate(330 146) scale(${p})`}>{[0, 1, 2].map((k) => <circle key={k} cx={k * 28 - 20} cy={(f / 7 | 0) % 4 === k ? -9 : 0} r={9} fill={INK} stroke="#fff" strokeWidth={5} />)}</g>;
  if (mood === 'happy') return <>{[[-64, 176, 1], [366, 150, 1.2], [388, 232, 0.7]].map(([x, y, k], i) => { const q = 0.55 + 0.45 * Math.sin(f * 0.42 + i * 2.1); return <path key={i} d="M0 -26 Q4 -4 26 0 Q4 4 0 26 Q-4 4 -26 0 Q-4 -4 0 -26Z" fill="#fff" {...st} strokeWidth={6} transform={`translate(${x} ${y}) scale(${k * q}) rotate(${Math.sin(f / 8 + i) * 14})`} />; })}</>;
  return null;
};
export const Cat = ({f: f1, x, y, s = 1, rot = 0, keys, walk: walk1 = 0, flip = false, phone = false, squash = 0, lift = 0, sticker = false, ground = true, marks = true}) => {
  const f = f1 - (f1 % 2), walk = walk1 - (walk1 % 2);   // drawn on twos, like cel animation
  const pose = act(f, keys), {mood, look, lean, dip, since} = pose, prev = act(f - 4, keys), arms = [[pose.a[0], pose.a[1]], [pose.a[2], pose.a[3]]];
  const [lx, ly] = [Math.max(-1.3, Math.min(1.3, look[0])), Math.max(-1.3, Math.min(1.3, look[1]))], drag = lean - prev.lean;   // the head turns with the look and trails the body
  const blink = (f % 74 < 4 || f % 74 === 10 || since < 2) && mood !== 'wow' && mood !== 'happy' && mood !== 'cry' && mood !== 'sleepy', ph = walk * 0.62, bob = walk ? -Math.abs(Math.cos(ph)) * 13 : Math.sin(f / 9) * 2.5, tilt = (walk ? Math.sin(ph) * 6 : Math.sin(f / 15) * 1.2) + lean, breath = 1 + Math.sin(f / 9) * 0.012;
  const wag = Math.sin(f / (mood === 'mad' ? 2.6 : mood === 'happy' ? 4 : 11)) * (mood === 'mad' || mood === 'happy' ? 16 : 9), ear = f % 97 < 6 ? Math.sin(f * 1.6) * 5 : {mad: -5, cry: -9}[mood] ?? 0, slip = {wow: 9, cry: 7}[mood] ?? 0;
  const arm = ([a0, b0], side) => { const up = Math.min(1, Math.max(0, (a0 - 70) / 40)), a = a0 > 112 ? 112 + (a0 - 112) * 0.35 : a0, b = b0 + 12 * up, l1 = 30 + 20 * up, l2 = 26 + 26 * up, sx = 150 + side * 122, sy = 430, x1 = sx + side * Math.sin(a * RAD) * l1, y1 = sy + Math.cos(a * RAD) * l1; return {sx, sy, x1, y1, x2: x1 + side * Math.sin((a + b) * RAD) * l2, y2: y1 + Math.cos((a + b) * RAD) * l2}; };
  const A = [arm(arms[0], -1), arm(arms[1], 1)], gleam = (f % 96) / 14, wob = `wob${Math.floor(f / 6) % 3}`;
  const body = (halo) => {
    const L = (c, w = 11) => (halo ? {fill: '#fff', stroke: '#fff', strokeWidth: 34} : {fill: c, stroke: INK, strokeWidth: w}), limb = (w, c) => ({fill: 'none', stroke: halo ? '#fff' : c, strokeWidth: halo ? w + 24 : w});
    const tail = 'M262 508 C322 512 352 480 340 446 C334 428 350 416 364 424';
    return (
      <g strokeLinejoin="round" strokeLinecap="round" transform={`rotate(${tilt} 150 550)`}>
        <g transform={`rotate(${wag - lean * 0.8} 262 508)`}><path d={tail} {...limb(40, INK)} />{!halo && <><path d={tail} {...limb(19, '#fff')} /><path d="M334 478 l13 5 M331 450 l16 -4" stroke={GREY} strokeWidth={13} strokeLinecap="butt" /></>}</g>
        {[-1, 1].map((k) => <path key={k} transform={`translate(${walk ? k * Math.sin(ph) * 18 : 0} ${walk ? -Math.max(0, Math.cos(ph) * k) * 16 : 0})`} d={`M${150 + k * 74 - 17} 506 v30 q0 13 17 13 q17 0 17 -13 v-30z`} {...L('#fff')} />)}
        <g transform={`translate(0 ${bob})`}>
          <g transform={`translate(150 528) scale(${2 - breath} ${breath}) translate(-150 -528)`}><path d="M24 408 C6 456 30 524 86 529 C128 532 176 531 214 528 C268 522 294 466 276 408Z" {...L('#fff')} /></g>
          {!halo && <><path d="M150 452 L112 434 Q104 452 112 472Z M150 452 L188 434 Q196 452 188 472Z" fill={INK} stroke={INK} strokeWidth={8} transform={`rotate(${-drag * 5 + 3} 150 452)`} /><circle cx={150} cy={453} r={10} fill={INK} stroke="#fff" strokeWidth={4} /></>}
          {A.map((a, i) => <g key={i}>
            {i === 1 && phone && <g transform={`translate(${a.x2 + 24} ${a.y2 - 6}) rotate(14)`}><rect x={-20} y={-82} width={54} height={90} rx={10} {...L(INK)} />{!halo && <path d="M-6 -54 l24 -14" stroke="#fff" strokeWidth={6} />}</g>}
            <path d={`M${a.sx} ${a.sy} L${a.x1} ${a.y1} L${a.x2} ${a.y2}`} {...limb(50, INK)} />{!halo && <path d={`M${a.sx - (i ? 14 : -14)} ${a.sy} L${a.sx} ${a.sy} L${a.x1} ${a.y1} L${a.x2} ${a.y2}`} {...limb(28, '#fff')} />}
          </g>)}
          <g transform={`translate(${lx * 9 - drag * 2.4} ${ly * 5 + (mood === 'cry' ? 4 : 0)}) rotate(${-tilt * 0.55 + lx * 4 - drag * 1.6 + boil(f, 3, 0.4)} 150 420)`}>
            <path d={HEAD} {...L('#fff')} transform={`translate(150 426) scale(1 ${1 + ear / 260}) translate(-150 -426)`} />
            {!halo && <path d={HEAD} fill="none" stroke={INK} strokeWidth={5} transform="translate(2.5 3.5) rotate(0.5 150 300)" />}
            {!halo && <>
              <path d="M104 196 C100 224 104 250 116 272 C124 266 124 240 126 192Z M139 190 L143 292 Q150 298 157 292 L161 190Z M174 192 C176 232 178 246 186 252 C197 238 201 218 197 196Z" fill={GREY} transform={`translate(${lx * 13} ${ly * 4})`} />
              <path d="M10 190 q-14 22 -17 52 M290 190 q14 22 17 52" fill="none" stroke={GREY} strokeWidth={9} />
              {[-1, 1].map((k) => <path key={k} d={`M${150 + k * 190} 322 l${k * 54} -9 M${150 + k * 186} 348 l${k * 52} 11`} stroke={INK} strokeWidth={9} transform={`rotate(${boil(f, 9 + k, 1.5)} ${150 + k * 180} 335)`} />)}
              <g transform={`translate(${lx * 24} ${ly * 13})`}>
              <g transform={`translate(0 ${slip}) rotate(${mood === 'wow' ? 3 : -1.2} 150 338)`}>
                {EYES.map((cx) => <circle key={cx} cx={cx} cy={EY} r={R} fill="#fff" />)}
              </g>
              <Eyes f={f} mood={mood} look={[lx, ly]} o={blink ? 0 : 1} />
              {mood === 'mad' && <path d="M28 268 L114 292 M272 268 L186 292" stroke={INK} strokeWidth={13} />}
              {(mood === 'cry' || mood === 'think') && <path d={mood === 'cry' ? 'M40 284 Q66 262 100 262 M260 284 Q234 262 200 262' : 'M46 276 Q76 264 106 274 M194 262 Q226 246 254 264'} fill="none" stroke={INK} strokeWidth={9} />}
              <g transform={`translate(0 ${slip}) rotate(${mood === 'wow' ? 3 : -1.2} 150 338)`} fill="none" stroke={INK} strokeWidth={10}>
                {EYES.map((cx, k) => <g key={cx}><circle cx={cx} cy={EY} r={R} /><clipPath id={`lens${k}`}><circle cx={cx} cy={EY} r={R - 6} /></clipPath><g clipPath={`url(#lens${k})`} stroke="#fff" opacity={0.92}><path d={`M${cx - 130 + gleam * 130} ${EY + 60} l70 -120`} strokeWidth={16} /><path d={`M${cx - 104 + gleam * 130} ${EY + 60} l70 -120`} strokeWidth={6} /></g><path d={`M${cx + 24} ${EY - 34} q9 7 13 17`} stroke={GREY} strokeWidth={6} /></g>)}
                <path d={`M${EYES[0] + R} ${EY - 6} Q150 ${EY - 26} ${EYES[1] - R} ${EY - 6} M${EYES[0] - R} ${EY - 8} L${-30 - lx * 24} ${EY - 24 - ly * 8} M${EYES[1] + R} ${EY - 8} L${330 - lx * 24} ${EY - 24 - ly * 8}`} />
              </g>
              {mood === 'cry' ? <path d={`M118 408 Q112 384 134 386 Q150 ${376 + boil(f, 8, 2)} 166 386 Q188 384 182 408 Q166 398 150 404 Q134 398 118 408Z`} fill={INK} stroke={INK} strokeWidth={6} /> : MOUTH[mood]}
              </g>
              {mood === 'wow' && <path d="M20 222 v44 M40 226 v32 M260 226 v32 M280 222 v44" stroke={GREY} strokeWidth={6} />}
            </>}
          </g>
        </g>
      </g>
    );
  };
  return (
    <svg width={500} height={640} viewBox="-100 -50 500 640" style={{position: 'absolute', left: x - 250, top: y - 600, overflow: 'visible', transformOrigin: '250px 600px', transform: `rotate(${rot}deg) scale(${(flip ? -s : s) * (1 + (squash + dip) * 0.7)}, ${s * (1 - squash - dip)})`}}>
      <defs>{[0, 1, 2].map((k) => <filter key={k} id={`wob${k}`} x="-20%" y="-20%" width="140%" height="140%"><feTurbulence type="fractalNoise" baseFrequency="0.022" numOctaves="2" seed={k * 7 + 3} /><feDisplacementMap in="SourceGraphic" scale="8" xChannelSelector="R" yChannelSelector="G" /></filter>)}</defs>
      {ground && <path filter={`url(#${wob})`} d="M10 556 C40 538 100 546 160 542 C240 538 330 546 322 566 C314 588 210 582 140 584 C60 586 -16 578 10 556Z" fill="#17150F" opacity={0.2 * Math.max(0.3, 1 - lift / 160)} transform={`translate(0 ${lift / s}) translate(155 565) scale(${1 - Math.min(0.5, lift / 260)}) translate(-155 -565)`} />}
      {sticker && body(true)}<g filter={`url(#${wob})`}>{body(false)}</g>{marks && <Marks f={f} mood={since < 4 ? 'none' : mood} />}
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
export const CutIn = ({f, a, b, y, h = 330, mood, bg = INK}) => {
  if (f < a || f >= b + 6) return null;
  const i = Math.min(1, (f - a) / 5), o = Math.max(0, (f - b) / 6), x = (1 - i) * (1 - i) * 1200 - o * o * 1300, d = f - a, z = 3 + d * 0.006;
  return (
    <div style={{position: 'absolute', left: -60, top: y - h / 2, width: 1200, height: h, transform: `translateX(${x}px) rotate(-3deg)`, overflow: 'hidden', background: bg, borderTop: `12px solid ${INK}`, borderBottom: `12px solid ${INK}`, boxSizing: 'border-box', boxShadow: '0 0 0 10px #fff'}}>
      {Array.from({length: 20}, (_, k) => <div key={k} style={{position: 'absolute', top: rnd(k + 60) * h, left: 1200 - ((d * (46 + 30 * rnd(k)) + rnd(k + 20) * 1900) % 2000), width: 260 + 300 * rnd(k + 40), height: 4 + 7 * rnd(k + 80), background: '#fff', opacity: 0.75}} />)}
      <Cat f={f} x={600 + (1 - i) * 200 - d * 0.8} y={h / 2 - 12 + 226 * z + boil(f, 60, 3)} s={z} keys={[{t: a - 9, mood, look: [0.9, 0.2]}, {t: a + 9, mood, look: [0.1, 0]}]} ground={false} marks={false} />
    </div>
  );
};
// one hand drew everything: paper props share the cat's slightly shaky line, redrawn every few frames
export const Hand = ({f, k = 0, amp = 5, children}) => {
  const id = `hand${k}`;
  return <><svg width={0} height={0} style={{position: 'absolute'}}><filter id={id} x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.014" numOctaves="2" seed={k * 11 + (Math.floor(f / 7) % 3) + 1} /><feDisplacementMap in="SourceGraphic" scale={amp * 2} xChannelSelector="R" yChannelSelector="G" /></filter></svg>
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, filter: `url(#${id})`}}>{children}</div></>;
};
