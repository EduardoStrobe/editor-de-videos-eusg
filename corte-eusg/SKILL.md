---
name: corte-eusg
description: Edita os cortes verticais (Reels/Shorts 1080×1920) da Escola de Ultrassom (EUSG, Dr. Augusto Teixeira) a partir dos vídeos longos do YouTube do canal, seguindo o briefing mensal do time (minutagens por corte, legenda amarela com contorno preto, cortes de respiro, headline em fonte nativa do Instagram, "Siga para ver mais" piscando nos últimos 30 s). Transcreve com tempo por palavra, monta a base cortando respiros e erros, recorta automaticamente o slide/exame ou o professor e renderiza em Remotion. Use sempre que pedirem "cortes da escola de ultrassom", "cortes do YouTube da EUSG", "cortes do Augusto", "lote de cortes do mês", "refazer cortes antigos" ou mandarem um briefing de cortes da EUSG — mesmo sem citar a palavra skill. Não usar para anúncios, carrossel, post estático ou landing page.
---

# /corte-eusg — cortes verticais da Escola de Ultrassom

Metodologia: transcrição com tempo por palavra, piloto antes do lote, conferência por quadros e medida de volume, entrega em levas. O que muda aqui é o produto: **o corte da EUSG é um trecho educativo completo** (1 a 2,5 min) que segue a minutagem do briefing e entrega a resposta, não um teaser de 30 s.

Padrão visual e editorial, com a análise de 50 cortes anteriores: `referencias/padrao.md`. Leia antes do primeiro corte de uma leva.

## Entrada

- **Briefing do mês**: documento com código (A1, B2…), título, link e minutagem de cada corte. Os títulos viram as headlines. Sem o documento, o usuário passa as minutagens no chat, no mesmo formato, um corte por linha (`A1 | título | link | 10:30–14:15`).
- **Bruto**: o vídeo longo do canal (o mesmo que foi ao YouTube, já com texto queimado e cortes da edição do vídeo longo), em `brutos/`: baixado da pasta do time ou posto ali pelo usuário (quem não tem acesso ao Drive da EUSG). Do Google Drive, arquivos > 100 MB baixam pelo navegador (aviso de vírus → botão "Fazer o download mesmo assim").

## Regras do briefing (valem sempre)

1. Legenda **amarela, negrito, contorno preto**, palavra a palavra (1–3 palavras por vez), sincronizada (±2 quadros).
2. **Cortes de respiro** (muito importante): pausas > 0,30 s saem; o montador faz isso sozinho a partir da transcrição.
3. **Tirar erros de gravação, repetições e devaneios** (frase que se repete, tropeço "melhor visualizada, melhor,", chamada para "o slide anterior", pedido de like/inscrição do YouTube, "vamos para a segunda pergunta" quando o corte é avulso).
4. **Dinamismo leve** em momento de impacto: zoom (1,14×) ou P&B curto. Sem exagero.
5. **Headline** em fonte nativa do Instagram (caixas brancas arredondadas, texto escuro, palavra-chave em azul da marca `#3F52EB`), fixa no topo o vídeo todo. Partir do título do briefing; encurtar para ≤ 28 caracteres por linha, 2 linhas.
6. **Fidelidade à minutagem** do briefing. Pode abrir com um gancho tirado de dentro do próprio trecho (pergunta ou frase forte do Augusto) e depois seguir em ordem.
7. **Revisar termos técnicos** na legenda: o whisper erra muito (TI-RADS → "t-rads/t-hards", cisto → "sisto", tireoide → "tiraoide", aorta → "horta", pâncreas → "Pancras", seguimento → "segmento"). Dicionários prontos em `referencias/correcoes_*.json`; leia o texto de cada corte inteiro antes de renderizar e acrescente o que faltar. Quando a fala tiver um lapso técnico (ex.: "aumentar a profundidade" querendo dizer diminuir), **tire a frase** em vez de legendar o erro, e avise.
8. **"SIGA PARA VER MAIS"** piscando (1 Hz) em um canto nos últimos 30 s.
9. Shorts do YouTube (cortes "Shorts N" no briefing): sem CTA (`"siga": false`) e com a aceleração por take que o briefing pedir (costuma ser 1,15–1,5×).

