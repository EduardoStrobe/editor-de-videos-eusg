# Padrão de cortes verticais da Escola de Ultrassom (EUSG)

Este é o padrão visual e editorial dos cortes verticais (1080×1920) que a skill monta a partir das aulas e dos vídeos do canal da EUSG.

**Em conflito, vale o SKILL.md e assets/motor/src/estilo.ts.**

Convenções deste documento:
- As posições de tela estão em px de 1080×1920. As caixas do bruto estão em px de 1920×1080.
- "Motor" é o projeto Remotion de `assets/motor/`, copiado para `motion/` na pasta de projeto. `planos/`, `entregas/` e `motion/` ficam na pasta de projeto que o SKILL.md manda montar. `referencias/` e `assets/` são desta skill.
- "Regra N" é a regra N do briefing, na numeração do SKILL.md.
- "(medido em 50 cortes)" marca números tirados de uma análise de 50 cortes verticais anteriores. As medições não vêm no repositório.

Seções:
1. Problemas comuns a evitar.
2. O padrão EUSG, ou seja, o que o agente faz.
3. Checklist antes de entregar.

---

## 1. Problemas comuns a evitar

Estes são os problemas mais frequentes em cortes verticais feitos a partir de aula e de vídeo longo. Ao lado de cada um, como o padrão evita.

| # | Problema | Como o padrão evita |
|---|---|---|
| 1 | **Sem "Siga para ver mais"**, ou com a pílula entrando tarde ou saindo antes do fim | O motor põe a pílula sozinho de (duração − 30 s) até o último quadro. `siga: false` só nos Shorts (§2.8) |
| 2 | **Termo técnico errado na legenda**: TRADS, PAF, SEGMENTO, ESTILADO, AGITAL (lista completa em §2.6) | `correcoes` por material, lista de termos tirada do slide e leitura do texto inteiro antes da render (§2.6, §3) |
| 3 | **Legenda que muda o sentido**: unidade quebrada no meio de uma negação ("de mulheres não / têm a doença" inverte o dado), número trocado | Conferir toda negação e todo número contra o áudio (§3) |
| 4 | **Exame pequeno.** Com o 16:9 inteiro no meio da tela, o exame fica com 3–8% da tela (medido em 50 cortes) | Palco de 1080×760 (ou 1080×700) com o recorte do conteúdo de cada slide e `foco` na imagem citada (§2.3, §2.4) |
| 5 | **Câmera do professor minúscula** (~160×90), cobrindo o exame ou maior que ele | Bloco próprio, fora do exame: 380×214 abaixo da legenda ou 1080×790 em tela dividida, escolhido pela resolução da webcam (§2.4) |
| 6 | **Respiro não cortado.** As pausas do bruto ficam e chegam a 27% do tempo em silêncio (medido em 50 cortes) | Corte automático de toda pausa maior que 0,30 s. Meta: nenhum silêncio de 0,40 s ou mais (§2.9) |
| 7 | **Erros e devaneios mantidos**: autocorreção, lapso de número, palavra repetida, assunto de outra aula | Ler a transcrição inteira antes do plano e listar os trechos em `remover` (§2.9) |
| 8 | **Headline só nos primeiros segundos**, tapando a legenda do gancho, com três camadas de texto ao mesmo tempo na abertura | Headline fixa no topo (y 250–430) e legenda numa zona separada desde o quadro 0 (§2.5) |
| 9 | **Headline que entrega a resposta** que o slide ou a fala guardam, ou que pergunta o que o slide já mostra. Headline que foge do texto aprovado no briefing | Regra de texto da §2.5: partir do briefing, manter termo-chave e promessa, sem spoiler |
| 10 | **Abertura que depende do vídeo longo**: "Vamos para a segunda pergunta", "Aqui, voltando", "Quarta pergunta:", "Bom dia, tudo bem?" | A primeira frase é o gancho. A transição vai para `remover`, e um gancho de dentro da janela pode vir para a frente (§2.2) |
| 11 | **Final quebrado**: tela preta depois da última fala, CTA do YouTube que veio do bruto, fim no meio da frase, slide seguinte vazando | Fim na última palavra de uma frase conclusiva, com ~0,2 s de cauda. Arquivo do tamanho do conteúdo. Take fechado antes de qualquer CTA do bruto (§2.2, §2.8) |
| 12 | **Recorte que corta conteúdo**: fórmula sem um algarismo, valor ou nome cortado na borda, laudo partido, recorte só de parede | O modo tela mostra a caixa de conteúdo inteira (contain), então nenhum texto do slide é cortado. Stills em cada troca de enquadramento (§3) |
| 13 | **Sujeira de captura**: barra do PowerPoint, barra do navegador, faixa de notícias da TV, marca d'água de outra conta, barra do player | `excluir` no recorte automático, pintado de preto no palco. O cursor do mouse dentro do exame não sai: conferir e, quando atrapalhar, ajustar o `foco` |
| 14 | **Tela vazia**: 35–55% da tela em preto ou cinza-escuro, sem conteúdo (medido em 50 cortes), ou letterbox | Nos modos tela e pessoa, headline, palco, legenda e câmera ocupam a tela de y 250 para baixo o tempo todo. O modo cheio, que deixa faixas só de fundo, é exceção (§2.1, §2.4) |
| 15 | **Fundo desfocado do próprio vídeo**, com texto-fantasma atrás da legenda ou adiantando o que o slide ainda não mostrou (quadro parado) | Nenhum modo usa fundo desfocado. O fundo é o degradê liso da tela (§2.4) |
| 16 | **Nenhum dinamismo**: slide parado de 50 s a mais de 2 min sem nenhuma mudança na tela (medido em 50 cortes) | Ênfases de zoom e P&B nos momentos de impacto, `foco` por imagem e deslize na troca de slide (§2.7) |
| 17 | **Legenda pequena** (~42 px), só com sombra, ou mudando de tamanho e posição dentro do mesmo lote | Arial Black de 56–78 px com contorno de 16% e posição fixa por modo (§2.6) |
| 18 | **Legenda longa ou mal quebrada**: frase inteira de borda a borda, unidade terminando em "de cara a" ou "E o" | 1 a 3 palavras, até 16 caracteres, uma linha, largura máxima de 900 px, quebra em pontuação e pausa (§2.6) |
| 19 | **Pontuação errada na legenda**: espaço antes de hífen ou de % ("UTILIZÁ -LO", "5 %", "0, 5") | Regra de texto da §2.6 e `correcoes` |
| 20 | **Volume sem padrão**: de −8,7 a −23,6 LUFS, com true peak acima de 0 dBTP (medido em 50 cortes) | −14 LUFS e true peak de no máximo −1 dBTP, medidos no arquivo final (§2.10) |
| 21 | **Aceleração fora do pedido**: abaixo do valor do briefing, ou 1,5x no corte inteiro sem pedido | `vel` por take no plano: o valor do briefing ou 1,12x/1,18x (§2.9) |
| 22 | **Imagem mole**: rosto ampliado 3–4x, slide ampliado sobre fonte ruim, vídeo exportado a 2–2,5 Mbps | Limite de ampliação (2,2x no palco, 2,5x na câmera grande, 2x no modo pessoa) e render em crf 15 (§2.4, §2.11) |
| 23 | **Material de terceiros**: cena de filme e foto de pessoa famosa, memes, b-roll | Só material da EUSG (§2.2, item 5) |
| 24 | **Conteúdo repetido entre cortes** do mesmo lote, por minutagens que se sobrepõem | Conferir a sobreposição das minutagens no plano (§3) |
| 25 | **Exportação e nomes inconsistentes**: 24, 30 e 60 qps e duas resoluções no mesmo conjunto; o mesmo nome em lotes diferentes | Perfil único (1080×1920, 30 qps) e nome `<código> - <título curto>.mp4` numa pasta por mês e leva (§2.11) |

