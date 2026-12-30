// The part-timer who walks through every scene: a cut-paper puppet with a white sticker edge.
// (x, y) is where the feet stand; it is 560 px tall at s = 1. Arms are [shoulder, elbow] angles, 0 = hanging down, + = outwards.
import React from 'react';
import {boil, rnd} from './Page2';
const INK = '#17150F', SKIN = '#F2C9A0';
const RAD = Math.PI / 180;
export const Kid = ({f, x, y, s = 1, rot = 0, mood = 'ok', arms = [[12, 10], [12, 10]], walk = 0, flip = false, apron = '#E0341B', phone = false, squash = 0}) => {
  const blink = f % 74 < 4 || f % 74 === 9, step = Math.sin(walk * 0.62), bob = walk ? -Math.abs(Math.cos(walk * 0.62)) * 14 : Math.sin(f / 9) * 3;
  const legs = [[128, step], [172, -step]].map(([hx, q]) => { const fx = hx + q * 46, fy = 536 - Math.max(0, Math.cos(walk * 0.62) * Math.sign(q || 1)) * (walk ? 22 : 0); return {hx, fx, fy, kx: (hx + fx) / 2 + (walk ? 12 : 0), ky: 465}; });
  const arm = ([a, b], side) => { const sx = 150 + side * 56, sy = 282 + bob, x1 = sx + side * Math.sin(a * RAD) * 66, y1 = sy + Math.cos(a * RAD) * 66; return {sx, sy, x1, y1, x2: x1 + side * Math.sin((a + b) * RAD) * 64, y2: y1 + Math.cos((a + b) * RAD) * 64}; };
  const A = [arm(arms[0], -1), arm(arms[1], 1)];
  const body = (halo) => {
    const line = halo ? {stroke: '#fff', strokeWidth: 34, fill: '#fff'} : {stroke: INK, strokeWidth: 8}, limb = (w, c) => ({fill: 'none', stroke: halo ? '#fff' : c, strokeWidth: halo ? w + 30 : w, strokeLinecap: 'round', strokeLinejoin: 'round'});
    const f_ = (c) => (halo ? '#fff' : c);
    return (
      <g strokeLinejoin="round">
        {legs.map((l, i) => <g key={i}>
          <path d={`M${l.hx} ${405 + bob} Q${l.kx} ${l.ky} ${l.fx} ${l.fy - 14}`} {...limb(42, INK)} />{!halo && <path d={`M${l.hx} ${405 + bob} Q${l.kx} ${l.ky} ${l.fx} ${l.fy - 20}`} {...limb(27, '#5F7E92')} />}
          <path d={`M${l.fx - 22} ${l.fy + 12} q0 -34 26 -30 q34 6 36 30z`} {...line} fill={f_('#FBF8F0')} />
        </g>)}
        <g transform={`translate(0 ${bob})`}>
          <path d="M88 262 Q150 236 212 262 L218 418 H82Z" {...line} fill={f_('#FBF8F0')} />
          {!halo && <><path d="M108 254 V300 H192 V254 M108 300 L96 424 H204 L192 300" fill={apron} stroke={INK} strokeWidth={8} /><rect x={122} y={346} width={56} height={40} rx={6} fill="none" stroke={INK} strokeWidth={6} /></>}
        </g>
        {A.map((a, i) => <g key={i}>
          <path d={`M${a.sx} ${a.sy} L${a.x1} ${a.y1} L${a.x2} ${a.y2}`} {...limb(38, INK)} />{!halo && <><path d={`M${a.x1} ${a.y1} L${a.x2} ${a.y2}`} {...limb(23, SKIN)} /><path d={`M${a.sx} ${a.sy} L${a.x1} ${a.y1}`} {...limb(24, '#FBF8F0')} /></>}
          {i === 1 && phone && <rect x={a.x2 - 24} y={a.y2 - 66} width={48} height={82} rx={9} {...line} fill={f_(INK)} />}
          <circle cx={a.x2} cy={a.y2} r={17} {...line} fill={f_(SKIN)} />
        </g>)}
        <g transform={`translate(0 ${bob * 1.4}) rotate(${boil(f, 3, 0.8)} 150 230)`}>
          <path d="M150 74 C214 74 236 122 232 166 C228 224 192 246 150 246 C108 246 72 224 68 166 C64 122 86 74 150 74Z" {...line} fill={f_(SKIN)} />
          {!halo && <>
            <path d="M66 168 C56 90 100 60 152 60 C210 60 244 96 234 172 C222 160 218 140 214 126 C196 138 172 132 160 118 C140 138 104 142 88 132 C86 148 78 160 66 168Z" fill={INK} />
            <path d="M84 100 C96 44 204 44 216 100 Z" fill={apron} stroke={INK} strokeWidth={8} /><path d="M78 102 Q150 82 262 108 L258 120 Q150 100 80 116Z" fill={apron} stroke={INK} strokeWidth={7} />
            {[118, 184].map((ex, k) => blink && mood !== 'wow' ? <path key={k} d={`M${ex - 12} 170 h24`} stroke={INK} strokeWidth={7} strokeLinecap="round" />
              : mood === 'happy' ? <path key={k} d={`M${ex - 14} 174 q14 -20 28 0`} stroke={INK} strokeWidth={8} fill="none" strokeLinecap="round" />
              : <g key={k}><ellipse cx={ex} cy={170} rx={mood === 'wow' ? 17 : 10} ry={mood === 'wow' ? 20 : 13} fill={mood === 'wow' ? '#fff' : INK} stroke={INK} strokeWidth={mood === 'wow' ? 6 : 0} />{mood === 'wow' && <circle cx={ex + 2} cy={172} r={7} fill={INK} />}</g>)}
            {mood === 'mad' && <path d="M98 142 L134 154 M204 142 L168 154" stroke={INK} strokeWidth={9} strokeLinecap="round" />}
            {mood === 'think' && <path d="M100 144 L132 146 M168 138 L200 128" stroke={INK} strokeWidth={8} strokeLinecap="round" />}
            {mood === 'wow' ? <ellipse cx={151} cy={214} rx={13} ry={17} fill={INK} /> : <path d={{ok: 'M132 208 q19 14 38 0', happy: 'M124 202 q27 38 54 0z', mad: 'M130 218 q21 -18 42 0', think: 'M136 214 q16 -6 32 -2'}[mood]} fill={mood === 'happy' ? INK : 'none'} stroke={INK} strokeWidth={8} strokeLinecap="round" strokeLinejoin="round" />}
            <circle cx={94} cy={200} r={11} fill="#E0341B" opacity={0.35} /><circle cx={208} cy={200} r={11} fill="#E0341B" opacity={0.35} />
          </>}
        </g>
      </g>
    );
  };
  return (
    <svg width={400} height={640} viewBox="-50 -50 400 640" style={{position: 'absolute', left: x - 200, top: y - 600, overflow: 'visible', transformOrigin: '200px 600px', transform: `rotate(${rot}deg) scale(${(flip ? -s : s) * (1 + squash * 0.6)}, ${s * (1 - squash)})`, filter: 'drop-shadow(10px 12px 0 rgba(23,21,15,.25))'}}>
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