## Layout (motor em `assets/motor`)

| Modo | Quando | Composição (1080×1920) |
|---|---|---|
| `tela` | slide/exame + webcam do Augusto (butonologia, aulas) | **Tamanho da câmera automático, por corte** (o montador imprime `câmera: grande/pequena` e o motivo). **Grande** = tela dividida: exame 1080×700 em y 430, legenda logo acima da emenda (cy 1066), professor na largura toda de y 1130 ao pé da tela (1080×790), "Siga" no canto de cima à esquerda da câmera. **Pequena** = exame 1080×760, legenda em y≈1256, câmera 380×214 (raio 22) em y 1318, "Siga" à esquerda dela. Vai grande só se a webcam do bruto encher o bloco grande com ampliação ≤ 2,5× (`cam_escala_max`), ou seja webcam com ~316 px de altura ou mais; a da butonologia (288×162, precisaria de 4,9×) fica pequena — testado: ampliar 4,9× deixa a imagem mole. Forçar: `"cam_tamanho": "grande"` / `"pequena"` no plano. |
| `pessoa` | Augusto falando para a câmera | headline · recorte 4:5 (1080×1350 em y 440) · legenda y≈1330 |
| `cheio` | automático no modo pessoa quando o bruto escreve texto na largura toda | quadro 16:9 inteiro em y 600 (sem fundo desfocado: ampliava o texto queimado do bruto) |

- **Recorte automático por slide** (`"auto": true`): caixa do conteúdo claro, ignorando as áreas de `excluir` (faixa do título do slide, webcam, logo "ESCOLA DE ULTRASSOM", nome "DR. AUGUSTO TEIXEIRA", barra do player); a caixa só muda quando o slide muda e desliza em 9 quadros.
- **Foco manual** (`"foco"`): quando o slide tem várias imagens e ele fala de uma, aproxime essa imagem no trecho (tempo do bruto). Ex.: slide de 3 imagens → foco na do meio quando ele diz "seria essa do meio".
- **Máscaras**: tudo que está em `excluir` (menos a webcam) é pintado de preto no palco, então logo, nome, barra do PowerPoint, título do slide e tópicos de texto somem mesmo quando a caixa precisa da largura toda. O plano pode trocar a lista com `"mascarar"`.
- **Butonologia/aula em tela (bruto 1920×1080)**: `excluir` = título `{0,0,1920,175}` + webcam inteira `{1590,0,330,200}` (a borda de baixo dela desce até y 184 e, se ficar de fora, alarga a caixa) + nome `{60,915,420,85}` + logo `{1480,875,440,135}` + barra do PowerPoint `{0,1028,450,52}`. Texto de tópico ao lado de um vídeo do slide, ou barra de player de vídeo embutido no slide: acrescente a caixa em `excluir` (vira máscara preta).
- **Câmera** (`cam`, opcional `cam_centro_x`): o montador gera `public/<id>/cam.mp4` recortando a webcam **direto do bruto** (mesmos grupos e quadros do base.mp4, guardada sem perda em ffv1 4:4:4) e só então ampliando para o bloco escolhido, crf 12. `cam` = PiP inteiro (butonologia: `{1612,24,284,160}`; a webcam ocupa x 1610–1897, y 22–183 e o alto da cabeça encosta na borda de cima, rosto em x≈1763 → `cam_centro_x` 1763 para centrar o recorte do bloco grande). Filtro: bloco grande `hqdn3d=1:1:3:3` + lanczos afiado (`param0=5`) + `cas=0.7` (venceu um teste cego de 8 variantes; recortar do base.mp4, que é 2ª/3ª compressão, ficou entre os piores); bloco pequeno o mesmo com `cas=0.35`. O plano pode trocar com `"cam_filtro"`. O render usa JPEG 100 e crf 15 (`remotion.config.ts`): o padrão do Remotion (JPEG 80, crf 18) amolecia a imagem.
- **Slide com imagem em cima e foto/vídeo do aparelho embaixo** (caixa alta e estreita → exame pequeno no palco): ponha `foco` seguindo a fala, por tempo do bruto — imagem quando ele comenta a imagem ("fica escura", "a próstata da direita"), painel/vídeo quando fala do botão ("girando esse botão"), as duas quando compara. Exemplos prontos em `planos-exemplo/out-b3.json` e `out-b4.json`. O foco vale também para os pedaços de gancho (mesmo tempo do bruto).
- A amostra que aumentaria a caixa em mais de 15% de uma vez (transição/fade de slide) é ignorada; só duas amostras seguidas trocam a caixa.
- Áreas cobertas pela interface do Instagram: y < 220, y > 1500 e x > 960 na faixa de baixo. Rosto da câmera sempre acima de y 1500; "Siga" nunca em cima do exame (tapa rótulo de imagem) nem à direita da câmera (botões do Instagram).

