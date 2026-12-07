// Composição vertical dos cortes da Escola de Ultrassom: headline fixa no topo, palco (exame/slide ou professor),
// bloco da câmera, legenda amarela palavra a palavra, ênfases (zoom / P&B) e "Siga para ver mais" nos últimos 30 s.
import React, { useEffect, useState } from "react";
import { AbsoluteFill, Audio, cancelRender, continueRender, delayRender, Easing, interpolate, OffthreadVideo, staticFile, useCurrentFrame } from "remotion";
import { fitText } from "@remotion/layout-utils";
import { COR, FONTE, H, W, ZONA } from "./estilo";
import { montarUnidades } from "./legenda";
import type { Caixa, Corte as Dados, Enquadramento } from "./tipos";

let fontes: Promise<void> | null = null;
const carregarFontes = () => {
  if (!fontes) {
    const ff = [
      new FontFace(FONTE.legenda, `url(${staticFile("fonts/legenda.ttf")})`, { weight: "900" }),
      new FontFace(FONTE.headline, `url(${staticFile("fonts/headline.ttf")})`, { weight: "700" }),
      new FontFace(FONTE.apoio, `url(${staticFile("fonts/apoio.ttf")})`, { weight: "600" }),
    ];
    fontes = Promise.all(ff.map((f) => f.load())).then((l) => l.forEach((f) => (document.fonts as unknown as { add(x: FontFace): void }).add(f)));
  }
  return fontes;
};
const useFontes = () => {
  const [ok, setOk] = useState(false);
  const [h] = useState(() => delayRender("fontes EUSG"));
  useEffect(() => {
    carregarFontes().then(() => { setOk(true); continueRender(h); }).catch((e) => cancelRender(e));
  }, [h]);
  return ok;
};

/** Mostra a região `caixa` do vídeo-fonte num retângulo de destino.
 *  cover: preenche o retângulo (corta o que sobra). contain: a caixa inteira aparece, centrada, e fora dela fica o fundo. */
const Recorte: React.FC<{ src: string; caixa: Caixa; w: number; h: number; zoom?: number; pb?: boolean; raio?: number; contain?: boolean; maxS?: number; mascaras?: Caixa[] }> = ({ src, caixa, w, h, zoom = 1, pb, raio = 0, contain, maxS = 99, mascaras = [] }) => {
  const s0 = contain ? Math.min(w / caixa.w, h / caixa.h, maxS) : Math.max(w / caixa.w, h / caixa.h);
  const cw = contain ? caixa.w * s0 : w; // janela visível
  const ch = contain ? caixa.h * s0 : h;
  const s = s0 * zoom;
  const cx = caixa.x + caixa.w / 2;
  const cy = caixa.y + caixa.h / 2;
  return (
    <div style={{ position: "relative", width: w, height: h, overflow: "hidden", borderRadius: raio, background: contain ? "transparent" : "#000" }}>
      <div style={{ position: "absolute", left: (w - cw) / 2, top: (h - ch) / 2, width: cw, height: ch, overflow: "hidden" }}>
        <OffthreadVideo src={src} muted style={{
          position: "absolute", width: 1920 * s, height: 1080 * s, left: cw / 2 - cx * s, top: ch / 2 - cy * s, maxWidth: "none",
          filter: pb ? "grayscale(1) contrast(1.08)" : undefined,
        }} />
        {mascaras.map((m, i) => (
          <div key={i} style={{ position: "absolute", left: cw / 2 - (cx - m.x) * s, top: ch / 2 - (cy - m.y) * s, width: m.w * s, height: m.h * s, background: "#000" }} />
        ))}
      </div>
    </div>
  );
};

const Headline: React.FC<{ linhas: string[]; f: number }> = ({ linhas, f }) => {
  const k = interpolate(f, [0, 10], [0, 1], { extrapolateRight: "clamp", easing: Easing.out(Easing.cubic) });
  const z = ZONA.headline;
  // um só tamanho para todas as linhas: o da linha mais longa medida na fonte (cabe em maxW menos o respiro da caixa)
  const [size] = useState(() => Math.min(z.size, ...linhas.map((l) => Math.floor(fitText({ text: l.replace(/\*/g, ""), withinWidth: z.maxW - 48,
    fontFamily: FONTE.headline, fontWeight: 700 }).fontSize))));
  return (
    <div style={{ position: "absolute", top: z.y, left: 0, width: W, display: "flex", flexDirection: "column", alignItems: "center", gap: 10,
      opacity: k, transform: `translateY(${(1 - k) * -18}px)` }}>
      {linhas.map((l, i) => (
        <div key={i} style={{ background: COR.branco, color: COR.tinta, fontFamily: FONTE.headline, fontWeight: 700, fontSize: size,
          lineHeight: `${Math.round(size * z.linha)}px`, whiteSpace: "nowrap", padding: "4px 22px 8px", borderRadius: 14, maxWidth: z.maxW, textAlign: "center",
          boxShadow: "0 6px 24px rgba(0,0,0,.35)" }}>
          {l.split(/(\*[^*]+\*)/).map((p, j) => p.startsWith("*")
            ? <span key={j} style={{ color: COR.acento }}>{p.slice(1, -1)}</span>
            : <span key={j}>{p}</span>)}
        </div>
      ))}
    </div>
  );
};