---

## 2. O PADRÃO EUSG (o que o agente faz)

### 2.1 Decisões de padrão

| Tema | Escolha | Por quê |
|---|---|---|
| Layout | **Remodelar** para o vertical com os modos "tela" e "pessoa". O modo "cheio" (16:9 inteiro) é exceção | O briefing pede remodelar para o vertical, com destaque ao exame e à câmera do professor. O 16:9 inteiro no meio da tela deixa o exame com 3–8% da tela (medido em 50 cortes) |
| Estilo da headline | **Caixas brancas com texto escuro**, uma caixa por linha | Tem o maior contraste e é o "texto com fundo" nativo do Instagram |
| Duração da headline | **Fixa do quadro 0 ao último** | Quem entra no meio precisa do contexto. E, com zona própria, ela não esconde a legenda do gancho |
| Texto da headline | **Parte do texto do briefing** e encurta só o necessário para caber em 2 linhas, mantendo o termo-chave e a promessa | O briefing é o texto aprovado. Reescrever do zero troca o sentido com facilidade |
| Caixa da legenda | **CAIXA ALTA** | Atende ao pedido de legenda com máxima visibilidade |
| Contorno da legenda | **Contorno preto grosso** (16% do corpo, 9 a 12 px) mais sombra | A regra 1 pede contorno preto. Só sombra perde contraste sobre imagem clara |
| Aceleração | **A do briefing por take**. Sem valor no briefing: **1,12x no modo pessoa e 1,18x no modo tela** (faixa de 1,10 a 1,20x) | O briefing pede acelerar até 1,2x quando necessário. 1,5x é o teto e só vale com pedido |
| CTA | **Por tipo**: Shorts do YouTube sem CTA (`siga: false`); os demais cortes com "Siga" nos últimos 30 s | Os briefings de Shorts pedem vídeo sem CTA; a regra 8 pede o "Siga". Tratar o "Siga" como CTA, e por isso tirá-lo dos Shorts, é interpretação, não regra escrita |
| Montagem | **Segue o briefing do lote** | Quando o briefing lista takes, montar os takes. Quando pede "um trecho contínuo", os únicos cortes internos são respiro e `remover`. O gancho pode ir para a frente, mas só com uma frase de dentro da minutagem |
| fps e resolução | **1080×1920, 30 qps** | Os brutos são 1920×1080 a 30 qps. Exportar a 60 qps só duplica quadros e dobra o arquivo |