## Montando o projeto

1. Crie uma pasta de projeto (ex.: `cortes-eusg/`) e copie `assets/motor/` para `motion/` e `assets/ferramentas/` para `ferramentas/` dentro dela. Trabalhe na cópia; os planos ficam em `planos/`, as transcrições em `transcricoes/`, os brutos em `brutos/` e as entregas em `entregas/`.
2. Fontes (não vêm no repositório, são da Microsoft), de dentro da pasta do projeto, no Git Bash:
   ```
   mkdir -p motion/public/fonts
   cp /c/Windows/Fonts/segoeuib.ttf motion/public/fonts/headline.ttf
   cp /c/Windows/Fonts/ariblk.ttf motion/public/fonts/legenda.ttf
   cp /c/Windows/Fonts/seguisb.ttf motion/public/fonts/apoio.ttf
   ```
   Fora do Windows: fontes equivalentes com esses três nomes na mesma pasta.
3. `npm install` dentro de `motion/` (Remotion 4.0.526).
4. Requisitos: Node 20+; ffmpeg 5+ (procurado em `FFMPEG_DIR`, depois `C:/ffmpeg/bin`, depois no PATH; instala com `winget install Gyan.FFmpeg`); Python 3.12 do python.org (com "Add python.exe to PATH", nunca o da Microsoft Store) e `python -m pip install numpy faster-whisper pillow`. Todos os comandos Python usam `python -P` (3.11+): não põe a pasta do script no caminho de import e mantém os pacotes do usuário. A primeira transcrição baixa o modelo `small` (~480 MB) e o primeiro render ou still baixa o Chrome Headless Shell do Remotion. A transcrição roda na CPU; `--gpu` usa CUDA, só com cuBLAS 12 e cuDNN 9 instalados.

## Fluxo de produção

1. **Ler o briefing** (ou as minutagens passadas no chat) e conferir os brutos do mês em `brutos/`.
2. **Transcrever só as janelas** do briefing (com 20 s de folga), de dentro da pasta do projeto: `python -P ferramentas/transcrever.py transcricoes "brutos/<bruto>.mp4" "630-855,925-1105" --rapido` (beam 1; na CPU, ~1,3× o tempo real, varia com a máquina; usa todos os núcleos, ou `THREADS=<n>`). Com GPU NVIDIA e cuBLAS 12/cuDNN 9 instalados, acrescente `--gpu`. Trecho duvidoso: rode de novo sem `--rapido` (beam 5) só naquela janela.
3. **Medir o bruto**: tire 2–3 quadros com grade e anote webcam, título, logo, nome (modo tela) ou rosto e faixa de texto queimado (modo pessoa). Coordenadas conhecidas em `referencias/padrao.md`.
4. **Plano por corte** em `planos/<id>.json` (exemplos em `referencias/planos-exemplo/`): takes com velocidade (1,12× pessoa, 1,18× tela), `remover`, gancho, `foco`, `enfases`, headline e correções. Mostrar ao usuário o resumo (início, fim, o que sai, gancho, duração) e esperar o ok antes do lote.
   - **id**: só letras, números e hífen (ex.: `out-a1`), sem `_`, espaço ou acento. Ele vira o id da composição do Remotion; o montador recusa outro formato.
   - **Bordas de take**: entra a palavra que *começa* antes de `ate` (o fim dela pode passar 0,4 s); o `de` aceita palavra que começa até 0,15 s antes. Ponha `de` logo antes da primeira palavra que você quer e `ate` logo depois do início da última. Confira no texto montado se não sobrou "Você tá", "E da imagem", "Eu" no fim ou "que…" no começo.
   - **Gancho**: frase inteira (sujeito + verbo), nunca terminando em "eu não tenho tanta…". Dois pedaços de gancho seguidos precisam ler como uma frase só ("a imagem fica o quê? Escura… a imagem fica muito brilhante, estourada").
   - Palavra que o whisper inventou ("quando é tarde") e não dá para recuperar: tire com `remover` em vez de legendar.
