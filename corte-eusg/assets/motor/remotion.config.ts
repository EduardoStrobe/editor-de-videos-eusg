// Options: https://remotion.dev/docs/config (each one is also a CLI flag).
import { Config } from "@remotion/cli/config";

Config.setVideoImageFormat("jpeg");
// qualidade da captura de cada quadro: o padrão do Remotion é JPEG 80, que amolecia a câmera ampliada e o exame.
// JPEG 100 fica praticamente sem perda (medido: ~60 dB na área do exame) e não deixa o render mais lento que o 80.
Config.setJpegQuality(100);
// h264 crf 15 (padrão 18): ~5 Mbps num corte vertical de 2 min, folgado para o Instagram recomprimir
Config.setCrf(15);
Config.setOverwriteOutput(true);
// Up to seven agents render at once on a 16 GB machine: keep the OffthreadVideo frame cache small (default would be
// half of the free RAM PER render) and do not let one render take every core. scripts/stills.mjs uses the same cap.
Config.setOffthreadVideoCacheSizeInBytes(400 * 1024 * 1024);
Config.setConcurrency(4);
