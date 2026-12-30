import React from 'react';
import {AbsoluteFill, Audio, Img, staticFile, useCurrentFrame, interpolate, spring, Easing} from 'remotion';
import {SERIF, SANS} from './fonts';
import {MASTHEAD} from './masthead';
import {Page2, camera2} from './Page2';
import T from './timeline.json';

const PAPER = '#ECE6D8', INK = '#17150F', NIGHT = '#121212', LIME = '#D4F53C', RED = '#E0341B';
const fps = T.fps, W = 1080, H = 1920;
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'};
const ease = (f, a, b, x = 0, y = 1, e = Easing.inOut(Easing.cubic)) => interpolate(f, [a, b], [x, y], {...cl, easing: e});
const pop = (f, at, damping = 13, stiffness = 210) => spring({frame: f - at, fps, config: {damping, stiffness, mass: 0.7}});
const mix = (a, b, p) => a + (b - a) * p;
const abs = (left, top, extra) => ({position: 'absolute', left, top, ...extra});

// ---- the front page. `f` drives its annotations; f = 0 is the clean page (also the last frame, so the loop closes).
const Bars = ({x, y, w, n, seed}) => Array.from({length: n}, (_, i) => (
  <div key={i} style={abs(x, y + i * 27, {height: 9, width: w * (i % 6 === 5 ? 0.55 : 0.9 + 0.1 * Math.abs(Math.sin(i * 7.3 + seed))), background: INK, opacity: 0.6})} />
));
const Paper = (p) => (p.copy.hook === 2 ? <Page2 {...p} /> : <Paper1 {...p} />);
const Paper1 = ({f, copy}) => {
  const strike = ease(f, T.strike, T.strike + 11, 0, 1, Easing.out(Easing.quad));
  const w1 = pop(f, T.wrong), w2 = pop(f, T.different);
  const sizes = copy.sizes ?? [280, 226, 164], tops = copy.tops ?? [262, 562, 822];
  return (
    <div style={{position: 'absolute', width: W, height: H, background: PAPER, color: INK, overflow: 'hidden'}}>
      <div style={abs(84, 128, {width: 912, textAlign: 'center', fontFamily: SERIF, fontWeight: 900, fontSize: 74, lineHeight: 1.1})}>{MASTHEAD}</div>
      <div style={abs(84, 226, {width: 912, height: 14, borderTop: `7px solid ${INK}`, borderBottom: `2px solid ${INK}`})} />
      <div style={abs(84, 1012, {width: 912, textAlign: 'center', fontFamily: SANS, fontWeight: 500, fontSize: 28, lineHeight: 1.3})}>Báo hư cấu, chỉ để minh họa</div>
      {copy.headline.map((t, i) => (
        <div key={t} style={abs(84, tops[i], {width: 912, textAlign: 'center', fontFamily: SERIF, fontWeight: 900, fontSize: sizes[i], lineHeight: 1.12, whiteSpace: 'nowrap', letterSpacing: '-0.02em'})}>{t}</div>
      ))}
      <div style={abs(84, 1060, {width: 912, height: 3, background: INK})} />
      <Img src={staticFile('halftone.png')} style={abs(84, 1092, {width: 590, height: 700})} />
      <Bars x={710} y={1096} w={286} n={26} seed={1} />
      <Bars x={84} y={1822} w={590} n={4} seed={4} />
      <Bars x={710} y={1822} w={286} n={4} seed={9} />
      <svg width={W} height={H} style={abs(0, 0)}>
        <path d="M 130 742 C 330 660, 560 700, 950 640 C 760 720, 420 730, 180 800 C 420 760, 700 760, 940 730" fill="none" stroke={RED} strokeWidth={26} strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - strike} opacity={strike > 0 ? 1 : 0} />
      </svg>
      {f >= T.wrong && f < T.different && <Sticker s={w1} rot={-6} bg={RED} fg="#fff" size={150} top={1190}>{copy.wrong}</Sticker>}
      {f >= T.different && <Sticker s={w2} rot={3} bg={LIME} fg={INK} size={98} top={1210}>{copy.different}</Sticker>}
      <Img src={staticFile('grain.png')} style={abs(0, 0, {width: W, height: H, mixBlendMode: 'multiply', opacity: 0.5})} />
    </div>
  );
};
const Sticker = ({s, rot, bg, fg, size, top, children}) => (
  <div style={abs(0, top, {width: W, display: 'flex', justifyContent: 'center'})}>
    <div style={{transform: `rotate(${rot}deg) scale(${mix(1.7, 1, s)})`, opacity: Math.min(1, s * 3), background: bg, color: fg, fontFamily: SANS, fontWeight: 800, fontSize: size, lineHeight: 1.2, padding: '20px 44px 28px', whiteSpace: 'nowrap', letterSpacing: '-0.03em'}}>{children}</div>
  </div>
);