### 2.2 Regras gerais (todo corte)

1. **Fidelidade à minutagem.** O trecho do briefing é a moldura. Dentro dela:
   - sai respiro, erro, devaneio, frase de transição ("Vamos para a segunda pergunta") e CTA de outra plataforma;
   - o gancho pode vir para a frente, com uma frase de dentro da janela.

   Registre no plano (`planos/<id>.json`) tudo o que saiu e por quê.
2. **A primeira frase é o gancho.** Nunca abrir com saudação, numeração da série do vídeo longo ou referência a algo de fora do corte.
3. **Terminar em frase completa e conclusiva**, com cauda de ~0,2 s depois da última palavra (o motor põe 0,09 + 0,12 s). O arquivo termina junto com o conteúdo.
4. **Legenda revisada termo a termo** contra o texto do slide e o áudio (detalhes em §2.6 e §3).
5. **Nada de material de terceiros**: memes, cenas de filme, fotos de pessoas reais, marca d'água de outra conta.
6. **Nada essencial nas zonas cobertas pelo Instagram**: y < 220 (barra do topo), y > 1500 (nome, descrição e áudio) e x > 960 na faixa de baixo (coluna de botões).

### 2.3 Por tipo de material

#### T1. Aula gravada em tela: slide + webcam do professor

Exemplos: aulas de butonologia, TI-RADS, endometriose e LUS, com a webcam em PiP, em círculo ou grande ao lado do slide.

Como montar:
- **Modo "tela"** com `auto: true`. O motor acha a caixa do conteúdo claro de cada slide (fora das áreas de `excluir`) e mostra essa caixa inteira no palco. A caixa só troca quando duas amostras seguidas mudam, então transição e fade de slide não contam.
- **`cam`**: a caixa da webcam no bruto. Na butonologia é x 1612, y 24, w 284, h 160, com `cam_centro_x` 1763 no rosto (`referencias/planos-exemplo/out-b1.json`).
- **Tamanho da câmera**: automático (§2.4). O PiP pequeno da butonologia vai para o bloco de 380×214 (~1,34x). Uma webcam 16:9 com ~316 px de altura ou mais vai para a tela dividida (1080×790). `"cam_tamanho": "grande"` ou `"pequena"` força um dos dois.
- **`excluir`**: tudo que não é conteúdo. Na butonologia:
  - a faixa do título: x 0, y 0, w 1920, h 175;
  - a webcam inteira: x 1590, y 0, w 330, h 200 (a borda de baixo dela desce até y 184 e, se ficar de fora, alarga a caixa);
  - o nome "DR. AUGUSTO TEIXEIRA": x 60, y 915, w 420, h 85;
  - o logo "ESCOLA DE ULTRASSOM": x 1480, y 875, w 440, h 135;
  - a barra do PowerPoint: x 0, y 1028, w 450, h 52.

  O que está em `excluir` (menos a webcam) é pintado de preto no palco. `"mascarar"` troca essa lista inteira.

  Inclua também, quando aparecerem:
  - a barra de título da janela;
  - a barra do navegador;
  - a marca d'água de outra conta;
  - a barra do player de um vídeo embutido no slide.
- **Slide com várias imagens** (3 USG lado a lado): use `foco` na imagem de que ele está falando. Sem foco, as três ficam pequenas mesmo no palco.
- **Tabela, laudo ou slide só de texto**: use `foco` no item que ele lê. Sem foco, o texto fica com ~20 px na tela, ilegível.
- **Slide com imagem em cima e foto ou vídeo do aparelho embaixo**: `foco` seguindo a fala (exemplos em `referencias/planos-exemplo/out-b3.json` e `out-b4.json`).
- **Câmera**:
  - PiP pequeno: use o PiP inteiro em `cam`.
  - Webcam grande ou moldura com mais de uma pessoa: marque em `cam` uma caixa em volta do rosto de quem fala.
  - Webcam em círculo: marque em `cam` a caixa do rosto dentro do círculo.
  - O montador corta a caixa na proporção do bloco (16:9 no pequeno, 1080:790 no grande). Quando a caixa é mais larga que o bloco, `cam_centro_x` centra o recorte no rosto.
- **Professora**: em algumas aulas e vídeos do canal, quem dá a aula é a Dra. Karina Giassi. Não chame de Augusto, nem na headline nem na legenda.

#### T2. Professor falando para a câmera (vídeo do canal já editado)

Exemplos: FAQ de tireoide (`referencias/planos-exemplo/out-a1.json`) e outros vídeos de pergunta e resposta.

