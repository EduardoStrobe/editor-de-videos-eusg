// Options: https://remotion.dev/docs/config (each one is also a CLI flag).
import { Config } from "@remotion/cli/config";

Config.setVideoImageFormat("jpeg");
// qualidade da captura de cada quadro: o padrão do Remotion é JPEG 80, que amolecia a câmera ampliada e o exame.
// JPEG 100 fica praticamente sem perda (medido: ~60 dB na área do exame) e não deixa o render mais lento que o 80.
Config.setJpegQuality(100);
// h264 crf 15 (padrão 18): qualidade constante, folgada para o Instagram recomprimir (o bitrate acompanha o conteúdo: ~1,5 Mbps num corte de slide)
Config.setCrf(15);
Config.setOverwriteOutput(true);
// Várias renderizações podem rodar em paralelo (scripts/render.mjs e scripts/stills.mjs dividem 2 vagas): o cache de
// quadros do OffthreadVideo fica pequeno (o padrão seria metade da RAM livre POR render; stills.mjs usa o mesmo teto)
// e um render usa só metade dos núcleos da máquina, seja ela qual for.
Config.setOffthreadVideoCacheSizeInBytes(400 * 1024 * 1024);
Config.setConcurrency("50%");