5. **Montar**: `python -P scripts/montar_base.py ../planos/<id>.json` (dentro de `motion/`) → `public/<id>/base.mp4` (−14 LUFS) + `corte.json`. `--so-dados` refaz só os dados (legenda, enquadramento) sem refazer o vídeo.
6. **Conferir** com stills, dentro de `motion/`: `node scripts/stills.mjs <id> --frames 30,600,1800 --scale 0.5 --out out/chk-<id>` grava `out/chk-<id>/f00030.png`, `f00600.png`, `f01800.png` (`f` + quadro com 5 dígitos). Monte a folha numa imagem só com os arquivos que ele imprimiu (quadro fora da duração não é gravado), um `-i` por quadro e `inputs=` igual ao número de quadros:
   ```
   ffmpeg -y -v error -i out/chk-<id>/f00030.png -i out/chk-<id>/f00600.png -i out/chk-<id>/f01800.png -filter_complex hstack=inputs=3 -q:v 3 out/chk-<id>/folha.jpg
   ```
   Se o ffmpeg não estiver no PATH, use o caminho completo (`$FFMPEG_DIR/ffmpeg` ou `C:/ffmpeg/bin/ffmpeg`).
7. **Piloto**: render de um corte e aprovar. Depois o lote, um render por vez, em segundo plano: `bash ferramentas/lote.sh "entregas/<mês>/leva 1" out-b1 out-b2 ...` (`REMONTAR=1` remonta as bases antes; `REF=<pasta>` faz a folha de comparação com o corte antigo salvo como `<id>.mp4`).
8. **Comparar** com um corte anterior do mesmo trecho, quando houver: `python -P ferramentas/comparar.py <anterior.mp4> <novo.mp4> <saida.jpg> "<rótulo>"` (4 quadros de cada, duração, LUFS, pico e pausas ≥ 0,25 s).
9. **Entregar** em `entregas/<mês>/leva N/` com nome `<código> - <título curto>.mp4`; cada rodada de ajustes vira uma leva nova.

## Conferência antes de entregar

- Legenda: ler o texto de cada corte inteiro (termos técnicos, números com vírgula e %, nomes).
- Áudio e vídeo com a mesma duração na base (o montador imprime as duas); volume −14 LUFS, pico ≤ −1 dBTP.
- Nada importante nas áreas cobertas; rosto da câmera inteiro; headline sem quebrar linha.
- "Siga para ver mais" aparece nos últimos 30 s e não cobre o achado do exame.
- Dizer sempre o que não foi verificado: a conferência é por quadros e medida, não assistindo.

## Limites conhecidos

- Termos técnicos: o whisper `small` com beam 1 erra; só o dicionário + leitura do texto pegam. Conteúdo médico novo pede revisão do time/Augusto antes de postar.
- Slide com várias imagens pequenas fica pequeno no palco se não houver `foco`.
- Se o professor mexe a webcam/zoom no meio da gravação, o recorte do modo pessoa é fixo (x 528–1392): confira os quadros.
- Vídeo do canal com texto cinético queimado: texto que cabe dentro do recorte 4:5 continua aparecendo (ex.: "TIRADS" gigante embaixo da nossa legenda em A1); a cartela numerada do vídeo longo ("1. Nódulo que cresce é câncer?") aparece nos primeiros ~2 s no modo `cheio`. O motor não apaga texto do bruto.
- Headline em Segoe UI Bold: parecida com o "Clássico" dos Stories, mas não é a fonte do Instagram (proprietária).
- Troca de modo (tela ↔ pessoa) dentro do mesmo corte ainda não existe: um modo por corte, mais `foco`.