Como montar:
- **Modo "pessoa"**: recorte 4:5 centrado no rosto. Na tireoide é x 528, y 0, w 864, h 1080, ampliado 1,25x.
- **`texto_queimado`**: a faixa do bruto onde o vídeo do canal escreve texto (na tireoide, y 780–920). Enquanto houver letra branca ou amarela nessa faixa fora do recorte, o motor passa para o modo "cheio" (com 0,3 s antes e 0,5 s depois), assim o texto aparece inteiro e não cortado.
- Texto queimado que cabe dentro do recorte continua aparecendo: o motor não apaga texto do bruto.
- **Insertos de tela cheia do bruto** (slide, USG, raio-X, b-roll em 16:9): o recorte 4:5 corta esses insertos nas laterais.
  - Hoje o motor só troca de modo pelo texto queimado. Até existir troca de modo por intervalo (§2.12), corte o trecho do inserto com `remover` ou prefira outro trecho.
  - Não corte o inserto pela metade.
- **Ênfases**: zoom no rosto na frase de impacto. P&B curto em "erro", "cuidado" ou "não é".
- **Recorte fixo**: se o professor mexe a câmera ou o zoom no meio da gravação, o recorte não acompanha. Confira nos stills.

#### T3. Live com slides e duas câmeras

Como montar:
- **Com slide na tela**: modo "tela". `cam` é a webcam de quem fala a maior parte do corte. `excluir` a barra do PowerPoint, as tags de nome e a barra de controles da transmissão.
- **Diálogo sem slide, com as duas câmeras**: modo "cheio" (`"modo": "cheio"` com `palco` no quadro inteiro: x 0, y 0, w 1920, h 1080). O motor ainda não troca a câmera por intervalo (§2.12).
- **Montagem**: siga os takes do briefing, com a frase-gancho na frente.
- **Polir mais que nos outros tipos**: live tem mais hesitação.
  - Palavra repetida e frase recomeçada vão para `remover`.
  - Gíria forte: pergunte antes de manter.
  - A legenda nunca diverge do áudio.
- **Valor em slide**: se o briefing pedir troca de valor no slide, confirme o valor atual antes. O motor não escreve sobre o slide: dá para esconder o valor antigo com uma caixa em `mascarar` (a lista inteira, com as outras máscaras) e avisar na entrega.
- **Nomes de revistas**: confira a grafia de cada revista científica citada contra o slide ou uma fonte, e consulte o time na dúvida.
- **Imagem de referência**: se o briefing citar uma imagem de referência de enquadramento que não veio junto, peça ao time antes de montar.

#### T4. Entrevista externa (rádio ou TV, convidado por videochamada)

Como montar:
- **Um modo por corte**, porque o motor ainda não troca de modo por intervalo (§2.12):
  - modo "pessoa" no convidado quando a janela da videochamada tem resolução: recorte 4:5 com ampliação de no máximo 2x (caixa com pelo menos 675 px de altura no bruto). Ampliar 3–4x deixa a imagem mole;
  - senão, modo "cheio" com a transmissão inteira (estúdio, letreiro da emissora), que também serve de prova social.
- **No modo pessoa, recorte acima da faixa de notícias e da tarja da emissora.**
- **Cortar cumprimentos e agradecimentos** da abertura.
- **Legendar a pergunta do entrevistador também.**

#### T5. Gravação de tela de documento (PDF ou artigo)

Como montar:
- **Modo "tela"** com `foco` em cada trecho lido.
- **`excluir`** a barra do navegador e a webcam.
- Se, mesmo com foco, o texto ficar abaixo de ~30 px no palco, a legenda carrega a informação. Nesse caso, prefira um trecho com imagem.

### 2.4 Layout (números do motor, `assets/motor/src/estilo.ts` e `assets/motor/src/Corte.tsx`)

**Tela inteira:**
- 1080×1920, 30 qps.
- Fundo: degradê radial do azul da marca #121952 para preto #000000 (`radial-gradient(120% 70% at 50% 30%, #121952 0%, #000000 70%)`).
- Zonas cobertas pelo Instagram: y < 220, y > 1500, e x > 960 na faixa de baixo.

**Modo "tela"** (slide ou exame mais a câmera do professor). O tamanho da câmera é escolhido por corte:
- O montador calcula quanto a webcam do bruto (`cam`) precisa ser ampliada para encher o bloco grande de 1080×790.
- Até 2,5x (`cam_escala_max`), a câmera é **grande**. Acima disso, é **pequena**. Numa webcam 16:9, isso dá ~316 px de altura ou mais para ser grande. O PiP de 284×160 da butonologia precisaria de 4,9x e fica pequeno.
- `"cam_tamanho": "grande"` ou `"pequena"` no plano força a escolha.
- O montador imprime `câmera: grande/pequena` e o motivo.
- A câmera é um vídeo próprio (`cam.mp4`), recortado direto do bruto e ampliado para o bloco.

Câmera pequena:

| Elemento | Posição | Detalhes |
|---|---|---|
| Headline | y 250 até ~430 (2 linhas) | — |
| Palco | 1080×760 em y 430–1190 | Fundo preto. O conteúdo aparece inteiro (contain). Ampliação máxima de 2,2x do bruto; com a caixa automática mínima (640×360 no bruto), chega a ~1,69x. As áreas de `excluir` (menos a webcam) saem pintadas de preto. Na troca de slide, a caixa desliza em 9 quadros |
| Legenda | centro em y 1256 | Fica entre o palco e a câmera |
| Câmera | 380×214, raio 22, em x 350–730, y 1318–1532 | O rosto fica acima de y 1500 |
| "Siga" | pílula compacta de 214×92, em duas linhas, em x 108–322, y 1379–1471 | À esquerda da câmera, na altura do meio dela, fora do exame |

Câmera grande (tela dividida):

| Elemento | Posição | Detalhes |
|---|---|---|
| Headline | y 250 até ~430 (2 linhas) | — |
| Palco | 1080×700 em y 430–1130 | Mesmas regras do palco da câmera pequena |
| Legenda | centro em y 1066 | Logo acima da emenda, sobre a parte de baixo do exame |
| Câmera | 1080×790, sem raio, em y 1130–1920 | O professor na largura toda, até o pé da tela |
| "Siga" | pílula compacta de 214×92, em duas linhas, em x 22–236, y 1152–1244 | Canto de cima à esquerda da câmera, fora do exame |

**Modo "pessoa"** (professor falando para a câmera):

| Elemento | Posição | Detalhes |
|---|---|---|
| Headline | y 250–430 | — |
| Recorte 4:5 | 1080×1350 em y 440–1790 | Preenche o bloco (cover). Ampliação de 1,25x a partir de 864×1080 do bruto |
| Legenda | centro em y 1330 | — |
| "Siga" | pílula de 400×74, em uma linha, em x 640–1040, y 462–536 | Canto de cima à direita, longe do rosto |

**Modo "cheio"** (texto queimado na largura toda, diálogo de 2 câmeras, abertura de TV):

| Elemento | Posição | Detalhes |
|---|---|---|
| Quadro 16:9 | 1080×608 em y 600–1208 | O bruto inteiro |
| Fundo | — | O degradê da tela. Sem fundo desfocado do próprio vídeo: ele ampliava o texto queimado do bruto e virava texto-fantasma atrás da legenda |
| Legenda | centro em y 1330 | — |
| "Siga" | igual ao modo pessoa (400×74 em x 640–1040, y 462–536) | — |

### 2.5 Headline

**Visual:**
- Uma caixa branca por linha: raio 14, respiro interno de 4 px em cima, 22 px dos lados e 8 px embaixo, com sombra.
- Texto #0B0F19 em Segoe UI Bold (`headline.ttf`), até 62 px. Todas as linhas ficam no tamanho da mais longa, que precisa caber em 892 px (os 940 px da zona menos o respiro).
- Entrelinha de 1,18 e 10 px entre as caixas.
- Topo em y 250.
- Destaque: a palavra entre `*asteriscos*` sai no azul da marca #3F52EB.
- A regra 5 pede fonte nativa do Instagram. A Segoe UI Bold imita o visual, mas não é a fonte do editor de texto do Instagram (§2.12).

**Tempo:**
- Entra em 10 quadros (fade e desce 18 px).
- Fica do início ao último quadro.
- Não divide a zona com a legenda.
- Exceção: se o briefing disser que o corte não precisa de headline (porque o título já está no slide), use `"headline": []` e `foco` no título do slide. Nesse caso, tire a faixa do título das máscaras (`"mascarar"` sem ela), senão ela sai preta.

**Texto:**
- **No máximo 2 linhas.** Uma 3ª linha invadiria o palco, que começa em y 430.
- Até ~28 caracteres por linha (regra 5 do SKILL.md). Com até ~26, a fonte fica nos 62 px. Acima disso, a linha mais longa reduz a fonte de todas.
- Ponto de partida: o texto do briefing. Encurte só para caber, mantendo:
  - o termo-chave (TI-RADS, ganho, profundidade);
  - a promessa (não é câncer, regra dos terços).
- Exemplo (`referencias/planos-exemplo/out-b1.json`): "A profundidade certa no ultrassom: aprenda a regra dos terços!" virou "Profundidade certa: / a *regra dos terços*".
- **Não entregar a resposta** quando o corte depende de suspense:
  - a headline não diz o diagnóstico enquanto o slide pergunta "Diagnóstico?";
  - se o slide já mostra a resposta desde o quadro 0, não pergunte "Você sabe qual?". Troque a pergunta por uma promessa.
- **Mesma grafia do slide e da legenda.**
  - "anembrionada", e não "anembrionária".
  - Siglas no padrão: TI-RADS, PAAF, beta-hCG. A do ultrassom transvaginal fica como está no slide (USGTV ou USG TV), nunca "USTVG".
- **Série**: marcar "PT 1/PT 2" quando o tema continua em outro corte. Não começar a headline com "Caso 2:" preso a outro corte.

### 2.6 Legenda