const Legenda: React.FC<{ d: Dados; f: number; cy: number }> = ({ d, f, cy }) => {
  const [unidades] = useState(() => montarUnidades(d.palavras, d.fps));
  let u = null;
  for (const x of unidades) if (x.ini <= f && f < x.fim) u = x;
  if (!u) return null;
  const g = f - u.ini;
  const k = interpolate(g, [0, 4], [0.82, 1], { extrapolateRight: "clamp", easing: Easing.out(Easing.back(2)) });
  const z = ZONA.legenda;
  // tamanho pela largura real do texto (contorno incluído), entre min e size
  const size = Math.max(z.min, Math.min(z.size, Math.floor(fitText({ text: u.texto.toUpperCase(), withinWidth: z.maxW, fontFamily: FONTE.legenda,
    fontWeight: 900, letterSpacing: "0.01em" }).fontSize / 1.12)));
  return (
    <div style={{ position: "absolute", top: cy - size * 0.6, left: 0, width: W, textAlign: "center" }}>
      <span style={{ display: "inline-block", transform: `scale(${k})`, fontFamily: FONTE.legenda, fontWeight: 900, fontSize: size,
        lineHeight: 1.05, color: COR.legenda, textTransform: "uppercase", WebkitTextStroke: `${Math.round(size * 0.16)}px ${COR.contorno}`,
        paintOrder: "stroke fill", textShadow: "0 5px 0 rgba(0,0,0,.55)", letterSpacing: "0.01em", whiteSpace: "pre" }}>
        {u.texto}
      </span>
    </div>
  );
};

// compacto = pílula de duas linhas ao lado da câmera (modo tela), longe do rosto e do exame
const Siga: React.FC<{ f: number; de: number; y: number; x?: number; compacto?: boolean }> = ({ f, de, y, x, compacto }) => {
  if (f < de) return null;
  const g = f - de;
  const entra = interpolate(g, [0, 8], [0, 1], { extrapolateRight: "clamp" });
  // pisca a 1 Hz sem ficar transparente: brilho e tamanho pulsam, a pílula fica sempre legível
  const pisca = 0.5 + 0.5 * Math.cos((g / 30) * Math.PI * 2);
  const z = ZONA.siga;
  return (
    <div style={{ position: "absolute", left: x ?? (compacto ? z.xCompacto : z.x), top: y, width: compacto ? z.wCompacto : z.w, height: compacto ? z.hCompacto : z.h,
      borderRadius: compacto ? 26 : z.h / 2, background: COR.siga, flexDirection: compacto ? "column" : "row", lineHeight: 1.02,
      display: "flex", alignItems: "center", justifyContent: "center", gap: 10, opacity: entra, filter: `brightness(${0.78 + 0.22 * pisca})`,
      transform: `scale(${(0.9 + 0.1 * entra) * (1 + 0.05 * pisca)})`, boxShadow: `0 0 0 4px #000, 0 0 ${10 + 26 * pisca}px rgba(255,214,10,${0.25 + 0.45 * pisca})` }}>
      {compacto ? (
        <>
          <span style={{ fontFamily: FONTE.legenda, fontWeight: 900, fontSize: z.fonte, color: "#000", letterSpacing: "0.02em", whiteSpace: "nowrap" }}>SIGA PARA</span>
          <span style={{ fontFamily: FONTE.legenda, fontWeight: 900, fontSize: z.fonte, color: "#000", letterSpacing: "0.02em", whiteSpace: "nowrap" }}>VER MAIS</span>
        </>
      ) : (
        <span style={{ fontFamily: FONTE.legenda, fontWeight: 900, fontSize: z.fonte, color: "#000", letterSpacing: "0.02em", whiteSpace: "nowrap" }}>SIGA PARA VER MAIS</span>
      )}
    </div>
  );
};

const zoomEm = (d: Dados, f: number) => {
  let z = 1;
  let pb = false;
  for (const e of d.enfases) {
    if (e.tipo === "zoom") {
      const a = interpolate(f, [e.f, e.f + 6, e.f + e.dur, e.f + e.dur + 8], [0, 1, 1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.inOut(Easing.cubic) });
      z = Math.max(z, 1 + 0.14 * a);
    } else if (f >= e.f && f < e.f + e.dur) pb = true;
  }
  return { z, pb };
};