// ---- the page, cut into four, becomes the thread
const PITCH = 610, CARD = {x: 214, w: 746, h: 404}, FOCUS_Y = 640;
const cam = (f) => T.focus.slice(1).reduce((y, at, i) => mix(y, (i + 1) * PITCH, ease(f, at - 11, at + 3)), 0);
const Post = ({f, i, copy}) => {
  const p = copy.posts[i], at = T.focus[i];
  const m = i > 3 ? 1 : ease(f, T.split + i * 2, T.split + 19 + i * 2);           // strip -> card
  const nudge = ease(f, T.cuts[Math.min(i, 2)], T.cuts[Math.min(i, 2)] + 5) * (i % 2 ? 22 : -22) * (1 - m);
  const x = mix(0, CARD.x, m) + nudge, y = mix(i * 480, FOCUS_Y + i * PITCH, m) - cam(f);
  const w = mix(W, CARD.w, m), h = mix(480, CARD.h, m);
  if ((i > 3 && f < T.split + 20) || y > H + 40 || y + h + 200 < 0) return null;
  const struck = ease(f, at + 6, at + 14, 0, 1, Easing.out(Easing.quad));
  const words = p.talk.split(' '), r = pop(f, at + T.reply);
  return (
    <>
      <div style={abs(x, y, {width: w, height: h, borderRadius: 40 * m, overflow: 'hidden', background: PAPER, color: INK})}>
        {m < 1 && <div style={{position: 'absolute', left: 0, top: -i * 480, opacity: 1 - ease(m, 0.35, 0.8)}}><Paper f={f} copy={copy} /></div>}
        <div style={abs(44, 38, {width: CARD.w - 88, opacity: ease(m, 0.6, 1)})}>
          <div style={{fontFamily: SERIF, fontWeight: 900, fontSize: 46, lineHeight: 1.2, marginBottom: 6}}>{p.section}</div>
          <span style={{fontFamily: SERIF, fontWeight: 500, fontSize: 41, lineHeight: 1.25, whiteSpace: 'nowrap', position: 'relative', opacity: 1 - 0.35 * struck}}>
            {p.press}
            <span style={abs(-6, '54%', {height: 5, width: `calc(${struck * 100}% + ${12 * struck}px)`, background: RED})} />
          </span>
          <div style={abs(0, 142, {opacity: 1 - ease(f, at + 2, at + 9)})}><Bars x={0} y={0} w={650} n={7} seed={i} /></div>
          <div style={{marginTop: 18, textWrap: 'balance', fontFamily: SANS, fontWeight: 800, fontSize: 80, lineHeight: 1.17, letterSpacing: '-0.035em'}}>
            {words.map((t, k) => {
              const s = pop(f, at + 9 + k * 2, 15, 260);
              return <span key={k} style={{display: 'inline-block', marginRight: '0.22em', opacity: Math.min(1, s * 2), transform: `translateY(${(1 - s) * 34}px)`}}>{t}</span>;
            })}
          </div>
        </div>
      </div>
      {f >= at + T.reply && (
        <div style={abs(CARD.x, y + CARD.h + 26, {width: CARD.w, display: 'flex', justifyContent: 'flex-end'})}>
          <div style={{transformOrigin: '100% 0%', transform: `scale(${r})`, background: LIME, color: INK, fontFamily: SANS, fontWeight: 500, fontSize: 50, lineHeight: 1.2, padding: '20px 36px 26px', borderRadius: '44px 8px 44px 44px', whiteSpace: 'nowrap'}}>{p.reply}</div>
        </div>
      )}
      <div style={abs(98, y, {width: 88, height: 88, borderRadius: 44, background: i % 2 ? PAPER : LIME, color: INK, transform: `scale(${pop(f, T.split + 16 + i * 3)})`, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: SERIF, fontWeight: 900, fontSize: 54, paddingBottom: 8, boxSizing: 'border-box'})}>{'BÁOCHÍ'[i]}</div>
    </>
  );
};
const Thread = ({f, copy}) => {
  const grow = ease(f, T.split + 18, T.focus.at(-1) + 20, 0, 1, Easing.linear);
  const flood = ease(f, T.payoff - 9, T.payoff + 1, 0, 1, Easing.in(Easing.cubic));
  const top = FOCUS_Y + 44 - cam(f), len = Math.max(0, grow * (5 * PITCH + 1200));
  return (
    <AbsoluteFill style={{background: NIGHT}}>
      <div style={abs(138, top, {width: 8, height: len, background: LIME, borderRadius: 4})} />
      {copy.posts.map((_, i) => <Post key={i} f={f} i={i} copy={copy} />)}
      {T.cuts.map((c, i) => f >= c - 6 && f < c + 2 && (
        <div key={c} style={abs(0, (i + 1) * 480 - 5, {height: 10, width: W * ease(f, c - 6, c, 0, 1, Easing.linear), background: LIME})} />
      ))}
      {flood > 0 && <div style={abs(138 * (1 - flood), 0, {width: mix(8, W, flood), height: H, background: LIME})} />}
    </AbsoluteFill>
  );
};

