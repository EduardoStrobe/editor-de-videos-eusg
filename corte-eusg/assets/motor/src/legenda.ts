// Agrupa palavras em unidades curtas de legenda (1 a 3 palavras), sem atravessar pontuação final nem pausa.
import type { Palavra } from "./tipos";

export interface Unidade { texto: string; ini: number; fim: number }

const MAX_CHARS = 16;
const MAX_PALAVRAS = 3;
const PAUSA = 0.28; // s: pausa que obriga a quebrar
const fimFrase = (w: string) => /[.!?…]["”’)]*$/.test(w);
const virgula = (w: string) => /[,;:]["”’)]*$/.test(w);

export const montarUnidades = (ps: Palavra[], fps: number): Unidade[] => {
  const grupos: Palavra[][] = [];
  let atual: Palavra[] = [];
  const fecha = () => { if (atual.length) grupos.push(atual); atual = []; };
  ps.forEach((p, i) => {
    const w = p.w.trim();
    if (!w) return;
    if (atual.length) {
      const ult = atual[atual.length - 1];
      const texto = [...atual, p].map((x) => x.w.trim()).join(" ");
      if (fimFrase(ult.w) || virgula(ult.w) || p.s - ult.e > PAUSA || texto.length > MAX_CHARS || atual.length >= MAX_PALAVRAS) fecha();
    }
    atual.push({ ...p, w });
    if (i === ps.length - 1) fecha();
  });
  fecha();
  const limpa = (t: string) => t.replace(/[.,;:…]+$/g, "").replace(/^[-–—]\s*/, "");
  const us: Unidade[] = grupos.map((g) => ({ texto: limpa(g.map((x) => x.w).join(" ")), ini: Math.round(g[0].s * fps), fim: Math.round(g[g.length - 1].e * fps) }));
  for (let i = 0; i < us.length; i++) {
    const prox = i + 1 < us.length ? us[i + 1].ini : us[i].fim + 12;
    // a unidade fica na tela até a próxima começar, desde que a pausa seja curta (≤ 0,5 s)
    us[i].fim = prox - us[i].fim <= 15 ? prox : us[i].fim + 6;
    if (us[i].fim - us[i].ini < 6) us[i].fim = Math.min(prox, us[i].ini + 6);
  }
  return us;
};