export const Corte: React.FC<{ d: Dados }> = ({ d }) => {
  const f = useCurrentFrame();
  const ok = useFontes();
  const src = staticFile(`${d.id}/${d.video}`);
  let ie = d.enquadramentos.findIndex((e) => f >= e.de && f < e.ate);
  if (ie < 0) ie = d.enquadramentos.length - 1;
  let enq: Enquadramento = d.enquadramentos[ie];
  // troca de slide no mesmo modo: a caixa desliza da anterior para a nova em 9 quadros
  const ant = ie > 0 ? d.enquadramentos[ie - 1] : null;
  if (ant && ant.modo === enq.modo && f - enq.de < 9) {
    const k = interpolate(f - enq.de, [0, 9], [0, 1], { easing: Easing.inOut(Easing.cubic) });
    const mix = (a: number, b: number) => a + (b - a) * k;
    enq = { ...enq, palco: { x: mix(ant.palco.x, enq.palco.x), y: mix(ant.palco.y, enq.palco.y), w: mix(ant.palco.w, enq.palco.w), h: mix(ant.palco.h, enq.palco.h) } };
  }
  const { z, pb } = zoomEm(d, f);
  let palco: React.ReactNode;
  let cy: number = ZONA.legenda.cyTela;
  let ySiga: number = ZONA.siga.yPessoa;
  let sigaCompacto = false;
  let xSiga: number | undefined;
  if (enq.modo === "tela") {
    const grande = d.camLayout === "grande";
    const p = grande ? ZONA.palcoGrande : ZONA.palco;
    const c = grande ? ZONA.camGrande : ZONA.cam;
    if (grande) cy = ZONA.legenda.cyTelaGrande;
    palco = (
      <>
        {/* fundo preto no palco inteiro: sem ele o degradê azul aparecia como faixa dos lados/em cima do exame */}
        <div style={{ position: "absolute", top: p.y - 70, left: 0, width: W, height: p.h + 70, background: "linear-gradient(to bottom, rgba(0,0,0,0) 0px, #000 70px)" }} />
        <div style={{ position: "absolute", top: p.y, left: 0 }}><Recorte src={src} caixa={enq.palco} w={p.w} h={p.h} zoom={z} pb={pb} contain maxS={p.maxZoom} mascaras={d.mascaras} /></div>
        {d.camVideo && c.esmaece > 0 && <div style={{ position: "absolute", top: c.y + c.h - 2, left: 0, width: W, height: H - (c.y + c.h) + 2, background: "#000" }} />}
        {d.camVideo ? (
          <div style={{ position: "absolute", top: c.y, left: (W - c.w) / 2, width: c.w, height: c.h, overflow: "hidden", borderRadius: c.raio,
            boxShadow: c.esmaece > 0 ? undefined : "0 10px 30px rgba(0,0,0,.5)" }}>
            <OffthreadVideo src={staticFile(`${d.id}/${d.camVideo}`)} muted style={{ width: c.w, height: c.h, display: "block",
              filter: pb ? "grayscale(1) contrast(1.08)" : undefined }} />
            {/* pé do bloco esmaecendo para o preto: emenda limpa com o fundo e a legenda do Instagram por cima */}
            {c.esmaece > 0 && <div style={{ position: "absolute", left: 0, bottom: 0, width: c.w, height: c.esmaece, background: "linear-gradient(to bottom, rgba(0,0,0,0), #000)" }} />}
          </div>
        ) : enq.cam && (
          <div style={{ position: "absolute", top: c.y, left: (W - c.w) / 2, boxShadow: "0 10px 30px rgba(0,0,0,.5)", borderRadius: c.raio }}>
            <Recorte src={src} caixa={enq.cam} w={c.w} h={c.h} raio={c.raio} pb={pb} />
          </div>
        )}
      </>
    );
    // "Siga" fora do exame (em cima dele tapava rótulo de imagem): câmera pequena -> pílula à esquerda dela, na altura do meio;
    // câmera na largura toda -> canto de cima à esquerda, sobre a estante
    sigaCompacto = true;
    const zs = ZONA.siga;
    if (c.w < W) { xSiga = (W - c.w) / 2 - 28 - zs.wCompacto; ySiga = c.y + (c.h - zs.hCompacto) / 2; }
    else ySiga = c.y + 22;
  } else if (enq.modo === "pessoa") {
    const p = ZONA.pessoa;
    palco = <div style={{ position: "absolute", top: p.y, left: 0 }}><Recorte src={src} caixa={enq.palco} w={p.w} h={p.h} zoom={z} pb={pb} /></div>;
    cy = ZONA.legenda.cyPessoa;
    ySiga = ZONA.siga.yPessoa;
  } else {
    const p = ZONA.cheio;
    // sem fundo desfocado do próprio vídeo: ele ampliava o texto queimado do bruto e virava "texto fantasma" atrás da legenda
    palco = <div style={{ position: "absolute", top: p.y, left: 0 }}><Recorte src={src} caixa={enq.palco} w={p.w} h={p.h} zoom={z} pb={pb} /></div>;
    cy = ZONA.legenda.cyCheio;
    ySiga = ZONA.siga.yPessoa;
  }
  return (
    <AbsoluteFill style={{ background: `radial-gradient(120% 70% at 50% 30%, ${COR.fundo2} 0%, ${COR.fundo} 70%)` }}>
      {/* áudio vem de uma camada própria, sem recorte */}
      <Audio src={src} />
      {palco}
      {ok && <Headline linhas={d.headline} f={f} />}
      {ok && <Legenda d={d} f={f} cy={cy} />}
      {ok && d.siga && <Siga f={f} de={d.siga.de} y={ySiga} x={xSiga} compacto={sigaCompacto} />}
    </AbsoluteFill>
  );
};