const Lines = ({f, at, lines, style}) => lines.map((t, i) => {
  const s = pop(f, at + i * 4, 16, 200);
  return <div key={t} style={{overflow: 'hidden', ...style}}><div style={{transform: `translateY(${(1 - s) * 112}%)`, paddingBottom: '0.08em'}}>{t}</div></div>;
});
const Payoff = ({f, copy}) => (
  <AbsoluteFill style={{background: LIME, color: INK}}>
    <div style={abs(96, 400, {width: 880})}>
      <Lines f={f} at={T.payoff} lines={copy.payoff} style={{fontFamily: SERIF, fontWeight: 900, fontSize: 182, lineHeight: 1.18, letterSpacing: '-0.02em', whiteSpace: 'nowrap'}} />
      <div style={{height: 70}} />
      <Lines f={f} at={T.payoff2} lines={copy.payoff2} style={{fontFamily: SANS, fontWeight: 800, fontSize: 152, lineHeight: 1.16, letterSpacing: '-0.045em', whiteSpace: 'nowrap'}} />
    </div>
  </AbsoluteFill>
);

export const Short = (copy) => {
  const f = useCurrentFrame();
  const drift = interpolate(f, [0, T.cuts[0] - 6], [0, 0.03], cl) + 0.05 * pop(f, 24) + 0.03 * pop(f, T.wrong);
  const settle = 1 - ease(f, T.different, T.cuts[0] - 6);              // back to full page before the cut
  const drop = spring({frame: f - T.loop, fps, config: {damping: 17, stiffness: 120}, durationInFrames: 30});
  return (
    <AbsoluteFill style={{background: copy.hook === 2 && f < T.cuts[0] - 6 ? '#E3DDCF' : NIGHT}}>
      {f < T.cuts[0] - 6 && <AbsoluteFill style={copy.hook === 2 ? camera2(f) : {transform: `scale(${1 + drift * settle})`, transformOrigin: '50% 36%'}}><Paper f={f} copy={copy} /></AbsoluteFill>}
      {f >= T.cuts[0] - 6 && f < T.payoff + 1 && <Thread f={f} copy={copy} />}
      {f > T.payoff && <Payoff f={f} copy={copy} />}
      {f >= T.loop && <AbsoluteFill style={{transform: `translateY(${(1 - drop) * H}px) rotate(${(1 - drop) * 7}deg)`}}><Paper f={0} copy={copy} /></AbsoluteFill>}
      <Audio src={staticFile(copy.hook === 2 ? 'sound2.wav' : 'sound.wav')} />
    </AbsoluteFill>
  );
};
