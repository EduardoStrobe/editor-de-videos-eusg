// Contrato de dados de um corte (public/<id>/corte.json), gerado por scripts/montar_base.py.
export interface Palavra { w: string; s: number; e: number }

/** Caixa em pixels do vídeo-fonte (1920×1080). */
export interface Caixa { x: number; y: number; w: number; h: number }

/**
 * Modos de enquadramento:
 *  - "tela": slide/exame grande (palco) + bloco da câmera do professor embaixo.
 *  - "pessoa": professor falando para a câmera, recorte vertical centrado no rosto.
 *  - "cheio": quadro 16:9 inteiro (quando há texto queimado na largura toda ou várias pessoas).
 */
export type Modo = "tela" | "pessoa" | "cheio";

export interface Enquadramento {
  de: number; // quadro inicial (inclusive) na linha do tempo do corte
  ate: number; // quadro final (exclusive)
  modo: Modo;
  palco: Caixa; // recorte do vídeo-fonte que vira o palco
  cam?: Caixa; // recorte da webcam (só no modo "tela")
}

export interface Enfase { f: number; tipo: "zoom" | "pb"; dur: number }

export interface Corte {
  id: string;
  fps: number;
  duracao: number; // em quadros
  video: string; // arquivo em public/<id>/
  headline: string[]; // linhas; *palavra* = destaque
  enquadramentos: Enquadramento[];
  palavras: Palavra[]; // tempos em segundos na linha do tempo do corte
  enfases: Enfase[];
  siga: { de: number } | null; // "Siga para ver mais" piscando a partir deste quadro
  nomeProfessor?: string | null;
  mascaras?: Caixa[]; // áreas do bruto cobertas de preto no palco (modo tela)
  camVideo?: string | null; // câmera do modo tela já recortada do bruto e ampliada (public/<id>/cam.mp4)
  camLayout?: "grande" | "pequena" | null; // tamanho do bloco da câmera, decidido pela resolução da webcam do bruto
}
