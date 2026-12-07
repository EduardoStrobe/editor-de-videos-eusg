// Tokens visuais dos cortes da Escola de Ultrassom. Único lugar com cor, fonte e zona de tela.
export const W = 1080;
export const H = 1920;

export const COR = {
  fundo: "#000000", // preto: os slides da EUSG têm fundo preto, o palco some na tela
  fundo2: "#121952", // azul quase marinho da marca (id-visual-escola-de-ultrassom)
  legenda: "#FFD60A", // amarelo do briefing (máximo contraste)
  contorno: "#000000",
  branco: "#FFFFFF",
  tinta: "#0B0F19",
  acento: "#3F52EB", // azul da marca (início do gradiente #3F52EB → #1A2790)
  siga: "#FFD60A",
};

export const FONTE = {
  legenda: "EUSG Legenda", // Arial Black (public/fonts/legenda.ttf)
  headline: "EUSG Headline", // Segoe UI Bold (public/fonts/headline.ttf)
  apoio: "EUSG Apoio", // Segoe UI Semibold (public/fonts/apoio.ttf)
};

/** Zonas (px). Áreas cobertas pela interface do Instagram: y < 220, y > 1500 e x > 960 (no lado direito). */
export const ZONA = {
  headline: { y: 250, maxW: 940, size: 62, linha: 1.18 },
  // Modo tela tem dois tamanhos de câmera, escolhidos por corte no montador (camLayout no corte.json):
  // "pequena" (webcam do bruto pequena, ex. butonologia 288×162): exame 1080×760, legenda entre os dois, câmera 380×214;
  // "grande" (webcam com resolução, ampliação ≤ 2,5×): tela dividida das referências do editor (maio S1/S4), exame 1080×700,
  // legenda logo acima da emenda (sobre o exame) e o professor na largura toda até o pé da tela.
  palco: { y: 430, w: 1080, h: 760, maxZoom: 2.2 }, // fundo preto, conteúdo do slide inteiro (contain)
  palcoGrande: { y: 430, w: 1080, h: 700, maxZoom: 2.2 },
  cam: { y: 1318, w: 380, h: 214, raio: 22, esmaece: 0 },
  camGrande: { y: 1130, w: 1080, h: 790, raio: 0, esmaece: 0 },
  pessoa: { y: 440, w: 1080, h: 1350 }, // modo "pessoa": recorte 4:5
  cheio: { y: 600, w: 1080, h: 608 }, // modo "cheio": 16:9 inteiro
  legenda: { cyTela: 1256, cyTelaGrande: 1066, cyPessoa: 1330, cyCheio: 1330, maxW: 900, size: 78, min: 56 },
  siga: { x: 640, yPessoa: 462, w: 400, h: 74, fonte: 31, xCompacto: 22, wCompacto: 214, hCompacto: 92 }, // pílula à direita; no modo pessoa/cheio fica no canto de cima, longe do rosto
};