**Visual:**
- Arial Black (`legenda.ttf`, peso 900), CAIXA ALTA, amarelo #FFD60A.
- Contorno preto de 16% do corpo (9–12 px), pintado por baixo do preenchimento, mais sombra de 5 px (preto a 55%).
- Corpo de 56 a 78 px, ajustado à largura (largura máxima de 900 px).
- Sempre 1 linha, centrada em x 540.

**Unidades e tempo** (`assets/motor/src/legenda.ts`):
- 1 a 3 palavras e até 16 caracteres por unidade.
- A unidade quebra em fim de frase, em vírgula, ponto e vírgula ou dois-pontos, e em pausa maior que 0,28 s.
- Cada unidade entra no início exato da 1ª palavra (tempo por palavra do Whisper, depois de respiro e aceleração).
- Fica na tela até a próxima unidade se a pausa for de até 0,5 s. Se for maior, sai 6 quadros depois do fim da última palavra. Dura no mínimo 6 quadros.
- Animação: pop de escala de 0,82 a 1 em 4 quadros. É a única animação; não há karaokê.
- `?` e `!` no fim da unidade ficam. Ponto, vírgula, ponto e vírgula, dois-pontos e reticências saem.

**Posição** (§2.4):
- y 1256 no modo tela com câmera pequena;
- y 1066 no modo tela com câmera grande (sobre a parte de baixo do exame: confira nos stills se não cobre o achado);
- y 1330 nos modos pessoa e cheio.

**Texto:**
- Fiel ao áudio. Nada de reescrever.
- Números em algarismo, com vírgula decimal e % colado ("1,5 CM", "50%").
- Nada de espaço antes de hífen ou de %.
  - O montador cola na palavra anterior a pontuação solta (como "%") e o decimal que vem separado (",5" depois de um número).
  - Pronome com espaço ("VISUALIZÁ -LO") se corrige no `correcoes`.
  - O resto se pega na leitura.
- Lapso técnico na fala (ex.: "aumentar" querendo dizer "diminuir"): tire a frase em vez de legendar o erro, e avise.

**Revisão de termos** (regra 7, obrigatória):
- Dicionários prontos em `referencias/correcoes_<material>.json`:
  - tireoide: TI-RADS, cisto, tireoide, seguimento, ecogenicidade, isoecoicos;
  - butonologia: artéria, aorta, veia esplênica, pâncreas, mesentérica.
- Copie o do material para o campo `correcoes` do plano (o montador só lê o plano) e acrescente o que faltar. As chaves vão em minúsculas, sem pontuação, e podem ter mais de uma palavra.
- Mais a lista de termos lida do slide antes de montar.
- Pares que costumam sair errados:

| Errado | Certo |
|---|---|
| SEGMENTO | SEGUIMENTO |
| TRADS | TI-RADS |
| PAF | PAAF |
| PENIGNOS | BENIGNOS |
| ESTILADO | INSTILADO |
| SARTESK | SARTESCHI |
| AGITAL | SAGITAL |
| PÚBLICA | PÚBICA |
| PUBO RETAL | PUBORRETAL |
| REOCERVICAL | RETROCERVICAL |
| GEKKE | GOECKE |
| BALIC | BALIK |
| POR QUE ESTÁ | PORQUE ESTÁ |

Na dúvida, consultar antes de entregar, como o briefing pede.

### 2.7 Efeitos (dinamismo leve, regra 4)

No plano: `"enfases": [{"em": <tempo do bruto>, "tipo": "zoom" | "pb", "dur": <s>}]` (sem `dur`, vale 1 s).

**Ênfase "zoom":**
- O palco vai de 1x a 1,14x: entra em 6 quadros, segura e sai em 8.
- Duração típica de 1,2 a 1,5 s.
- Use em número, critério, achado ou conclusão.

**Ênfase "P&B":**
- Escala de cinza com contraste 1,08 no palco e na câmera, por 1,5 a 2,5 s.
- Use em "erro", "cuidado", "não é", ou numa virada.
- No máximo 2 por corte.

**Quantidade:**
- Mais ou menos 1 ênfase a cada 20–30 s de fala. O plano `referencias/planos-exemplo/out-a1.json` tem 3 zooms e 1 P&B num corte de ~2 min.
- Slide parado há mais de ~20 s recebe `foco` ou ênfase.

**Fora do padrão:**
- memes, cenas de filme, fotos de pessoas reais, b-roll de terceiros;
- emojis;
- transições de vazamento de luz.

As marcações vermelhas que já vêm no slide ficam.

### 2.8 CTA

- **"SIGA PARA VER MAIS"** numa pílula amarela #FFD60A, com borda preta de 4 px e texto preto em Arial Black 31 px:
  - no modo tela, pílula compacta de 214×92 em duas linhas ("SIGA PARA / VER MAIS"), à esquerda da câmera e fora do exame;
  - nos modos pessoa e cheio, pílula de 400×74 em uma linha só, no canto de cima à direita, longe do rosto;
  - entra em 8 quadros;
  - pulsa a 1 Hz sem ficar transparente: o brilho vai de 78% a 100%, a escala cresce até 5% e um brilho amarelo pulsa em volta;
  - vai de (duração − 30 s) até o último quadro. Em corte com menos de 30 s, fica desde o início.
