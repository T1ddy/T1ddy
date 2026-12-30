// The part-timer who walks through every scene: a chibi with milk-tea hair, two buns and an apron, drawn as a sticker.
// (x, y) is where the feet stand; about 470 px tall at s = 1. Arms are [shoulder, elbow] angles, 0 = hanging down, + = outwards.
import React from 'react';
import {boil, rnd} from './Page2';
const INK = '#2B2622', SKIN = '#FCE6D3', HAIR = '#C99A6B', HAIR2 = '#A97B50', TEE = '#FFF8EA', LIME = '#D4F53C', RED = '#E0341B';
const RAD = Math.PI / 180;
export const Kid = ({f, x, y, s = 1, rot = 0, mood = 'ok', arms = [[12, 10], [12, 10]], walk = 0, flip = false, apron = RED, phone = false, squash = 0}) => {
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
          {!halo && <><path d="M112 392 V436 H188 V392 M112 436 L98 512 Q150 522 202 512 L188 436" {...L(apron, 8)} /><path d="M136 464 q1 -14 15 -14 q14 1 13 13 q-1 9 -13 13 v5 M151 496 v0.5" fill="none" stroke="#fff" strokeWidth={7} /></>}
          <g transform={`rotate(${boil(f, 3, 0.7) - waddle * 0.5} 150 400)`}>
            {[-1, 1].map((k) => <g key={k} transform={`translate(${150 + k * 92} ${116 + lag * k * 0.5})`}><circle r={40} {...L(HAIR)} />{!halo && <path d="M-16 -14 q16 -14 30 2 M-8 8 q12 8 22 -4" fill="none" stroke={HAIR2} strokeWidth={6} />}<path d={`M${-k * 34 - 20} 26 q20 20 44 6`} fill="none" stroke={halo ? '#fff' : INK} strokeWidth={halo ? 40 : 25} />{!halo && <path d={`M${-k * 34 - 20} 26 q20 20 44 6`} fill="none" stroke={LIME} strokeWidth={11} />}</g>)}
            {tuft(-1)}{tuft(1)}
            <path d="M12 290 C4 344 12 390 56 402 C110 412 190 412 244 402 C288 390 296 344 288 290 C280 200 20 200 12 290Z" {...L(SKIN)} />
            <path d="M4 338 C-14 190 50 110 150 110 C250 110 314 190 296 338 C284 318 276 286 270 256 C246 278 204 276 178 240 C160 278 92 286 60 252 C46 280 26 318 4 338Z" {...L(HAIR)} />
            {!halo && <>
              <path d="M88 152 Q146 122 206 148" fill="none" stroke="#E2BB8E" strokeWidth={11} /><path d="M118 214 q6 22 -4 40 M226 222 q2 18 12 30" fill="none" stroke={HAIR2} strokeWidth={6} />
              <g transform="translate(236 226) rotate(28)"><rect x={-30} y={-10} width={60} height={20} rx={10} fill={LIME} stroke={INK} strokeWidth={7} /></g>
              {[92, 208].map((ex, k) => (blink && mood !== 'wow') ? <path key={k} d={`M${ex - 15} 326 h30`} stroke={INK} strokeWidth={9} />
                : mood === 'happy' ? <path key={k} d={`M${ex - 17} 332 q17 -28 34 0`} stroke={INK} strokeWidth={11} fill="none" />
                : mood === 'wow' ? <g key={k}><ellipse cx={ex} cy={322} rx={21} ry={26} fill="#fff" stroke={INK} strokeWidth={8} /><circle cx={ex + 2} cy={324} r={8} fill={INK} /></g>
                : <g key={k}><ellipse cx={ex} cy={324} rx={14} ry={mood === 'mad' ? 17 : 22} fill={INK} /><circle cx={ex + 4} cy={315} r={5} fill="#fff" /></g>)}
              {mood === 'mad' && <path d="M68 290 L112 304 M232 290 L188 304" stroke={INK} strokeWidth={11} />}
              {mood === 'think' && <path d="M72 288 L108 286 M190 280 L228 272" stroke={INK} strokeWidth={9} />}
              {mood === 'wow' ? <ellipse cx={150} cy={372} rx={13} ry={17} fill="#8E3B34" stroke={INK} strokeWidth={7} />
                : mood === 'happy' ? <path d="M124 350 Q150 358 176 350 Q172 386 150 386 Q128 386 124 350Z" fill="#D9776C" stroke={INK} strokeWidth={8} />
                : <path d={{ok: 'M130 354 q10 12 20 0 q10 12 20 0', mad: 'M130 368 q20 -18 40 0', think: 'M138 362 q14 -6 26 0'}[mood]} fill="none" stroke={INK} strokeWidth={8} />}
              <ellipse cx={58} cy={358} rx={16} ry={10} fill={RED} opacity={0.32} /><ellipse cx={242} cy={358} rx={16} ry={10} fill={RED} opacity={0.32} />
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
      {body(true)}{body(false)}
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
