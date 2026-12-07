# editor-de-videos-eusg

Skills do [Claude Code](https://claude.com/claude-code) para edição de vídeo.

## corte-eusg — cortes verticais da Escola de Ultrassom

Transforma os vídeos longos do YouTube da Escola de Ultrassom (Dr. Augusto Teixeira) em cortes verticais 1080×1920 para Reels e Shorts. Ela segue o briefing mensal do time:

- legenda amarela com contorno preto, palavra a palavra;
- cortes de respiro (pausas acima de 0,3 s saem);
- headline fixa no topo;
- zoom leve nos momentos de impacto;
- "Siga para ver mais" piscando nos últimos 30 s;
- áudio em −14 LUFS.

O que ela faz sozinha:

- transcreve com tempo por palavra (faster-whisper) e corrige os termos técnicos com um dicionário;
- monta a base tirando respiros, erros e repetições;
- recorta o exame do slide automaticamente e aproxima a imagem de que o professor está falando;
- escolhe o tamanho da câmera pela qualidade do vídeo: grande (tela dividida) quando a webcam do bruto tem resolução, pequena quando não tem;
- renderiza em Remotion.

### Instalar

1. Instale o que está em **Precisa ter na máquina**, logo abaixo.
2. Baixe o repositório (botão **Code → Download ZIP**, ou `git clone`).
3. Copie a pasta `corte-eusg` para `C:\Users\<você>\.claude\skills\corte-eusg` (no Mac/Linux: `~/.claude/skills/corte-eusg`).
4. Abra o Claude Code e peça "cortes da escola de ultrassom" ou use `/corte-eusg`. Na primeira vez ele monta o projeto seguindo o `SKILL.md`: cria a pasta de trabalho, copia o motor e as fontes e roda o `npm install`.

### Precisa ter na máquina

- **Node.js 20+**.
- **Python 3.12**, baixado do [python.org](https://www.python.org/downloads/). Não use o da Microsoft Store. No instalador, marque **Add python.exe to PATH**. Depois, num terminal novo:

  ```
  python -m pip install numpy faster-whisper pillow
  ```

  Se `python --version` abrir a Microsoft Store ou disser "Python não foi encontrado", desligue os atalhos `python.exe` e `python3.exe` em Configurações > Aplicativos > Configurações avançadas do aplicativo > Aliases de execução do aplicativo e abra o terminal de novo. Os comandos da skill usam `python -P`, que precisa do Python 3.11 ou mais novo.
- **ffmpeg 5 ou mais novo**: `winget install Gyan.FFmpeg` (depois, abra o terminal de novo). A skill procura o ffmpeg e o ffprobe na variável `FFMPEG_DIR`, depois em `C:\ffmpeg\bin`, depois no PATH.
- **Git Bash**: vem com o Git for Windows, que o Claude Code no Windows já usa. O `lote.sh` roda nele.
- **Fontes**: Segoe UI Bold, Segoe UI Semibold e Arial Black. Elas são da Microsoft e por isso **não vêm no repositório**. Na primeira vez, a skill copia de `C:\Windows\Fonts` para `motion/public/fonts/` com nomes fixos: `segoeuib.ttf` → `headline.ttf`, `ariblk.ttf` → `legenda.ttf` e `seguisb.ttf` → `apoio.ttf`. Fora do Windows, ponha fontes equivalentes com esses três nomes nessa pasta. O `comparar.py` usa a fonte da variável `FONTE`; sem ela, tenta a Segoe UI Bold e, se não achar, usa a fonte padrão do Pillow.
- **Internet na primeira vez**: a primeira transcrição baixa o modelo whisper `small` (cerca de 480 MB, do Hugging Face) e o primeiro render ou still baixa o Chrome Headless Shell do Remotion.
- **GPU (opcional)**: a transcrição roda na CPU. Com placa NVIDIA, `--gpu` usa CUDA, mas só funciona com o cuBLAS 12 e o cuDNN 9 instalados.

### Como passar os cortes

A skill parte do briefing do mês (código, título, link e minutagem de cada corte) e do vídeo longo do canal (o bruto), que o time da EUSG guarda no Drive.

Sem acesso ao Drive da EUSG, ponha o bruto em `brutos/` dentro da pasta do projeto (ex.: `cortes-eusg/brutos/`) e passe as minutagens no chat, no formato do briefing, um corte por linha:

```
A1 | Título do corte | link do vídeo | 10:30–14:15
A2 | Outro título | link do vídeo | 22:05–24:40
```

Os títulos viram as headlines. A skill mostra o plano de cada corte e espera o seu ok antes de renderizar o lote.

### O que tem aqui

| Pasta | Conteúdo |
|---|---|
| `corte-eusg/SKILL.md` | instruções da skill: regras do briefing, layout, fluxo de produção, conferência |
| `corte-eusg/assets/motor` | projeto Remotion (composição, legenda, enquadramento), o montador `scripts/montar_base.py` e os scripts de render e de stills |
| `corte-eusg/assets/ferramentas` | transcrição (`transcrever.py`), folha de comparação com um corte antigo (`comparar.py`) e lote de render (`lote.sh`) |
| `corte-eusg/referencias` | padrão visual e editorial (`padrao.md`), dicionários de correção da transcrição (`correcoes_*.json`) e planos de exemplo (`planos-exemplo/`) |

### Licença

- O código e as instruções deste repositório estão sob a licença MIT (arquivo `LICENSE`).
- O **Remotion** tem licença própria: é gratuito para pessoas físicas e empresas de até 3 pessoas. Acima disso, precisa de licença da empresa: veja [remotion.dev/license](https://remotion.dev/license).

### Observações

- Brutos, transcrições, entregas e vídeos gerados não entram no repositório (`.gitignore`).
- Conteúdo médico: a conferência da skill é por quadros e medidas. Vale uma revisão humana do texto da legenda antes de postar.