- **Posição**: §2.4. Nunca em cima do exame (tapa rótulo de imagem) nem à direita da câmera (botões do Instagram).
- **Shorts do YouTube** (cortes chamados "Shorts N" no briefing): `siga: false`, sem CTA.
- **Nunca manter o CTA de outra plataforma que vem no bruto**: a fala "deixa o like e se inscreve", "segue o canal" ou a animação "INSCREVA-SE".
  - O take termina antes, ou o trecho vai em `remover`.

### 2.9 Ritmo: duração, aceleração, respiro

**Duração:**
- Sai da minutagem, depois de tirar respiro e de acelerar.
- Alvo de 60 a 150 s.
- Teto de 170 s: o Shorts aceita até 3 min, e a folga evita estourar.
- Mínimo de ~40 s.
- Se passar do teto, aperte o `remover` ou proponha PT 1/PT 2.

**Aceleração:**
- `vel` por take no plano.
- Se o briefing dá o valor (os briefings de Shorts costumam pedir de 1,15 a 1,5x por take), use esse valor.
- Sem valor no briefing: 1,12x no modo pessoa e 1,18x no modo tela.
- Nunca acima de 1,5x.
- Acima de 1,2x, avise na entrega para ouvirem os termos técnicos e os números.

**Respiro:**
- `respiro: 0.30`: toda pausa entre palavras maior que 0,30 s vira corte. Cada pedaço mantém 0,09 s de margem antes e depois.
- O montador também mede o áudio: todo silêncio abaixo de −38 dB maior que `pausa_audio` (padrão 0,30 s) vira corte, deixando 0,06 s de cada lado. `"pausa_audio": 0` desliga.
- Meta: nenhum silêncio de 0,40 s ou mais no arquivo final (medido a −35 dB).

**`remover`** (pares de tempo do bruto):
- erros e autocorreções: a frase errada, o "desculpa" e o recomeço saem, fica só a versão certa;
- lapsos de número ("acima de 1,5 e abaixo de 1");
- repetições ("passos passos");
- devaneios ("papo para outra aula");
- saudações;
- frases de transição entre perguntas.

### 2.10 Volume

- **Integrado: −14 LUFS.** O montador aplica `loudnorm=I=-14:TP=-1.5:LRA=11` na base.
- **True peak**: no máximo −1 dBTP no arquivo final.
- **Áudio da base**: AAC a 48 kHz, 192 kbps.

### 2.11 Entrega

**Arquivo:**
- MP4, H.264 yuv420p, 1080×1920, 30 qps.
- O render usa captura em JPEG 100 e crf 15 (`assets/motor/remotion.config.ts`). É qualidade constante, com folga para o Instagram recomprimir; o bitrate acompanha o conteúdo (~1,5 Mbps num corte de slide) e não serve de critério.
- Áudio AAC 48 kHz.
- Vídeo e áudio com a mesma duração.
- O `scripts/render.mjs` corrige o atraso de 43 ms que o AAC do Remotion deixa (remux sem recodificar). Se renderizar por outro caminho, confira a sincronia.

**Pasta e nome:**
- Pasta: `entregas/<mês>/leva N/`. Cada rodada de ajustes vira uma leva nova.
- Nome: `<código> - <título curto>.mp4`, com o código do briefing (ex.: A1, B2, "Shorts 12").
- A pasta por mês e o código no nome evitam que dois cortes de lotes diferentes (dois "B2", por exemplo) fiquem com o mesmo nome.

**Identificador e registro:**
- id do plano: só letras, números e hífen. Ele vira o id da composição no Remotion, que recusa outros caracteres, e o montador para com uma mensagem clara. Sugestão: `<mês abreviado>-<código>` (ex.: `out-a1`).
- O plano `planos/<id>.json` fica como registro do que entrou e do que saiu.

### 2.12 Pendências do motor para o padrão ficar completo

1. **Troca de modo por intervalo no plano** (pessoa para tela/cheio e de volta), para os insertos de tela cheia do vídeo do canal e para a entrevista que abre com a transmissão inteira.
2. **Câmera por intervalo**, para lives com duas pessoas que alternam a fala.
3. **Câmera pequena do modo tela**: o bloco desce até y 1532, ou seja, 32 px dentro da faixa coberta pela interface. O rosto fica acima, mas convém conferir nos stills.
4. **Fonte da headline** (regra 5): trocar a Segoe UI Bold pela fonte do editor de texto do Instagram, ou confirmar com o time que o visual atual basta.
5. **Lettering pedido no briefing** (texto solto na tela num momento do corte): o motor não tem esse elemento. Até ter, a única saída é pôr o texto na headline e avisar na entrega.

---

## 3. Checklist antes de entregar

### Plano (antes de montar)

- [ ] Minutagem do briefing conferida contra a transcrição: o trecho começa e termina onde o assunto começa e termina.
- [ ] A primeira frase é o gancho. Saudação, numeração ("segunda pergunta") e transição estão em `remover`.
- [ ] Erros, autocorreções, lapsos de número, repetições e devaneios estão em `remover`, com o motivo anotado.
- [ ] Nenhum CTA de outra plataforma no trecho, nem falado nem animado.
- [ ] Headline:
  - [ ] parte do briefing;
  - [ ] no máximo 2 linhas de até ~28 caracteres;
  - [ ] termo-chave com a grafia do slide;
  - [ ] não entrega a resposta que o slide ou a fala guardam.
- [ ] `vel` vem do briefing ou é 1,12x (pessoa) / 1,18x (tela). `respiro` é 0,30.
- [ ] Modo certo para o material (§2.3).
- [ ] No modo tela: `cam` e `excluir` medidos num quadro do bruto, com `foco` nos slides de várias imagens e nas tabelas.
- [ ] No modo pessoa: recorte no rosto e `texto_queimado` medido.
- [ ] `correcoes` do material copiadas para o plano e lista de termos do slide anotada.
- [ ] `siga` em false só nos Shorts do YouTube; nos demais, true.
- [ ] id do plano só com letras, números e hífen.
- [ ] Minutagens dos cortes do lote sem sobreposição.
- [ ] Pedidos específicos do corte no briefing atendidos ou anotados como pendência: velocidade por take, zoom pedido, lettering, "sem headline", troca de valor no slide, nomes de revistas, "enquadrar só o laudo".

### Base montada

- [ ] `python -P scripts/montar_base.py ../planos/<id>.json` (dentro de `motion/`) terminou com "base.mp4 ok", e as durações de áudio e vídeo que ele imprime são iguais. No modo tela, ele imprime também `câmera: grande/pequena` e o motivo.
- [ ] Duração final entre ~40 e 170 s (alvo: 60–150 s).
- [ ] Legenda lida inteira a partir das palavras de `motion/public/<id>/corte.json`, conferindo:
  - [ ] termos técnicos contra o slide;
  - [ ] siglas (TI-RADS, PAAF, beta-hCG);
  - [ ] seguimento × segmento, porque × por que;
  - [ ] toda negação e todo número contra o áudio;
  - [ ] nenhum espaço antes de hífen ou de %.

### Stills e prévia (metade da escala basta)

- [ ] Stills com `node scripts/stills.mjs <id> --frames <lista> --scale 0.5 --out out/chk-<id>` (dentro de `motion/`; `last` é o último quadro): em 1 s (quadro 30), em cada troca de enquadramento, em cada ênfase, no início do "Siga" e no último quadro.
- [ ] Exame ou slide inteiro no palco, sem texto cortado nas bordas.
- [ ] Nada de barra de PowerPoint, navegador, player, faixa de notícias ou marca d'água.
- [ ] Câmera mostrando o rosto inteiro. No modo pessoa, a legenda não cobre a boca nem os olhos, principalmente quando o bruto tem punch-in.
- [ ] Nada essencial em y < 220, y > 1500 ou x > 960 na faixa de baixo.
- [ ] "Siga para ver mais" legível, sem cobrir exame, rosto nem legenda.
- [ ] Headline visível do primeiro ao último quadro.
- [ ] Ênfases caindo na palavra de impacto. P&B com no máximo 2,5 s, no máximo 2 por corte.
- [ ] Sincronia da legenda com a voz no começo, no meio e no fim (desvio de até 2 quadros).
- [ ] Sem som, só pelo texto, dá para entender o corte.

### Arquivo final

Use o `ffprobe` e o `ffmpeg` que o motor usa: os da pasta em `FFMPEG_DIR`, senão os de `C:/ffmpeg/bin`, senão os do PATH.

- [ ] `ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,sample_rate,bit_rate -of compact "<arquivo>.mp4"` mostra h264, 1080×1920, 30/1, aac 48000. O bitrate do vídeo não é critério: o crf 15 é qualidade constante e um corte de slide fica perto de 1,5 Mbps. Imagem com blocos ou borrada indica que o render não usou o `remotion.config.ts`.
- [ ] `ffmpeg -hide_banner -i "<arquivo>.mp4" -af ebur128=peak=true -f null -` mostra I entre −15 e −13 LUFS e true peak de no máximo −1,0 dBTP.
- [ ] `ffmpeg -hide_banner -i "<arquivo>.mp4" -af silencedetect=n=-35dB:d=0.4 -f null -` não mostra nenhum silêncio.
- [ ] Último quadro com conteúdo: nada de rabo preto e nada do slide ou do assunto seguinte.
- [ ] Salvo em `entregas/<mês>/leva N/<código> - <título curto>.mp4`, com o plano em `planos/<id>.json`.
- [ ] Se houver um corte anterior do mesmo trecho: `python -P ferramentas/comparar.py <anterior.mp4> <novo.mp4> <saida.jpg> "<rótulo>"` (4 quadros de cada, duração, LUFS, pico e pausas).
