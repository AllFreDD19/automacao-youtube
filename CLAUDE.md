# Automação de vídeos para canais dark (YouTube)

Ferramenta em Python que produz vídeos completos: roteiro → narração → visuais → edição → thumbnail.
Uso e comandos: ver `LEIA-ME.md`. Rodar com `.\rodar.bat <comando>`; chaves em `.env` (o dono preenche, nunca pedir no chat).

## Decisões do dono (valem para todos os canais)
- Conversa no chat: sempre em português (Brasil), inclusive explicações técnicas e resumos.
- Meta: expandir para mais canais. Cada canal novo ganha uma seção em "Canais" (copiar o modelo no fim da seção).
- Meta de cada canal: 1.000 inscritos. RITMO NOVO (dono, 2026-12-22, substitui o de 3-4/dia): 1 vídeo longo a cada 1-2 dias,
  feito com 100% do potencial (mais longo, mais imagens reais, animações com movimento). Duração pelo material: tema atual
  ou livro conforme os dados verificados que houver (não esticar). ENTREGA de novo vídeo a vídeo, assim que fica pronto
  (o "tudo junto" de 2026-12-22 ficou confuso). Tempo livre: pensar e testar formatos novos (`modelos/nuvem/NOVOS_FORMATOS.md`).
- Roteiros seguem o Prompt Mestre em `prompts/roteiro_mestre.md` (não alterar sem pedido): abertura de retenção nos
  primeiros 30-45 s (1a frase confirma título e thumb, 2+ loops de curiosidade, revelação só no último terço) e
  regra dos 3 CTAs (depois da abertura, no meio do vídeo e no final).
  Quando a seção do canal (em "Canais") disser outra coisa (formato, capítulos, CTAs), vale a seção do canal.
- Custo zero: só serviços gratuitos (Nemotron e FLUX com créditos NVIDIA, Clipchamp, Edge TTS, Kokoro e Piper locais,
  Pixabay, Pexels, Wikimedia, NASA, Openverse, Unsplash, FFmpeg, CLIP e Whisper locais).

- Melhorias de embalagem e retenção (2026-12-19, plugin youtube-long-form, valem para Impérios e Le Disciple):
  título + thumb decididos ANTES do roteiro (a 1a frase confirma os dois; thumb com 2-4 palavras que não repetem o
  título); um re-gancho a cada ~60-90 s (pergunta/promessa do próximo trecho), sem enchimento; a CTA final aponta um
  vídeo do próprio canal do mesmo assunto ("próximo vídeo", ver `temas_usados.md`) e a descrição cita esse vídeo;
  1a linha da descrição = gancho com a palavra-chave da busca; capítulos com palavras de busca. Não inventar métricas.
  No YouTube Studio, marcar "conteúdo alterado" só se alguma cena parecer real sem ser (animações estilizadas não).
  Conferência automática: `modelos/nuvem/checar_embalagem.py projetos/<pasta>` (roda sozinho no `cadeia_editar.sh`)
  mede abertura x título, maior trecho sem re-gancho (≤ 90 s), CTA final, 1a linha da descrição, alternativos e
  capítulos. Para corrigir sem mudar o nº de cenas: trocar frases (mesmo nº de frases), regravar só os blocos
  mudados, realinhar e `mesclar_visuais.py <pasta> <roteiro_antigo.json>` devolve as imagens às cenas.

- Retenção e pesquisa de canais (dono, 2026-12-26; vale para todos os canais): dois agentes em `.claude/agents/`.
  `analista-retencao`: `python -m automacao.retencao prever <pasta>` (riscos ANTES do render: silêncios, imagem sem
  troca > 12 s, sem re-gancho > 90 s, CTA, abertura; roda sozinho no `motion.render`) e `real <pasta> <retention.csv>
  --video ID --canal <pasta do canal>` (curva real: liga cada queda à cena e à fala, propõe correção, grava
  `LICOES_RETENCAO.md` do canal). Curvas reais: `retencao baixar` SÓ no Windows, com OAuth do dono (client_secrets.json
  criado por ele no Google Cloud; nunca no chat), via github.com/CaiqueDourado/youtube-retention-csv (MIT); sem isso,
  print do gráfico do Studio lido à mão (aproximado). Vídeo publicado: cortes pelo Editor do Studio.
  `pesquisa-canais`: `python -m automacao.referencias medir|tabela|buscar` (histórico em `referencias_canais/metricas.jsonl`,
  notas em `referencias_canais/NOTAS.md`); vídeos de referência vêm do dono (chat ou `referencias_canais/entrada/`) ou
  de material com licença no Internet Archive; YouTube/Vimeo bloqueiam aqui e não se contorna.

- Estilo "documentário de ciência" (dono, 2026-12-26; referência: vídeo do petróleo do canal "O Mundo e Tudo ao Redor"):
  análise em `referencias_canais/ESTILO_DOC3D.md`. Modelos novos do motion em `automacao/motion/doc3d.js`: `globo`
  (texturas NASA em `biblioteca/globo/`, `python -m automacao.mapas globo`), `mapa` (satélite NASA/USGS Landsat, domínio
  público: `python -m automacao.mapas mapa <pasta> <nome> "<lugar>" --km 30`; contorno/anéis/grade em lat/lon), `corte`
  (bloco/frente de rocha em camadas, fluidos, poços, afundamento), `graos` (poros, compactação), `grafico_linha` (com
  fonte), `livro` ("IDEIA EQUIVOCADA"), `regua`, `foto` (crédito no canto); manchete curta em maiúsculas com unidade
  pequena "(30 ft)"; `"legenda": false` no storyboard para o visual da referência. Mapas do Google/Esri/EOX: NÃO (licença).
  Onde usar: `python -m automacao.estilo_doc avaliar` (Impérios SIM 30-50%; So Why Do We? em parte; Le Disciple/coreano
  pouco; jogos/Popô não) e `planejar <pasta> --canal X [--aplicar]` sugere cena a cena. Exemplo: `projetos/teste-doc3d`.
  v2 (dono, 2026-12-26: "cru, cores opacas, sem movimento, a cena parece repetir"): globo com nuvens, luzes noturnas, brilho do
  mar e atmosfera; bloco que gira com cidade em miniatura (`"cidade": true`); grãos em 3 profundidades; mapa em sobrevoo
  (`"inclina"`); sons próprios; reenquadramento virou movimento suave (não corta mais para o mesmo conteúdo). Comparação
  A (doc) x B (motion com peças do doc) e tempos por modelo no fim de `referencias_canais/ESTILO_DOC3D.md`; o render grava
  `tempo_render.json`. Outras sessões: `bash modelos/nuvem/puxar_melhorias.sh` junta este branch (sessão nova começa do main).
  v3 (dono, 2026-12-27, depois dos testes Pompeya/Ebbinghaus/Diogène: "movimento trava e às vezes não faz sentido; não se
  limite às referências, faça montanhas, mar, lugares"): (1) grão de filme agora muda a cada quadro (12x/s em 30 q/s dava
  cadência 2-3 quadros = sensação de travar); (2) câmera com propósito: aproximação lenta e contínua para o assunto, sem
  alternar aproximar/afastar nem balançar de lado (`"camera": "afastar"` só para revelar o todo); reenquadramento lento
  (1,4 s); (3) modelo `paisagem` (doc3d.js) em camadas com paralaxe e luz/sombra por pico: `tipo` montanhas (vulcão com
  fumaça e `ev.erupcao`), mar (navio antigo, brilho do sol, ondas), submarino (raios de luz, peixes, algas, ruínas), deserto
  (dunas, caravana), cidade_antiga (acrópole com templo, casas, porto); `hora` dia|tarde|noite|aurora; som ambiente
  sintetizado (amb-mar/vento/fundo em sons.py); (4) livro vira a página (3D) ao entrar; (5) palavra em destaque da `frase`
  com IMPACTO (cresce e assenta, outras apagam, anel + raios, tranco e som; `"impacto": false` desliga); (6) holofote do
  personagem virou luz (poça + cone); (7) corte de frente com `ruinas` soterradas e `caverna.forma: "corpo"` + `ev.gesso`
  (molde de Pompeia). Galeria: `projetos/teste-paisagens`. `estilo_doc planejar` já sugere paisagem.
  Ajustes do dono (2026-12-27, "ficou muito bom, pode usar nos próximos vídeos"): sombras das montanhas PARADAS (cada camada
  é desenhada uma vez e só desliza; nunca recalcular luz/sombra por quadro); globo -> mapa/paisagem com transição
  `mergulho` (automática); lápis do livro na mesa, ao lado do livro (nada flutuando por onde a página passa).
  DECISÃO DO DONO (2026-12-26, depois de ver os testes A e B): Impérios = versão A (documentário: globo, mapa, corte,
  grãos, gráfico, livro, régua) misturada com fotos reais; So Why Do We? = versão B (motion com personagem, usando só
  gráfico/livro/mapa do estilo A); Le Disciple e coreano: VARIAR entre A e B conforme o vídeo. Regra geral, em TODOS os
  canais: escolher pelo estilo do vídeo e pelo assunto (tema físico/lugar/dados -> A; ideia/comportamento/conceito -> B),
  sem fugir da identidade do canal. `python -m automacao.estilo_doc planejar <pasta> --canal X` ajuda a decidir.
  Motor de motion: usar `automacao/motion/` (palco.html + doc3d.js, `python -m automacao.motion.render|cenas`). O
  `motion/render.js` + `automacao/motion_html.py` + `modelos/nuvem/motion_cenas.py` (cena HTML avulsa; o arquivo antigo `automacao/motion.py` virou `motion_html.py` porque o pacote novo tinha o mesmo nome) é o caminho antigo/simples.

- **ORDEM DO DONO (2026-12-29), vale para QUALQUER sessão do Claude:** no PC dele, tudo que for criado, baixado ou instalado
  vai para o HD externo, drive `D:`, nunca para o disco interno (`C:`): programas, modelos de IA, vídeos, projetos, caches e
  temporários. Se o D: não estiver conectado, parar e avisar. `instalar.ps1` faz isso (Python e FFmpeg portáteis em
  `programas/`, navegador em `programas/navegadores`, caches em `modelos_ia/` e `temp/`; se a pasta estiver no C:, copia para
  `D:\automacao-youtube`); `config.py` se recusa a rodar a partir do C:. `limpar_c.bat` (rodado no D:) confere
  arquivo por arquivo e apaga do C: o que já está no D: (autorizado pelo dono). Todo script ou passo a passo novo para o Windows
  segue a mesma regra. A máquina da nuvem não é o PC dele: lá não se aplica.

## Tamanho dos roteiros
- Os vídeos têm 15 ou 30 minutos. Perguntar qual, se o pedido não disser.
- Velocidade real medida nas narrações dos canais (2026-11-19), que a voz Remy reproduz:
  - Impérios Caídos: ~946 caracteres/min. 15 min = ~14.000 caracteres; 30 min = ~28.000.
  - Le Disciple (+4% desde 2026-11-28): ~1.060 caracteres/min. 15 min = ~16.000 caracteres; 30 min = ~32.000.
  - Outros canais/vozes: ~735 caracteres/min (conta antiga) até medir a voz deles.
- Ao preencher o BLOCO DE ENTRADA do Prompt Mestre, usar esse total no campo de caracteres; nunca o padrão de 40.000.

## Canais
Antes de escrever roteiro, título, thumbnail ou descrição, identificar de qual canal é o pedido e seguir a seção dele.
Se o canal não for dito, perguntar. Campos "[preencher]": perguntar ao dono, nunca inventar.

### Le Disciple du Savoir (@LeDiscipleduSavoir, ID UCe06mEV939UUr0k6-vYs7Qg)
- Tema: filosofia e sabedoria antiga (estoicismo, desenvolvimento pessoal), narração personificada (sábio barbudo, ~50 anos).
- Idioma: francês. Voz: William Multilingual (`en-AU-WilliamMultilingualNeural`, falando francês) +4% (era +11%; o dono achou
  rápido em 2026-11-28 e aprovou +4%; não mexer mais no timbre: é a voz do personagem), tom -2Hz,
  eq leve, pela ferramenta: `rodar voz le-disciple <texto.txt>` (escolhida pelo dono em 2026-11-20, opção 4 da
  comparação com o áudio original do canal; antes era Remy +8%, que variava demais o tom). O original: F0 108 Hz,
  variação 16 Hz, centroide 1.117 Hz; a William com esses ajustes deu 106 Hz, 22 Hz e 1.109 Hz.
- Formato: roteiro em narração contínua, sem capítulos, listas ou títulos internos; 1 a 3 CTAs fluidas no meio do texto.
- Abertura fixa (jingle) em todo vídeo. CTA padrão: "Rejoignez la communauté des personnes qui pensent différemment".
- Entregáveis por vídeo: roteiro, título principal + 3 alternativas, miniatura, 25 prompts de imagens em ordem cronológica
  (alternando o Disciple da biblioteca e imagens conceituais), descrição com 6 hashtags, anúncio para a comunidade.
- Thumbs: DESDE 2026-12-23 (dono: "pode variar") o estilo é `thumb_forte` e pode variar: o Disciple em parte das opções e,
  nas outras, obra real do filósofo/tema (busto, retrato, gravura) ou objeto; nunca um rosto de IA que pareça outra pessoa.
  Regra anterior (2026-11-23): personagem SEMPRE o Disciple exato (prompt fixo em
  `biblioteca/disciple/personagem.md`, referência oficial `referencias/ref_8.png`). O gerador grátis daqui NÃO repete o
  rosto (testado: só com o prompt sai outro homem; partindo da foto, o rosto muda): a thumb usa uma imagem real dele
  (`referencias/`) e troca só o lado do texto (`thumb_impacto.disciple`, ver `biblioteca/disciple/LEIA.md`): palavra
  grande dourada, ornamento, autor em prateado. Poses novas: o dono gera no ChatGPT com o prompt fixo + referência
  anexada, SEM texto. Não usar ref_7 (outro homem).
  - Desde 2026-11-29 (pedido do dono): NÃO usar mais ref_1..8; usar as POSES NOVAS das grades que ele mandou
    (`referencias/poses/gradeN_MM.jpg`, 48 poses). São pequenas (414x310): `thumb_impacto.disciple_pose(...)`
    amplia 4x com IA (`automacao/ampliar.py`, Real-ESRGAN, BSD-3; cache em `modelos_ia/poses_4x/`), põe o
    personagem do lado oposto ao texto e funde com um fundo de biblioteca. Lista e exemplos:
    `modelos/nuvem/thumbs_poses.py`. Escolher a pose pela expressão que combina com o texto e variar entre vídeos.
    Desde 2026-12-09 (dono: "dá para ficar mais real"): `base_pose` usa a versão `_real` da pose (mistura com
    ampliação simples + rosto restaurado pelo GFPGAN 1.4 em `automacao/rosto.py`, modelos em `modelos_ia/rosto/`:
    gfpgan_1.4.onnx do HF facefusion/models-3.0.0 e yunet.onnx do opencv_zoo) + grão leve. Melhor ainda: pedir ao dono
    as poses originais em alta (a grade tem 414x310 por pose).
- Pauta (pedido do dono em 2026-11-22; 3-4/dia desde 2026-12-01): metade de filosofia, sociologia, cultura ou meditação
  (guiada) e metade de releitura/análise de um livro.
- Tamanho: vídeos de 15 ou 30 minutos (ver "Tamanho dos roteiros"). Meta: 1.000 inscritos; 3 a 4 vídeos por dia.

### Impérios Caídos (@imperioscaidosofficial, ID UCZpm9Q4UMAOhZQ0erHwrWug)
- Tema: ascensão e queda de impérios e civilizações, guerras, mistérios da história, documentários cinematográficos
  (nicho D do Prompt Mestre: documentário narrativo real, não inventar fatos, datas, números nem citações).
- Idioma: espanhol. Voz: Remy Multilingual (-9%) pela ferramenta: `rodar voz imperios <texto.txt>`
  (substitui o Clipchamp desde 2026-11-19; aprovada pelo dono). Música de fundo baixa no clima "tenso" (pedido do
  dono em 2026-11-20; até então era sem música); o vídeo da URSS ficou como está.
- Formato: Prompt Mestre completo (4 capítulos, 3 CTAs).
- Tamanho: vídeos de 15 ou 30 minutos (ver "Tamanho dos roteiros"). Meta: 1.000 inscritos; 3 a 4 vídeos por dia.
- Pauta (pedido do dono em 2026-11-22; 3-4/dia desde 2026-12-01): metade de tema antigo/atemporal (história, mito ou lenda
  antiga, o nosso planeta, um herói, o universo) e metade de tema ATUAL (ex.: guerra na Ucrânia, um grande ataque
  hacker). O atual não precisa ser do dia: começa explicando por que aquilo acontece, o que ocorreu até agora e por
  que continua; pode passar de 15 min se precisar. Fatos recentes: pesquisar na web na hora (WebSearch) e citar a
  data ("hasta noviembre de 2026"); nunca confiar só na memória do modelo, que tem data de corte.
- Temas já feitos: `temas_usados.md` E `temas_publicados.md` (lista pública dos vídeos dos dois canais). Antes de escolher
  tema, procurar nos DOIS (o `temas_usados.md` não tinha os vídeos antigos: em 2026-12-21/22 saíram 25 temas repetidos,
  ex.: Axum, olmecas, etruscos, Átila, Pyrrhon, Démocrite, Sartre). Atualizar `temas_publicados.md` com
  `yt-dlp --flat-playlist --print "%(id)s\t%(view_count)s\t%(duration)s\t%(title)s" https://www.youtube.com/@<canal>/videos`.
- O dono lê o roteiro antes da edição quando quiser: mandar o roteiro assim que ficar pronto.
- Toda descrição leva a seção "Fuentes" (pedido do dono em 2026-11-22): SÓ o título do artigo/obra e quem publica
  (ex.: "Tercera guerra púnica (Wikipedia)", "Al Jazeera / Reuters, «...» (17/11/2026)"), SEM link. Fica em
  `projetos/<pasta>/fontes.json` (copiar para o campo "fontes" do roteiro.json antes do `editar`). Antes, conferir
  que a fonte existe (com o User-Agent da ferramenta; nunca fingir ser navegador). Obras antigas pelo nome.
- Thumbs épicas: 7 estilos de fonte/cor em `ESTILOS_EPICOS` (imperial, fogo, gelo, sangue, bronze, manchete,
  classico); cada opção de um vídeo com um estilo diferente, escolhido pelo tema (pedido do dono: estavam parecidas).

### Fora da Missão (nome sugerido; @handle e ID: [preencher]; ainda não criado)
- Tema: gameplay do dono em vídeos de tutorial ou demonstração (explicar missão, mostrar o que dá para fazer ou o que existe no jogo).
  Jogo principal: GTA VI (lançamento 19/11/2026); depois, outros jogos. Idioma: português (Brasil). Público geral.
- Tipos de vídeo: missão (como passar, passo a passo), easter eggs e segredos, react (reação do narrador à
  própria gameplay e às descobertas). React a trailer ou vídeo de terceiros: só com pedido do dono, trechos curtos e
  comentário dominando (risco de Content ID); nunca reagir a vídeo de outro canal do YouTube.
  O nome não leva "GTA" (marca da Rockstar/Take-Two) para o canal poder mudar de jogo sem trocar de nome.
- Formato: o dono entrega a gameplay (vídeo) na pasta do projeto. Dois tipos: (1) narrado, com roteiro que descreve o que
  acontece na imagem; (2) curto, só com música de fundo e texto na tela, sem narração.
- Como "ver" o vídeo: nunca assumir o que acontece sem olhar. Extrair quadros com FFmpeg (1 a cada 2-3 s, mais denso nas trocas
  de cena), descrever cada trecho a partir dos quadros e só então escrever o roteiro; transcrever a fala do jogo com
  `automacao/transcrever.py`. Nomes de itens, missões e locais: conferir na tela ou perguntar ao dono, nunca inventar.
- Edição: cortes por trecho com FFmpeg, legenda palavra a palavra (`automacao/historia.py`) quando houver narração; música de
  fundo baixa (-18 dB) com licença livre, da pasta `musicas/` que o dono preenche (guardar o crédito para a descrição).
- Direitos: gameplay do próprio dono; checar a política de conteúdo do estúdio do jogo antes de monetizar.
- Entregáveis por vídeo: roteiro (se narrado), título principal + 3 alternativas, miniatura (quadro do jogo), descrição com
  créditos da música.
- Tamanho: vídeos longos (horizontais, 1920x1080) de 10 a 15 minutos; roteiro narrado ~7.300 a 11.000 caracteres.
- Curtos: de 30 a 60 s, verticais (1080x1920), tirados da mesma gameplay (o melhor momento, texto grande na tela).
  Servem para YouTube Shorts, Instagram Reels e TikTok sem mudar o arquivo. Música: só faixas cuja licença
  permita usar fora do YouTube (a Biblioteca de Áudio do YouTube pode não valer no Instagram/TikTok); nos dois,
  dá para usar a música do próprio app em vez da nossa.
- Meta: 1.000 inscritos; 1 a 2 vídeos longos por dia, mais os curtos à parte.
- Identidade: mascote ORIGINAL (arquétipo de líder durão, sarcástico e calmo; opções em `canal_jogos/`, comando
  `jogo mascote`). Nunca usar personagem de outra obra (ex.: Yami de Black Clover) nem imitar a voz de dublador ou
  pessoa real: voz grave genérica do Clipchamp.
- Cortes de live (`automacao/live.py`, `rodar live info|baixar|momentos`): só lives do dono. Twitch e Kick
  funcionam na nuvem (yt-dlp; baixa só o trecho com `--de/--ate`; live no ar: `--minutos N`); YouTube só no
  Windows (bot check aqui). `momentos` mede o áudio, ranqueia os trechos mais animados, transcreve só eles e
  gera `momentos.md` + quadros; depois os escolhidos vão para `roteiro_jogo.json` e `jogo curtos`/`montar`.
- Ferramenta: `automacao/jogos.py` (`.\rodar.bat jogo preparar|gravar|montar|curtos|thumb <projeto>`, ver LEIA-ME).
  Para escrever o `roteiro_jogo.json`: rodar `preparar`, ABRIR as imagens de `folhas/` e ler `mapa.md`; cada trecho
  usa só o que aparece nos quadros daquele intervalo. Abertura de retenção e 3 CTAs curtos (regra geral) também valem.

### Urso Popô (@UrsoPopô, ID [preencher])
- Tema: canal infantil (pré-escola): músicas e lições curtas (cores, números, formas, animais, partes do corpo,
  rotina). Personagem fixo: o Urso Popô, ficha e referências em `biblioteca/urso-popo/` (nunca mudar a cor nem a cara).
- Idioma: português (Brasil). Vídeos de ~2 a 3 min (referência do dono: "Aprendendo com o Popô", 2 min 41 s).
- Formato: letra/roteiro em trechos de ~8 s (um clipe por trecho), rima simples e refrão repetido; legenda com a
  letra na tela. Marcar "Feito para crianças" no YouTube. Cada vídeo precisa ensinar algo de verdade (o YouTube
  rebaixa conteúdo infantil de IA repetitivo).
- Como o dono fazia (2026-11-28): animação no Google Flow (Veo) e música no Suno, ambos no plano GRÁTIS. Suno grátis
  NÃO pode ser monetizado (ajuda oficial do Suno; assinar depois não libera as antigas): refazer as músicas antes da
  monetização. Flow grátis: 50 créditos/dia, ~5 clipes de 8 s; uso comercial do grátis sem regra oficial clara.
  Proposta em discussão: música no ACE-Step (aberto, uso comercial, no Windows) e animação misturada (clipes do
  Flow nos momentos-chave + cenas animadas daqui com o Popô).
- Entregáveis por vídeo: letra/roteiro, prompts do Flow por trecho (com a descrição fixa), edição, thumb no estilo
  das do canal (urso grande de um lado, título colorido com contorno branco do outro), título + 3 alternativas, descrição.
- Meta: 1.000 inscritos.

### 밤의 철학자 — canal coreano de filosofia (nome provisório; @handle e ID: [preencher]; ainda não criado)
- Pedido do dono (2026-12-10): canal em coreano, filosofia para adultos (30-50 anos), com DUAS ou mais vozes e
  "harmonia entre música e voz" como no vídeo de referência (teaser da Riot T1 x JDG, Worlds 2023: narrador +
  depoimentos, frases curtas, respiros só de música, música presente em arco, cortes rápidos no clímax).
  Plano completo (nomes, descrição, cores, série e ordem de postagem): `canal_coreano/PLANO.md`.
- Idioma: coreano. Vozes (`config.VOZES_CANAIS["coreano"]`): narrador InJoon -8%; `[청취자]` ouvinte SunHi (perguntas
  curtas); `[철학자]` Hyunsu (citações). `[쉼 N]` = N s só de música. Velocidade: ~230 sílabas/min (15 min ≈ 3.100
  sílabas + ~40 s de respiros).
- Formato: 5 partes (## 1..5) com abertura por METÁFORA da cultura coreana (달항아리, 일월오봉도, 산수화...), 3 a 5
  perguntas da ouvinte, 4 a 6 citações, 3 revelações, 3 CTAs naturais, pequena meditação no fim. Sem personagem
  visual (o dono preferiu as duas vozes); thumbs com retrato real do filósofo ou o objeto da metáfora.
- Ferramenta: `modelos/nuvem/prep_ko.py <pasta> <titulo> <secoes|...> [grade] [paleta] [climas]` → `rodar voz coreano
  para_gravar.txt` → `modelos/nuvem/alinhar_blocos.py <pasta>` (SEM Whisper, ~10 s) → plano visual → `editar`.
  Música: `config.MISTURA_CANAIS["coreano"]` (presente, ducking leve, arco, -15 LUFS) e `climas_musica` por partes
  (oriente, piano, ascensao, noite). Legenda: `"legenda": "intro_fim"` (+ `"legenda": true` nas cenas de termos).
  Cor: `"grade"` (noite_azul, jade, ouro_outono, carmim, branco_luto, tinta, teal_laranja) pelo 오방색.
  Animações em pintura a tinta coreana: paletas `tinta_noite|tinta_jade|tinta_ouro|tinta_carmim|tinta_branco`.
  Thumbs: `canal_coreano/thumb_ko.py` (Black Han Sans, selo vermelho 낙관, cor por vídeo). Identidade:
  `canal_coreano/identidade.py` (selo, perfil com o 달항아리, banner com biombo coreano).
- Acervos prontos (não depender de Commons/Openverse no dia): `projetos/coreano-acervo-arte` (arte coreana, chinesa,
  japonesa), `coreano-acervo-filosofos`, `coreano-acervo-videos` (108 vídeos Coverr); usar com
  `museus usar <pasta> '{...}' --de=projetos/coreano-acervo-arte` e `videos_arquivo usar ... --de=...`.
- Revisão por nativo recomendada nos primeiros vídeos e nos títulos (o dono não lê coreano).
- Meta: 1.000 inscritos; 1 vídeo longo por dia + 2 Shorts.

### So Why Do We? — canal de psicologia em inglês (@SoWhyDoWeChannel, garantido pelo dono em 2026-12-23; ID: [preencher])
- Escolha do dono (2026-12-22): canal NOVO 100% em motion graphics (`automacao/motion/`, o estilo aprovado no
  protótipo), sem imagens reais (não depende do Wikimedia). Tema: psicologia e comportamento humano (por que
  procrastinamos, vieses do cérebro, hábitos, emoções, memória, experimentos famosos). Público geral adulto.
- Diferencial: "o que a ciência realmente diz". Nicho C do Prompt Mestre: não inventar estudos, números nem citações;
  dizer quando um estudo famoso não se confirmou (teste do marshmallow, experimento da prisão de Stanford, "power
  posing", esgotamento do ego). Descrição com seção "Sources" (autor, ano, revista ou livro; sem link), como no Impérios.
- Idioma: inglês. Vozes (escolha do dono em 2026-12-22, amostras M1 e F1 de `canal_psicologia/amostras_voz_2/`; desde 2026-12-23 UMA por vídeo, ver abaixo):
  narrador Brian Multilingual -6%, tom -3Hz (tranquilo, de conversa); `[Ava]` no início do parágrafo = Ava Multilingual
  -8%, tom -4Hz (suave, calma), que faz as perguntas do espectador (curtas, 1 a cada ~1-2 min) e às vezes uma reação.
  `rodar voz psicologia <texto.txt>`. O dono citou Jake Johnson e Liv Tyler só como clima: nunca imitar voz real.
  Velocidade: ~950 caracteres/min (amostra; medir na 1a narração).
  Nome: favorito do dono (2026-12-22) "So Why Do We?" (ele conferiu: só 1 canal parecido, sem vídeos de peso); a
  pergunta pode virar bordão da Ava. Ele ainda quer ver outras opções antes de fechar; as da linha da Yggdrasil
  (neurônio = árvore; corvos de Odin Huginn e Muninn = Pensamento e Memória, as duas vozes): Two Ravens, Thought
  and Memory, Neurdrasil, Yggmind, Rootmind, Mimir's Well. Os nomes óbvios com "Mind" já existem no YouTube.
- Formato: Prompt Mestre (abertura de retenção, re-gancho a cada 60-90 s, 3 CTAs; revelação no último terço).
  Paletas pelo tom e pelo ambiente de cada cena; personagens genéricos originais (nunca pessoa real; cientistas reais
  só pelo nome na tela ou em foto de domínio público na moldura).
- Tamanho: 15 min (~14.000 caracteres) ou mais quando o tema pedir. Meta: 1.000 inscritos. Ritmo (dono, 2026-12-23):
  1 vídeo a cada 1 ou 2 dias, QUALIDADE antes de quantidade: caprichar nas animações e na edição, sem pressa.
- Revisão do dono no 1o vídeo (2026-12-23), vale para todos: (1) personagem NUNCA repete a mesma animação: cada
  `cena_personagem` leva um `"acao"` diferente (chegar, explicar, bandeja, esquecer, digitar, pensar, sair, deitado),
  e varia roupa/óculos/barba (`roupa`, `oculos`, `barba: false`); (2) frase falada surge na tela NO TEMPO da fala
  (`pergunta` e `frase` revelam palavra por palavra pelo Whisper; nessas cenas a legenda de baixo some); (3) Ava
  menos robótica e mais baixa que o Brian (papel com `"eq": "suave", "ganho": -3`, -3%); (4) mais movimento: câmera
  viva em toda cena e a entrada da cena já acontece durante a fusão (sem instante de fundo vazio).
- UMA voz por vídeo (dono, 2026-12-23, depois de ouvir o dueto): uns vídeos com o Brian (`rodar voz psicologia`), outros
  com a Ava (`rodar voz psicologia-ava`: Ava -3%, eq suave); alternar. As perguntas do espectador viram perguntas do
  próprio narrador (cena `pergunta`, rótulo "so why?"), seguidas de `[pausa 0.6]` (a cena segura a tela no silêncio).
  Logo depois do gancho (~50 s): APRESENTAÇÃO do apresentador + nome do canal (modelo `apresentacao`, personagens
  originais em `APRESENTADORES`: brian, ava): "Hi, I'm Brian, and this is So Why Do We? The channel where we take the
  strange things your own mind does, and ask what the science really says. If that sounds like your kind of question,
  subscribe, and let's find out." Vinheta da Ava pronta: `projetos/psico-intro-ava`.
- RITMO (dono, 2026-12-23: "muito rápido, o nome do professor apareceu e já sumiu"): pausa entre parágrafos 0,4 s (era 0,75 até 2026-12-25)
  (`"pausa"` em VOZES_CANAIS), cena >= 5 s (exceto frase que só mostra a própria fala), texto/nome/balão aparece no
  1o segundo e meio e fica na tela; `[pausa 0.6]` depois de títulos de parte e perguntas. Conferir com
  `modelos/nuvem/duracoes_motion.py projetos/<pasta>` antes do render (lista cenas curtas e eventos tardios).
- Entregáveis por vídeo: vídeo, título + 3 alternativos, 3 thumbs, descrição com Sources, 2 Shorts.
- Como fazer (1o vídeo, Zeigarnik, 2026-12-23, `projetos/psico-zeigarnik`): `texto_voz.txt` (com `[Ava]`) → `rodar voz
  psicologia texto_voz.txt` → `roteiro.txt` = o mesmo SEM os marcadores (a legenda usa) → Whisper (`transcrever ... en`,
  ~3,5 min para 15 min) → `storyboard.json` (`"paleta": "psicologia"`, `"fonte": "Mont"`; ~110 cenas para 15 min) →
  `motion.render --amostras`, conferir as folhas → render (~13 quadros/s: 15 min ≈ 35 min). Toda pergunta da Ava vira
  cena `pergunta` (assinatura do canal). Paleta por parte: passado = reflexao, virada = misterio, ciência = aprendizado,
  solução = esperanca/calma, noite/sono = noite. Modelos novos: cerebro, pergunta, ano, tarefas, barras, estudo
  (ficha do estudo: credibilidade), abas, meta (meta-análise), icones, frase; cena_personagem com `"cenario"` (cafe,
  quarto, escritorio, nenhum) e `"roupa"`. Thumbs e identidade: `canal_psicologia/desenhar.py thumbs|identidade <pasta>`
  (mesmas peças do motion). Textos do canal: `canal_psicologia/descricao_canal.md`.
- Melhorias aplicadas no 2o vídeo (procrastinação, Ava, 2026-12-24, `projetos/psico-procrastinacao`; pesquisa em
  `canal_psicologia/PESQUISA_FERRAMENTAS.md`, guia de ofício do HyperFrames, Apache 2.0):
  (1) SEM Whisper: `rodar voz` grava `narracao_usuario_palavras.json` com o tempo exato de cada palavra (WordBoundary do
  Edge TTS, deriva corrigida); o render usa esse arquivo quando não há `palavras.json`. (2) Efeitos sonoros
  (`automacao/motion/sons.py`, `sons/sfx/`, Pixabay, uso comercial): whoosh nas transições com movimento, pop quando
  ícone/balão/número/pergunta pousa, riser + impacto UMA vez na cena `"climax": true` (a revelação). (3) Transições com
  causa (`escolher_transicoes` em render.py, ou `"trans"` na cena): fusao, whip, zoom (títulos), iris (perguntas), dip,
  corte; mundo diferente (paleta) nunca é fusão. Câmera: SUBSTITUÍDO em 2026-12-25 (ver abaixo: câmera viva); aproximação de propósito com
  `"ev": {"zoom": "trecho"}`. Palavra falada entra com desfoque (sem deslizar). Grão de filme vivo. (4) Personagem com
  expressão (sorriso, triste, surpresa, preocupado, ergue): automática pela ação ou `"expr"`/`"expr2"` + `ev.expr`.
  (5) Marcador à mão na `frase`: `"marcador": "sublinhar"|"circulo"|"marca"|"riscar"` sobre o `destaque`.
  Modelos novos: `nuvem` (tarefa com nuvem de humor ruim; ev.fugir, ev.conta), `futuro` (você agora x você no futuro;
  ev.estranho, ev.perto). Render ficou ~7 quadros/s (15 min ≈ 1 h). Thumbs do vídeo:
  `canal_psicologia/desenhar.py thumbs-procrastinacao <pasta>` (criar uma função por vídeo).
- 2026-12-25: efeitos do SFX Kit (Wyzowl, CC0, 320 sons em `sons/kit/`, dados de sincronia e nível em `sons.json`,
  catálogo em `catalogo.md`): `sons.py` usa o ponto de sincronia de cada som (o pico cai no quadro certo) e sons por
  modelo (contador e "pouso" no `ano`, notas que sobem nos `icones`/`lista`, barras, página no `estudo`, caneta no
  `marcador`, teclado no `digitar`, brilho no nome do canal). Na cena: `"sfx": [{"som": "<id do kit>", "ev"|"t"}]`.
  Regras de ofício para as próximas animações (iart-ai/motion-skills, MIT): `canal_psicologia/OFICIO_MOTION.md`.
  Voz Chatterbox (opcional, em teste; ambiente separado `/home/user/venv_chatterbox` na nuvem, ~4 s de CPU por 1 s de
  fala, ou no Windows com a placa: `modelos/voz/CHATTERBOX_WINDOWS.md`; amostras em `entregas/amostras-voz-chatterbox`).
  NUNCA instalar chatterbox-tts no Python principal (rebaixa o torch e quebra a ferramenta).
- 2026-12-25 (dono: "imagens muito paradas, pouco movimento e ritmo estranho"): engenharia reversa da referência com a skill
  `reverse-engineer-video` (instalada em `.claude/skills/`), relatório em `canal_psicologia/ANALISE_REFERENCIA.md`.
  Referência: câmera andando 63% do tempo, 9% de imagem toda parada, ~5 cortes secos/min, 17 silêncios; o nosso: 18%,
  27%, só fusões, 110 silêncios. Motor mudou: CÂMERA VIVA em toda cena (aproximação/afastamento contínuo até 12% +
  deriva, alternando), REENQUADRAMENTO automático em cenas >= 9 s (corte para plano 10% mais fechado a cada ~6 s;
  `"reenquadrar": false`/`"camera": false` na cena), fundo com manchas de luz que derivam, frase com as palavras futuras
  apagadas (tela nunca vazia), CORTE SECO como transição padrão, pausa 0,4 s. Medir qualquer vídeo:
  `modelos/nuvem/camera_video.py <mp4>` (meta: câmera >= 55%, imagem parada <= 10%, nenhum trecho parado > 5 s) e
  `python3 .claude/skills/reverse-engineer-video/scripts/pulse.py <mp4> <saida>`. No storyboard: título de parte <= 4 s,
  elementos que continuam se mexendo depois de entrar, cenários cheios, legenda em pedaços de 2-5 palavras.
- 2026-12-25 (dono: zoom mais rápido, personagem que acelera/freia devagar, recua antes de saltar e continua se mexendo
  depois de parar, luz melhor, sons de passo/entrada/saída; e "analise canais de animação"): análise do Kurzgesagt e do
  TED-Ed (só material com licença no Internet Archive; YouTube e Vimeo bloqueiam daqui) em
  `canal_psicologia/ANALISE_CANAIS_ANIMACAO.md`. Motor: zoom ~3%/s, reenquadra a cada ~4 s (aberto/fechado/deslocado);
  personagem com ritmo próprio por cena, caminhada inout com passada presa ao chão, inclinação na aceleração, peso que
  assenta e braços/cabeça que continuam balançando, gestos com antecipação (EAS.antecipa), ação `pular` (ev.pula);
  luz: halo atrás do personagem, sombra de contato, feixes que balançam; sons da TELA (palco grava `SONS`, render
  mistura): passos sintetizados, entrada/saída da borda, salto/aterrissagem. Do Kurzgesagt: `"cita"` na cena (fonte no
  canto; usar em toda cena com estudo), `"holofote": true` na cena_personagem, transição `circulo`, modelo `roleta`,
  órbita no título, explosão em toda cena `"climax"`, primeiro plano com folhas (`"primeiro_plano": false` desliga).
  NUNCA usar `filter: blur()`/mix-blend ou filtro SVG animado por quadro (render 2,3x mais lento): usar gradientes.
- 2026-12-29 (dono, prévia do vídeo 4: "tom mais dark", "fala dela meio acelerada", "personagens fazem os mesmos movimentos
  toda vez que entram"): Ava -10% e pausa 0,55 s (`psicologia-ava`); paletas escuras `sombra`, `sombra_azul|roxa|ambar|
  vermelha|aurora|verde` (usar nos temas mais pesados; o vídeo 4 usa todas). Personagem: esqueleto com JOELHO e COTOVELO
  (passo de perfil sem pernas em X), ENTRADAS variadas por cena (andar, lado, cair do alto com pouso amassado, surgir com
  mola, espiar da borda; `"entrada"` na cena força uma), GESTOS no ritmo da fala (palavras fortes da narração, >= 1,7 s
  entre eles: abrir as mãos, apontar, mão no peito, queixo, contar, encolher os ombros, cintura, cruzar os braços; nunca
  o mesmo seguido; `"gestos": false` desliga), troca de peso quando parado e cabelo longo com mola. Ideias tiradas de
  kumi0708/2d-cutout-animation-lab (MIT: mistura de poses, mola angular). Pedido para DEPOIS: testes de animação em
  estilo HQ (quadros de quadrinho com movimento) e mais cartunesco.

- ARTE DESENHADA (2026-12-29; dono: "animações meio meh", "thumbs uma pior que a outra", "tá se prendendo a este estilo"):
  o limite era o boneco geométrico, não o movimento. Agora: `automacao/arte_ia.py` = FLUX.2 klein 4B local (Apache 2.0, sem
  chave; na nuvem `/home/user/venv_flux2`, modelo em `modelos_ia/flux2-klein` baixado do HF black-forest-labs/FLUX.2-klein-4B,
  ~15 GB; ~100 s por desenho, ~130 s com referência a 0,5, ~230 s com a referência inteira). Fluxo: 1 desenho-ficha do
  personagem -> cenas com `refs: [ficha]` -> 2a pose com `refs: [a própria cena], ref_escala: 1`. NUNCA rodar dois ao mesmo
  tempo (9 GB cada). Conferir SEMPRE os braços (veio com 3 em "encolhe os ombros": pedir "exactly two arms" e dizer o que
  sai da pose antiga) e a roupa (repetir a jaqueta no prompt). Motor: `automacao/motion/arte.js`, modelos `hq` (página de
  quadrinhos, câmera de quadro em quadro, balão, onomatopeia) e `desenho` (cartoon em tela cheia); exemplos em
  `modelos/nuvem/planos/storyboard_teste_hq.json` e `_cartoon.json`. Thumbs: `canal_psicologia/thumb_hq.py`. Personagens
  sempre originais (estilo de HQ, nunca personagem de editora). 
  DECISÃO DO DONO (2026-12-30; referência: edit de HQ com clarão aos 0:09): HQ é o estilo dos vídeos longos do canal, SEMPRE com o
  mesmo traço (realista, cor pintada sobre a tinta, meia face na sombra, luz laranja/dourada x verde-azulado; prompt-base em
  `projetos/teste-hq/lote_p*.json`: "prestige modern American superhero comic ... not a cartoon, no halftone dots"); muda só o
  clima de cor pelo tema. HQ na história e na emoção, motor atual (paletas `sombra*`) nos dados e estudos. SHORTS: variar entre
  HQ e cartoon. Perfil, banner e thumbs também em HQ. REFAZER os vídeos 1, 2 e 3 em HQ (dono, 2026-12-30;
  nenhum está público): mesmo roteiro e narração, cenas de personagem viram HQ, dados em paleta escura, thumbs novas; ordem: prévia
  do 4, perfil/banner, vídeo 4, depois 1, 2, 3. O vídeo 2 (Ava a -3%) é regravado com a Ava atual (-10%), porque o dono achou a de -3% acelerada. Luz no motor: `fx` (amb, luz, sombra que atravessa, faisca, raios, brasa, vento), `ventos` e `estouro` (clarão), ver o
  topo de `arte.js`; exemplo `modelos/nuvem/planos/storyboard_teste_mistura.json`.

- HQ, RECEITA (dono, 2026-12-30, depois das prévias): manter os efeitos do estilo antigo (transições, legendas, objetos que surgem) adaptados
  à HQ; cena desenhada com personagem SÓ onde antes entraria o boneco; cena longa demais cansa (nada de 13 s na mesma imagem: trocar
  ou acrescentar algo a cada ~3-6 s); legenda SEMPRE; música sempre audível (`"musica_presente": true`, `"volume_musica": 0.42`).
  ELENCO VARIADO: personagens diferentes entre as histórias, ou os mesmos com outra roupa; dentro da mesma história o personagem é
  idêntico em todas as aparições (gerar as poses com `refs` da ficha e conferir cabelo, tom de pele e roupa).
  Modelos: `hq_frase`, `hq_ficha`, `hq_dado` (arte.js); `hq_globo`, `hq_mar`, `hq_objetos`, `hq_ano`, `hq_barras`, `hq_pergunta`, `hq_trilha`
  (quadrinho.js); `hq_mesa` (mesa.js: fundo-assinatura vivo + quadros que se acumulam + personagem recortado por cima da borda + energia;
  temas padrao, medo, frio, roxo, calmo). Transições `"trans"`: fatia, tinta, reticula, relampago, mosaico. Recortes: gerar em fundo branco e
  `modelos/nuvem/mesa_hq.py recorte`. Exemplos: `modelos/nuvem/planos/storyboard_teste_hq30.json` e `storyboard_teste_hq_mesa.json`.
  Conferir na folha: base do corpo cortado fora da tela, rosto coberto por letra ou por outro personagem, metade da tela vazia > 2 s.
  Análise da referência: fim de `referencias_canais/NOTAS.md`. Vídeo de referência = só técnica, nunca personagem, logo ou arte.

- HQ em TODOS os vídeos (dono, 2026-12-30, "vamos refazer todos os vídeos, ficou bem melhor"): estilo `hq_mesa` aprovado; efeitos um pouco mais
  baixos (`"ganho_sfx": -5`) e música bem presente. Ordem: 4, 1, 2, 3, um por mensagem. Roteiros visuais em `modelos/nuvem/planos/sb_psico_*.py`
  (atalhos em `hq_base.py`), desenhos em `lote_psico_*.py`, sempre com elenco próprio por vídeo.
  MÚSICA: `"trilha": [{"faixa": "psico/Cipher", "ate": "<fala>"}, ...]` troca de faixa por parte (`automacao/motion/trilha.py`), com volume acertado
  pelo que se ouve ACIMA de 300 Hz (a faixa antiga era só grave e sumia no celular). Faixas em `musicas/psico/` (Kevin MacLeod, CC BY 4.0,
  baixadas do Internet Archive).
  PERSONAGEM VIVO: recortes e cenas respiram, mexem a cabeça e piscam sozinhos (`automacao/motion/vida.py` acha os olhos; coisas levam `obj: true`).
  FALA LONGA: golpe de câmera automático quando passa de 6 s sem novidade. Conferir antes: `modelos/nuvem/conferir_ev.py projetos/<pasta>`.
  RENDER: `python -m automacao.motion.render <pasta> --partes 3` (por cena, com cache: continua de onde parou, refaz só o que mudou).
  CONFERÊNCIA (2026-12-31, vídeo 4 entregue): no máximo 3 navegadores e nada pesado junto (sobrecarga perde o WebGL e a cena sai SEM desenho; o render
  detecta e refaz); depois do render `modelos/nuvem/conferir_render.py projetos/<pasta> [k/n]` compara cada cena e lista letra na borda (diferença > 50 =
  refazer com `--refazer n,n`). Letras ficam sozinhas na área segura; balão quebra linha. Volume final -15 LUFS e trilha emendada são automáticos.
  Antes do render: `--amostras` e olhar TODAS as cenas (letra sobre rosto, época errada, idade diferente da do estudo, objeto estranho no fundo).
  Nenhuma cena > ~7 s sem novidade: dividir (`conferir_ev.py`). No prompt nunca escrever "face is blank" (sai sem olhos).
  Recorte: `objeto` só para coisa escura de traço fechado; papel, branco ou claro = `recorte`. Whisper inventa palavras em silêncio (corrigir `palavras.json`).
  Shorts HQ: `shorts_motion.py <pasta> '[{"n":1,"de":..,"ate":..,"gancho":"..","rodape":"..","hq":1}]'`; cartoon = mini projeto (`projetos/psico-zeigarnik-ct`).
  GERADOR LENTO: depois de um reinício a nuvem pode vir sem AMX/BF16 (`grep amx_bf16 /proc/cpuinfo`); `arte_ia.py` percebe e usa int8 próprio
  (mesma qualidade, ~3-5 min por desenho em vez de ~1,5). Já testados e descartados: int8 padrão do PyTorch (vira mancha) e stable-diffusion.cpp.

- HQ, lições dos vídeos 1-3 (2026-12-31): os `sb_psico_*.py` põem imagem PROVISÓRIA (tesoura/sala) onde o desenho ainda não existe: rodar de novo
  depois dos desenhos e antes das amostras ("imagens que faltam: []"). Silêncios > 1 s: `modelos/nuvem/encurtar_silencios.py` (depois refazer
  storyboard e tempos dos capítulos). Objeto no prompt: assunto primeiro, estilo depois. Mudança de pose com mãos na cabeça sai com 4 braços na edição
  por referência: descrever o personagem todo de novo, `ref_escala` 0.4. Recorte com sombra de chão: apagar a sombra no desenho antes. Letra grande no
  topo cobre rosto quando ele está desse lado: descer para y 660-720. `hq_barras` com cabeçalho longo: `"altura": 350`. Short em cartoon: também
  `"hq":1` (legenda grande). Thumb: deslocar o desenho para a direita (borda esquerda espelhada) quando o rosto encosta no texto. Empacotar uma vez só.
  `hq_barras`: 4-5 barras agora cabem (antes de 2026-12-31 a 1a e a última saíam da tela); 1a barra logo no começo da cena. Olhar também os
  quadros do MEIO de cenas com vários eventos, tirados do mp4 final (a amostra do começo não mostra barra cortada).

- HQ, fundos e letras (dono, 2026-12-31, depois dos 4 vídeos: "nos próximos altere o fundo, repetiu o do cérebro", "algumas frases tremem
  muito depois de aparecer"): `hq_mesa` tem 10 fundos vivos (`"fundo"`: raios, espiral, tinta, reticula, velocidade, labirinto, janelas, relevo,
  cacos, teia) e aceita um DESENHO de cenário (`fundo='quarto.png'`, tingido pelo tema). Cada vídeo leva 5-6 cenários vazios próprios
  (`cenarios=[...]` no `salvar` do hq_base) e o `salvar` faz o rodízio sem repetir perto. A colagem do cérebro não é mais usada. Letras dão UM
  balanço ao pousar e ficam firmes: nunca pôr tremor contínuo em texto. `seg='exato'` segura uma palavra solta entre pausas (teste com quem assiste).
  Verificar números de estudo na fonte ANTES do roteiro. Nuvem sem AMX: 45 desenhos = várias horas (textos ~47 s cada, mais o desenho).

- HQ, lições do vídeo 5 (2027-01-01): algarismos 1 e 7 vêm de `fontes/Quadrinho-Um.ttf` (`modelos/nuvem/fonte_um.py`; na Bangers "70%" era lido "10%").
  PISCADA: pálpebra nova na cor da pele; antes do render `modelos/nuvem/conferir_piscada.py projetos/<pasta> folha.jpg` e corrigir `<imagem>_vida.json`
  (bicho, perfil, óculos, susto: `"olhos": []`). Número do gráfico precisa do evento ~1,5 s antes do fim da cena. Letra longe do rosto: y ~700.
  `encurtar_silencios.py` aceita `[teto]` (pausas maiores são de propósito). Objeto branco recortado perde o branco: conferir o `_rec.png`.
  Conferir o mp4 FINAL com 2 quadros por cena (45% e 88%), e os shorts também.

- HQ, lições do vídeo 6 (2027-01-02, efeito espectador, Ava): nos prompts dizer DE ONDE sai a fumaça (grade na parede, "no cigarettes"), a roupa de
  TODA a multidão (senão sai sem roupa), "feet on the floor" em cena de janela e "exactly two people" em abraço. Papel branco de objeto: pintar
  de creme antes de recortar. Grade de janelas (linhas retas) com `par=.004`, senão entorta. Letra a y ~700 ou ao lado do rosto.
  Tempo de leitura: `_tempo_de_leitura` (render.py) adianta a última letra da cena até 0,75 s para ela não sumir logo depois de pousar.
  Tema com vítima real (Kitty Genovese): só silhuetas sem rosto e tom respeitoso.

### Modelo para canal novo
```
### <Nome> (<@handle>, ID <UC...>)
- Tema:
- Idioma / Voz:
- Formato dos roteiros (capítulos, CTAs):
- Entregáveis por vídeo:
- Tamanho dos roteiros / Meta de inscritos:
```

## Como a ferramenta funciona (técnico)
- Roda em dois lugares: no Windows do dono (`.\rodar.bat`, placa RTX 3050, chaves no `.env`) e no Claude Code na
  nuvem (Linux, sem placa, `./rodar.sh`; repositório github.com/AllFreDD19/automacao-youtube). Código no GitHub;
  vídeos, áudios e projetos ficam fora dele (`.gitignore`). Na nuvem:
  - Sessão nova: rodar `bash instalar_nuvem.sh` antes de tudo (ffmpeg, fontes e pacotes Python).
  - Sem `.env`: a chave da NVIDIA é uma credencial do ambiente (o proxy injeta), mas o FLUX responde 401
    "Unauthorized access" aqui (testado de novo em 2026-11-20 com a chave atualizada) enquanto o `testar_chaves.py`
    dá OK no Windows com a mesma conta: FLUX só no Windows; não insistir nem pedir a chave de novo. Imagens de IA aqui: Pollinations (`image.pollinations.ai`, grátis, sem chave;
    põe marca d'água no canto inferior direito: recortar). Pixabay e YouTube API usam a chave na URL: só no Windows.
  - Roteiros: escritos pelo Claude direto (Nemotron fica para o Windows).
  - Whisper no processador (`automacao/transcrever.py` escolhe sozinho), ~1,5x o tempo do áudio.
  - Fontes: Anton (`fontes/`, parecida com a Impact) e Liberation Sans no lugar da Arial; `config.py` escolhe.
  - Edge TTS funciona pelo proxy (`config.PROXY`).
  - Arquivos do dono (gameplay, narração do Clipchamp) chegam pelo chat em `/root/.claude/uploads/...`: copiar para
    `projetos/<nome>/gameplay/` e `projetos/<nome>/narracao_usuario.mp3`. Entregar com SendUserFile.
- Narração: Kokoro local (inglês, voz am_michael); Piper local para espanhol (es_ES-davefx-medium), alemão
  (de_DE-thorsten_emotional-medium#neutral) e francês (fr_FR-tom-medium), modelos em `vozes_piper/` (baixados pelo
  instalar.ps1); Edge TTS para os demais idiomas. Canais: `rodar voz <canal> <texto.txt>` gera o áudio inteiro
  com a voz de `config.VOZES_CANAIS` (parágrafos = blocos com pausa de 0,45 s), saída `narracao_usuario.mp3`.
  edge-tts 7.3.1 (a 7.2.8 recebe 403). Nomes próprios lidos errado: campo "pronuncia_piper" do roteiro.json.
- Visuais: Wikimedia (foto exata, campo `busca_wiki`), Pixabay, Pexels, NASA, Openverse e Unsplash concorrem; o CLIP
  (`automacao/relevancia.py`) dá nota a cada candidato e escolhe o melhor. Créditos vão sozinhos para a descrição
  (não apagar ao publicar: a licença exige).
  - Wikimedia: só responde com contato no User-Agent (`config.USER_AGENT`, link do repositório, aprovado pelo dono);
    sem contato a nuvem levava 429 o tempo todo. No máximo 3 pedidos ao mesmo tempo; respeitar o Retry-After.
    Nunca trocar de User-Agent para fugir do limite.
  - Flickr pelo Openverse (`source=flickr`) achou boas fotos históricas quando o Wikimedia faltou.
  - Vídeos de banco: Pexels (chave pelo cabeçalho; na nuvem é credencial do ambiente, rodar com
    `PEXELS_API_KEY=proxy-injected`; em 2026-11-20 ainda dava "Invalid API key": o valor salvo precisa ser só a
    chave, sem "Bearer"). Vídeos do Commons (cinejornais, arquivo; busca automática nas cenas "stock"): só as
    versões convertidas (720p etc.), o original dá 429; na nuvem o upload.wikimedia.org ainda pede ~2 min entre
    arquivos de vídeo (lento, mas a ferramenta espera). Filmes históricos em domínio público: Internet Archive,
    só das coleções `universal_newsreels` e `prelinger` (nas outras a licença declarada costuma estar errada).
  - ffmpeg lendo endereço da internet na nuvem: passar `-http_proxy config.PROXY` (ele não lê HTTPS_PROXY).
  - Fotos REAIS de atualidades (pedido do dono em 2026-11-29: "mais imagens reais"): `python -m automacao.fotos_reais
    acervo <pasta> "Category:2026 Iran war" "nasa:Strait of Hormuz" "termo" --max=50` monta `acervo/` + folhas
    numeradas (`acervo_folha_N.jpg`); depois `usar <pasta> '{"cena": nº}'` grava `cena_XXX_r.jpg` e o crédito. Para
    fato recente a CATEGORIA do Commons é a melhor fonte (fotos do governo dos EUA em domínio público, agências
    iranianas/russas/ucranianas em CC BY, fotógrafos); o Flickr pelo Openverse (DoD, DVIDSHUB, President of Ukraine)
    tem índice parado em ~2023-24: contexto, não o fato do mês. Bloqueados aqui: DVIDS e Flickr API (chave na URL),
    defense.gov, navy.mil, centcom.mil, president.gov.ua (403), tasnim/mehr/kremlin (sem conexão). Na nuvem o
    upload.wikimedia.org manda uma rajada e depois 600 s de espera: rodar o acervo em segundo plano logo depois do
    roteiro, em paralelo à narração e às animações. Pedir 1280 px (não 1920) ajuda: a de 1920 não gerada leva 429.
  - Reserva quando o Wikimedia cai (pedido do dono em 2026-11-28): `python -m automacao.museus <pasta> '{"cena": "busca"}'
    saida.json`, que tenta Cleveland Museum of Art e Met (CC0), Wellcome Collection (domínio público/CC BY) e Library of
    Congress ("No known restrictions"), todos sem chave. Bons para pinturas, esculturas, gravuras e objetos antigos;
    fracos para foto atual de lugar. Para isso, no Windows: Pixabay e Unsplash (chaves no `.env`). Vídeos de reserva
    sem chave: Internet Archive (`universal_newsreels`, `prelinger`) e NASA. Smithsonian Open Access precisa de chave
    grátis do api.data.gov (não configurada).
- Estilo dos documentários (aprovado em 2026-11-20, referência: canal "O Mundo e Tudo ao Redor"), Impérios e Le
  Disciple: misturado. Fotos e vídeos reais na maior parte; cenas animadas (`automacao/animacao.py`: ilustração
  plana por IA + câmera lenta + partículas) nas cenas abstratas, de ideia, metáfora ou sem foto boa. Tela cheia 16:9
  (1920x1080, SEM faixas pretas: pedido do dono em 2026-11-28) e texto no canto inferior esquerdo, acima da legenda.
  No roteiro.json: `"canal": "imperios"|"le-disciple"`, cena animada `"visual": "animacao"` + `"prompt_animacao"`
  (inglês) + `"efeito"` (neve, estrelas, poeira, brasas, chuva, nenhum), e `"texto_tela": ["linha pequena",
  "PALAVRA-CHAVE"]` em ~1 cena a cada 1-2 min (datas, nomes, números marcantes). Pessoa real nunca em animação.
  - Animações: estilo SEMPRE o mesmo (pedido do dono): silhueta recortada em papel, plana, contra fundo com
    brilho (prefixo e sufixo fixos em `animacao.py`); nos prompts, descrever a cena como silhuetas contra a luz,
    sem pedir outro estilo. Muda só a paleta, uma por vídeo (`"paleta_animacao"`), escolhida pela psicologia das
    cores conforme o tom do roteiro: investigacao (vermelho escuro e preto: crime, segredo, conspiração),
    reflexao (âmbar/ocre neutro: livros, análise, filosofia; padrão do Le Disciple), aprendizado (azul),
    natureza (verde: temas agradáveis, calma), misterio (índigo/roxo), melancolia (azul-acinzentado: perda, fim de
    era), epico (dourado e preto: impérios, poder, guerra; padrão do Impérios). Um mapa de cores aplicado por cima
    deixa todas as cenas no mesmo tom, mesmo quando a IA varia.
- Imagens (dono, 2026-12-02): imagens REAIS deixam o vídeo mais original. Se as fontes travarem, PAUSAR a produção
  daquele vídeo até conseguir as imagens (não completar tudo com animação). Animações continuam, de propósito: quando o
  narrador explica ou mostra uma ideia, e entre imagens reais para dar movimento. Vídeo real: falta fonte grátis aqui
  (2026-12-05: o Pexels pausou a emissão de chaves e NÃO há chave do Pexels salva no ambiente, só a da NVIDIA;
  Pixabay só no Windows). VÍDEO REAL SEM CHAVE (2026-12-05): `python -m automacao.videos_arquivo acervo <pasta>
  "loc:termo" "ia:termo" "nasa:termo" --max=4` (filmes da Biblioteca do Congresso, Internet Archive Prelinger/
  Universal Newsreels e NASA) monta `videos_folha_N.jpg` com 3 quadros por filme e a minutagem; depois `usar <pasta>
  '{"cena": [n, segundo_inicial]}'` corta só o trecho direto da internet (~4 s por cena) em `cena_XXX_v.mp4`.
  Serve para século XX (guerras, cidades, política) e espaço; nada da Antiguidade. A busca da Biblioteca do Congresso
  também traz palestras modernas e o Internet Archive pode trazer cenas fortes (feridos): olhar a folha.
  Shorts, folha_todas, aplicar_plano e fotos_soltas já tratam as cenas `_v.mp4`.
  2026-12-05: o dono salvou em Network secrets Unsplash (host api.unsplash.com, valor "Client-ID <Access Key>") e
  Coverr (salvo por engano como api.coverr.com; a API é api.coverr.co, valor "Bearer <chave>"; pedi para corrigir).
  COVERR FUNCIONA (testado no mesmo dia, depois de o dono corrigir o host): `videos_arquivo acervo <pasta>
  "coverr:desert" "coverr:candle"` (busca exige TODAS as palavras: usar 1 palavra por termo; pula os vídeos gerados por
  IA e os verticais). O Unsplash seguiu em 401 ("access token is invalid") mesmo depois de o dono refazer o segredo duas vezes
  (o proxy pega mudanças na hora: o Coverr passou a funcionar sem sessão nova). Suspeita: a tela de Network secrets
  só aceita prefixos como Bearer e o Unsplash exige "Client-ID". Se o teste no navegador do dono
  (api.unsplash.com/photos/random?client_id=CHAVE) der certo, deixar o Unsplash só no Windows e não insistir.
  Para referência, os testes eram
  `curl -H "Authorization: Client-ID proxy-injected" https://api.unsplash.com/search/photos?query=desert` e
  `curl -H "Authorization: Bearer proxy-injected" "https://api.coverr.co/videos?query=desert"`; se 200, ligar o
  Unsplash no `fotos_reais acervo` (termo "unsplash:...") e o Coverr no `videos_arquivo` ("coverr:...", vídeos de
  paisagem/drone, licença Coverr grátis para uso comercial; guardar o crédito).
  Fontes que pedem cadastro grátis do dono (chave em Network secrets, nunca no chat): Unsplash (dono já tem chave no
  .env; cabeçalho Authorization com prefixo Client-ID, salvar direto nas configurações), api.data.gov (Smithsonian +
  Arquivo Nacional dos EUA, com filmes de guerra em domínio público), Europeana, Coverr (vídeos de banco). Ainda a
  confirmar com o dono: movimento 3D nas fotos reais com a IA de profundidade (em 2026-11-28 ele pediu fotos paradas); Internet Archive/NASA só servem para século XX/espaço.
  Fontes de reserva sem chave em `automacao/museus.py` (desde 2026-12-02 também Art Institute of Chicago, que exige o
  cabeçalho AIC-User-Agent, e SMK da Dinamarca); preferir o modo `museus acervo` (folha com vários candidatos) ao 1o
  resultado. Testados e sem uso: Europeana (chave), Getty/NGA/Yale (sem API simples); Rijksmuseum integrado em 2026-12-05
  (Linked Art, imagem IIIF em micr.io; entra no `museus acervo`).
- Música de fundo (`automacao/musica.py`, `rodar musica baixar`): pasta `musicas/<clima>/` (tenso, melancolico,
  sereno, misterio), faixas de Kevin MacLeod (CC BY 4.0, vale fora do YouTube), normalizadas; volume baixo e ainda
  abaixado sob a voz. Clima: `"tom_musica"` no roteiro.json, senão o do canal (`config.MUSICA_CANAIS`);
  `"nenhuma"` desliga. Créditos entram na descrição sozinhos. Climas montados pelo nome das faixas, sem ouvir:
  o dono pode trocar.
- Ritmo: uma frase por cena (~8 s); fala > 9 s ganha segundo visual na metade. Meta de 50% das cenas em vídeo
  (é meta: imagem certa vale mais que vídeo sem relação).
- Legenda: usa o tempo real de cada palavra (o `alinhar` grava `tempos` em cada cena); sem isso, divide por igual.
- Movimento nas animações (pedido do dono em 2026-11-28: "animações mesmo, não imagens paradas"; SÓ nas cenas
  animadas, fotos ficam como estão): `automacao/paralaxe.py` (IA local de profundidade, Depth Anything V2 ONNX, baixa
  sozinha para `modelos_ia/`): câmera 3D (perto anda mais que o fundo), vento ondulando as silhuetas, névoa passando
  no fundo e luz pulsando, mais as partículas. ~5 s de processamento por 7 s de cena. Sem onnx/opencv volta ao zoom.
- Motion graphics por código (2026-12-22, referência do dono: vídeo "O Universo é Mental"; APROVADO pelo dono no mesmo dia:
  "ficou muito bom"): `automacao/motion/` (`palco.html` = modelos de cena HTML/SVG; Chromium grava quadro a quadro).
  Onde usar: Le Disciple BASTANTE (vídeos inteiros ou quase); nos outros canais, em TODO lugar onde antes entraria a
  animação antiga (`animacao.py`), misturado com as imagens reais. Modelos: cabeca, titulo, cena_personagem, moldura (foto
  REAL em moldura dourada), portas, recusa, comparacao, lista, encerramento (criar novos conforme os temas pedirem).
  - Cores (dono): psicologia das cores pelo TOM do vídeo e pelo AMBIENTE da cena: deserto quente, debaixo d'água escuro,
    noite escuro, dia claro. Paletas em `PALETAS` (palco.html): tons noite_dourada (padrão Le Disciple), reflexao,
    aprendizado, misterio, melancolia, investigacao, epico (padrão Impérios), esperanca, calma; ambientes noite, dia
    (fundo claro), deserto, mar, fundo_do_mar, floresta, fogo, gelo, espaco, templo; coreano. Uma por vídeo e troca na
    cena quando o ambiente muda. NÃO copiar as cores do canal de referência.
  - Vídeo todo em motion: pasta com `narracao_usuario.mp3` + `palavras.json` (transcrever) + `roteiro.txt` (legenda e
    marcadores usam o texto do roteiro com o tempo do Whisper, que erra palavras) + `storyboard.json` (cenas com
    `ate`/`ev` = trechos da fala, `paleta` no topo e por cena). `python -m automacao.motion.render <pasta> --amostras`
    para conferir, depois sem a opção (`motion.mp4`, com música baixa). Protótipo aprovado: `projetos/proto-motion`.
  - Dentro do vídeo normal: cena com `"visual": "motion", "motion": {"modelo", "params", "ev", "paleta"}` no
    roteiro.json; depois do alinhar e antes do editar: `python -m automacao.motion.cenas <pasta>` (grava
    `visuais/cena_XXX_m.mp4`, 3 janelas ao mesmo tempo: ~28 s de cena em ~33 s; refaz só o que mudou).
  - Canal NOVO 100% nesse estilo: So Why Do We? (psicologia em inglês, ver a seção do canal).
- Edição: transições por xfade (fusão entre cenas; zoom/flash na virada de seção), só na imagem: o áudio fica intacto.
- Thumbnail: padrão desde 2026-11-20 é o estilo "impacto" (`automacao/thumb_impacto.py`, referências do dono:
  MrBeast e GameplayRJ): um foco gigante recortado (rembg) com contorno claro e brilho, fundo do tema saturado e
  desfocado com vinheta, 1 a 3 palavras enormes com contorno preto que NÃO repetem o título, amarelo/branco/azul
  (sem o vermelho/branco do YouTube), legível na prévia de celular (`*_celular.png`). Sempre 3 conceitos
  diferentes para o Testar e comparar do YouTube: `rosto` (personagem GENÉRICO expressivo, nunca pessoa real),
  `objeto` (símbolo do tema) e `antes_depois`. Conceitos em `projetos/<pasta>/conceitos_thumb.json`. O estilo
  antigo "cinema" (`thumb_ia.py`) continua disponível.
  - Impérios Caídos (referência do dono em 2026-11-21, thumb do próprio canal youtu.be/LbIO0YgQ3jQ): estilo
    `epico` em `thumb_impacto.py`: cenário de cinema na thumb inteira + personagem GENÉRICO gerado à parte,
    recortado e posto grande do lado oposto ao texto (luz de contorno suave, sem contorno de adesivo), gradação
    azul-petróleo/laranja; texto em Cinzel Black (`fontes/`, OFL): 1a linha dourada metálica com reticências
    ("MIL AÑOS..."), 1-2 linhas prateadas, ornamento dourado. Frases curtas = letras grandes. Fazer 3-4 opções.
    O gerador grátis erra roupa e época (marinheiro de uniforme moderno, chapéu de fantasia): conferir cada uma
    e descrever o personagem com época, roupa e expressão.
- Vídeo de HISTÓRIA com a voz gravada pelo dono: fundo contínuo de paisagens de drone + legenda palavra a palavra
  (`python -m automacao.historia projetos\<pasta> campo castelo floresta montanha`; antes, uma vez:
  `python -m automacao.paisagens restaurar` para baixar os clipes). Documentário com a voz do dono:
  `modelos/doc_voz.py`.
- Modelos de roteiro escrito à mão e de revisão: `modelos/` (montar_video_lista, trocar_visuais, visuais,
  reaproveitar, mini_folha, wiki_acervo, para_gravar).

## Lições (o que sempre revisar antes de entregar)
- O Nemotron inventa fatos, números e anedotas: ler `roteiro.md` antes de narrar; em vídeos com dados, escrever o
  roteiro à mão com fatos verificados.
- Conferir `folha_cenas.jpg`: notas do CLIP abaixo de 0,22 saem em vermelho. No máximo 2 rodadas de troca; o que
  sobrar, reaproveitar um visual bom do próprio vídeo (sempre depois da última busca).
- Máquina/lugar específico com poucas fotos livres: baixar as fotos reais antes e pôr direto nas cenas que falam dele.
- Thumbnails com logo de marca real + palavra negativa podem soar como acusação à marca; nunca usar pessoa real em
  imagem fabricada.
- Nunca usar trechos de vídeos de outros canais do YouTube (Content ID, strikes e "conteúdo reutilizado").
- Vídeo de Roma (2026-11-20): a busca pelo nome trouxe fotos modernas com o mesmo nome (papa atual em "Pope Leo",
  políticos em "Zeno", balsa chamada "Adrianople", cartaz do filme "Attila" com atores reais, vídeo aéreo de
  prédios). Sempre abrir a folha e trocar: pessoa real -> foto real boa do próprio vídeo; resto -> animação.
- Na nuvem o Wikimedia libera cerca de 1 download por minuto: 135 cenas levaram ~2 h e 30 falharam. Planejar
  mais animações (~40%) e reaproveitar fotos boas em vez de insistir; a 2a rodada quase não rendeu.
- Dois vídeos de uma vez (2026-11-21, Astecas e Cartago): nunca rodar duas buscas de fotos ao mesmo tempo (passa de
  3 pedidos simultâneos ao Wikimedia). Fluxo que funcionou: roteiro e narração dos dois; animações de ambos em
  paralelo (Pollinations não é Wikimedia); fotos de um vídeo por vez, só ~25-30 cenas-chave por vídeo (o resto
  animação); thumbs no AI Horde em paralelo. Cerca de 5 h para os dois. Conferir sempre a folha (vieram foto de
  foguete, satélite, jornal e cocar de índio norte-americano num guerreiro tlaxcalteca na thumb).
- Le Disciple (2026-11-22, meditação estoica e Frankl): o Whisper pulou os primeiros ~26 s da narração (cena 1 ficou com
  28 s e as seguintes quase sem áudio): conferir a duração das 3 primeiras cenas depois do `alinhar`. Animações de troca
  não podem se chamar `cena_XXX_b.jpg` (é o nome do segundo visual das falas longas). O Wikimedia de novo trouxe
  Wernher von Braun para "busto"/"Türkheim" e uma estação meteorológica: abrir sempre a folha, inclusive os segundos visuais.
- Pacote (pedido do dono em 2026-12-01): entregar cada vídeo como UM arquivo `.zip` (vídeo, `<título>.txt` com título,
  alternativos e descrição, 3 thumbs, roteiro e, no Le Disciple, entregaveis.md): `python3 modelos/nuvem/pacote.py
  projetos/<pasta>` e mandar só o zip. SHORTS (dono, 2026-12-01): 2 por vídeo, verticais 30-60 s, do próprio
  vídeo: lista no meta.json (`"shorts": [{de, ate, gancho, titulo, descricao}]`), `modelos/nuvem/fazer_shorts.py
  <pasta>` (usa `automacao/shorts.py`: imagem 4:3 no centro, fundo desfocado, legenda 3 palavras, gancho e chamada
  para o vídeo completo) ANTES do pacote. Funciona também em vídeos antigos (usa áudio e imagens guardados).
  SHORTS AVULSOS (dono, 2026-12-11): os shorts NÃO precisam ser trecho do vídeo. Le Disciple e canal coreano: um
  personagem (filósofo, figura histórica) ou uma reflexão do dia; Impérios: um fato curioso que caiba em 30-60 s.
  Como fazer: mini projeto (`projetos/short-<canal>-<tema>/`) com roteiro de ~6-8 cenas (FR ~550-1.000 caracteres,
  ES ~500-900, KO ~120-220 sílabas), `voz <canal>`, alinhar, visuais e `editar` normais; depois `fazer_shorts.py`
  com o trecho inteiro (de=1, ate=última cena) para virar vertical. Gancho na 1a frase, fato verificado, final
  chamando para o canal (não para "o vídeo completo"). Pode misturar: 1 trecho do vídeo + 1 avulso.
  Pendente do dono: chave `sk_` do Pollinations (enter.pollinations.ai) em
  Network secrets (host gen.pollinations.ai, Authorization Bearer); lembrete agendado para 2026-12-02.
- ENTREGA VÍDEO A VÍDEO (dono, 2026-12-23): UMA mensagem por vídeo (SendUserFile) com vídeo, shorts, título/descrição e
  thumbs, legenda "NN/total · Canal · Título"; todos os arquivos com o mesmo prefixo do tema (`pacote.py --soltos` já faz).
  Nunca juntar vários vídeos numa mensagem (ficou difícil associar os arquivos baixados).
- LIMITE DE ENVIO (2026-12-23): o SendUserFile recusou 672 MiB (limite 500) e depois 456 MiB (limite 400): o `pacote.py`
  recomprime sozinho para 380 MiB (2 passadas, 1080p). Recomprimir SEMPRE do mp4 original do projeto, não de uma cópia já
  recomprimida. Vídeo de 44 min fica ~1,1 Mbps (aceitável para cenas paradas/animadas).
- MÁQUINA (2026-12-23): reiniciou 3 vezes num dia mesmo com a sessão trabalhando; usar `uptime` a cada checagem e relançar a fila.
- ENTREGA SEM ZIP (dono, 2026-12-02: "mande uma pasta normal sem ser zip"): `python3 modelos/nuvem/pacote.py --soltos
  projetos/<pasta>` copia para `entregas/<pasta>/` (vídeo com nome ASCII, titulo_e_descricao.txt, thumb_1..3, roteiro,
  entregaveis.md, short_N.mp4/.txt) e manda os arquivos soltos com SendUserFile. Não apagar o mp4 de `entregas/` antes
  de o dono confirmar que recebeu (em 2026-12-01 os 8 vídeos tiveram de ser renderizados de novo).
- Zips (2026-12-02): o dono não conseguia extrair ("acesso negado") os zips com nomes acentuados/apóstrofos e pastas
  cortadas terminando em espaço: `pacote.py` agora usa nomes só ASCII (`simples()`). Se ainda falhar: salvar em
  Downloads, Propriedades > Desbloquear, Extrair tudo; ou entregar os arquivos soltos, sem zip.
- Entrega (pedido do dono em 2026-11-27): o `editar` renomeia o vídeo para o título (`<título>.mp4`) e grava `<título>.txt` com
  título, 3 alternativos (`titulos_alternativos` no roteiro.json) e a descrição completa. Le Disciple: o Disciple NÃO entra nas
  cenas do vídeo, só nas thumbs (pedido do dono em 2026-11-28).
- 4 vídeos de uma vez (2026-11-27): o Wikimedia passou a responder 429 com espera de 600 s: ~1 foto a cada 20 min, e a
  busca automática caiu em fotos da NASA e erradas (von Braun, coletiva da NASA, MLK, Atacama, um gato no lugar de Pascal).
  Revisar TODA a folha; trocar por animação sem pessoa quando o retrato não chegar, sem esperar horas.
- 2026-11-28: o Wikimedia ficou o dia todo em 429 (0 fotos em horas). Alternativas que funcionaram: `automacao/museus.py`
  (Cleveland Museum of Art e Met, CC0, sem chave: pinturas, esculturas, objetos antigos) e cenas realistas sem pessoas no
  AI Horde quando o Pollinations erra o objeto (desenhava a jarra de Diógenes como garrafa moderna). Biografia de pessoa
  real (Diógenes, Pizarro, Buda): animações só com objetos, lugares e multidões anônimas; a pessoa só em obra de arte antiga.
- 4 vídeos de uma vez (2026-11-28, Mongóis, Irã, Solidão, Marco Aurélio): a API do Commons responde 429 com Retry-After de
  ~20-40 s (respeitar e repetir) e o download da imagem pede 600 s: ~1 foto a cada 20 min. Limitar a ~3-6 fotos-chave por
  vídeo (retratos de época, mapas) e o resto animação. A busca por palavra nos museus (`museus.py`) erra retratos de
  pessoas (para "Seneca bust" veio outro homem): só usar para obras/objetos e conferir cada uma; retrato de pessoa pelo
  nome exato do arquivo no Commons. Pollinations ainda desenha arranha-céus em "cidades antigas" e carros modernos:
  pedir "mud brick walls and domes", "medieval", e revisar a folha.
- Maratona (2026-11-29, Epicuro, Egito, Profeta, Venezuela): 
  - Pollinations grátis: 1 imagem a cada 45 s por IP (402 FREE_LIMIT) e entrega o modelo "sana" mesmo pedindo flux.
    Nunca rodar vários so_imagens: usar `python -m automacao.fila_animacoes <pastas...>` (Pollinations no ritmo + AI
    Horde em lotes de 8, ~5 min por lote; ~130 imagens/h no total) e depois `registrar.py` em cada pasta.
  - Prompt de animação: ASSUNTO PRIMEIRO e estilo curto depois (`animacao.texto_prompt`). Com o prefixo longo na
    frente, o Horde devolvia fundo vazio/óculos escuros e o Pollinations formas abstratas.
  - Fotos reais: Egito rendeu 54 de 149 cenas reais (museus CC0 de Cleveland + Flickr/Openverse de Abu Simbel, Karnak,
    Philae, Giza + NASA). Venezuela: 20 (Chávez, enterro 2013, protestos, migrantes, USS Iwo Jima). Para lugares e
    objetos, `fotos_reais acervo "flickr:<lugar>"` acerta muito; museus acertam objetos, erram pessoas.
  - Thumbs do Impérios podem usar FOTO REAL de fundo (`t.epico(..., imagem=Image.open(foto))`): ficaram fortes.
    Cortar marca d'água do fotógrafo antes.
  - Scripts do pipeline ficam em `modelos/nuvem/` (o scratchpad foi apagado uma vez com a reinicialização); planos
    visuais em `modelos/nuvem/planos/`.
  - Narração refeita depois de mudar o roteiro reaproveitava blocos velhos pelo número (Angkor perdeu 2 parágrafos):
    agora o bloco leva hash do texto. Depois de toda narração: `modelos/nuvem/conferir_narracao.py <pasta>`.
  - Memória (15 GB): Whisper + edição (4 ffmpeg) + outro modelo de IA juntos = processo morto. Uma transcrição por
    vez; nada pesado durante o `editar`.
  - Laço de espera `while pgrep -f 'texto'` casa com o próprio bash que contém o texto e nunca sai: usar o PID.
  - Animar só DEPOIS de aplicar as fotos reais (senão gera imagem para cena que vira foto). Filas extras do AI Horde
    (`--sem-pollinations`) rodam juntas, mas 4 ao mesmo tempo deixam cada lote bem mais lento (~10 min).
  - Terceira fonte de animação: gerador LOCAL na CPU (`fila_animacoes --local`: DreamShaper 8 + LCM, licença
    OpenRAIL com uso comercial; ~27 s por imagem, ~5 GB de memória). Só quando não há Whisper nem `editar` rodando.
  - O Pollinations às vezes devolve, com status 200, a imagem de aviso "NSFW content detected" no lugar da cena:
    a fila agora detecta e refaz; nas pastas antigas rodar `modelos/nuvem/conferir_avisos.py <pastas> --apagar`.
  - Pollinations desenha galeões europeus mesmo pedindo junco chinês (Angkor): navio asiático antigo = foto real.
  - Nietzsche perdeu 5 fotos reais do roteiro (plano reaplicado depois do `usar`): antes de editar, rodar
    `modelos/nuvem/fotos_soltas.py <pasta>` (lista fotos baixadas que o roteiro não usa).
  - Openverse com 429 aparecia como "0 fotos" (Nuuk, Persepolis): agora espera o Retry-After e repete. A cota
    anônima é DIÁRIA (acabou 2 vezes em 2026-11-29, depois de ~60 termos): com Retry-After de horas a ferramenta desiste
    na hora. Gastar a cota nos termos de lugar/objeto mais importantes (`--max=3` a 5) e o resto com museus/Commons.
  - A máquina da nuvem reinicia quando a sessão fica parada esperando o dono e mata tudo que roda em segundo plano
    (aconteceu 2 vezes em 2026-11-29). Ao voltar: `uptime`; se reiniciou, relançar edições e filas. Um mp4 gravado
    pela metade (sem "moov atom") era reaproveitado e quebrava a edição: agora `edicao._valido` confere antes.
- Escala (mais de 4 vídeos/dia, pedido do dono em 2026-11-29): gargalos medidos e soluções em
  `modelos/nuvem/ESCALA.md`. Depois de um reinício da máquina: `python3 modelos/nuvem/retomar.py [--rodar]`;
  depois de entregar: `retomar.py --entregue projetos/<pasta>` e apagar `cenas/`, mp4 e `visuais/*_vivo_*.mp4`.
- Urso Popô: nem Pollinations nem AI Horde repetem o personagem (saiu outro bicho): poses novas só pelo Flow/ChatGPT
  com a ficha fixa e a referência anexada.
- Lote de 8 (2026-12-01, Mali, Myanmar, Otomano, Troia, Sócrates, Camus, Candide, Walden; ~9 h no total, 2 reinícios
  da máquina): o gerador local (`--local`) junto com o `editar` deixou a máquina com carga 16 e a edição 3x mais lenta:
  usar o local só antes da primeira edição. Commons com 429 deu 0 fotos o dia todo; o Openverse acabou cedo: Flickr
  do Openverse primeiro, logo depois dos roteiros. A fila de animações às vezes pula cenas que falharam: depois de
  `registrar`, preencher as que faltam com COPIAR de cenas boas. Pollinations/Horde seguem pondo pagodes, arranha-céus,
  caracteres chineses e chapéus de caubói em cenas antigas/africanas: revisar todas as folhas (num vídeo do Myanmar,
  pagode é certo). Shorts antigos: `fazer_shorts.py` funciona com áudio e visuais guardados (30 shorts em ~20 min).
- 2026-12-21: no Windows a ferramenta travava o Claude e os outros programas (Whisper e gerador local em TODOS os
  núcleos, 4 ffmpeg de uma vez, prioridade normal). `config.py` agora, só no Windows: prioridade "abaixo do normal"
  (os ffmpeg herdam), `NUCLEOS_LIVRES` (padrão 2) e `CENAS_EM_PARALELO` (padrão 2) no `.env`. Usar `config.NUCLEOS`
  em todo código novo que abra threads (Whisper, torch, onnxruntime via `config.opcoes_onnx`).
- 2026-12-20: container novo veio SEM `musicas/` e 4 vídeos (Petra, El Salvador, Banquet, Confúcio) saíram sem trilha
  (o `editar` só avisa "sem músicas em musicas/tenso"). Sessão nova: `ls musicas/*/` antes de editar. O incompetech.com
  derruba a conexão daqui (ws_closed_mid_exchange): `modelos/nuvem/musica_arquivo.py` baixa faixas de Kevin MacLeod
  (CC BY 4.0) dos álbuns dele no Internet Archive em segundos (tenso e sereno; o Commons também tem, mas 600 s/arquivo). Vídeo já entregue sem música: `modelos/nuvem/por_musica.py
  entregas/<pasta> <canal>` mistura a trilha sem re-renderizar a imagem e põe os créditos na descrição.
- 2026-12-20: `commons_paciente` descartava em silêncio arquivos com menos de 700 px de largura (os recortes "(cropped)" de
  retratos, ex.: Burhan, Hemedti, "Kierkegaard.jpg") como se fossem "sem licença livre": horas esperando foto que nunca vinha.
  Agora ele lista os que ficaram "fora"; escolher a versão grande do arquivo ou rodar com `COMMONS_MIN_LARGURA=600`.
  Museus: o SMK (Dinamarca) e o Met derrubam a conexão e atrasam cada termo; `MUSEUS_SEM=smk,met python -m automacao.museus acervo ...`.
- Lote de 16 (2026-12-21): Pollinations em 402 e AI Horde morto o dia todo: só o gerador local anima. Ele faz ~2-3
  imagens/min sozinho, mas cai para ~0,3/min com `editar` + Whisper + thumbs juntos (4 núcleos). Para render: copiar
  as cenas repetidas (louros dos CTAs, lamparinas) de vídeo já pronto da mesma paleta (recolorir para outra paleta),
  pôr mais obras de museu (M) e fotos do Commons, e revisar a grade de cada vídeo (navios-galeão, arranha-céus, igreja
  com torre e luminária moderna em cena romana; soldado moderno em cena de 1965). De madrugada o Commons entregou
  rápido (Orwell, Arendt, Kafka, Assad, Maidan, Atlas catalão em minutos). Thumb: nunca pôr pessoa real anônima
  (combatente) sob texto acusatório; trocar por retrato da figura pública certa. Rodar a fila SEMPRE com
  `--sem-pollinations` enquanto ele der 402: senão o trabalhador do Pollinations pega cenas, falha 4 vezes e desiste,
  e elas ficam sem imagem (Pitágoras perdeu 10). Duas filas `--local` ao mesmo tempo + `editar` = processo morto por falta
  de memória (2026-12-21, a fila de La Fontaine morreu em silêncio): uma fila local por vez, com as pastas em sequência. Gerador local de imagem sem nada para copiar (norias de Hama)
  desenhou pontes: short com objeto específico só com foto real.
- Análise dos canais (2026-12-22, lista pública; decisões aprovadas pelo dono no mesmo dia):
  - TÍTULOS com mistério/promessa ("El hombre que…", "…y nadie sabe por qué", reticências): mediana 108 views no Impérios
    contra 33 dos outros; o formato "Tema: subtítulo" dos lotes recentes caiu para mediana 18. Usar esse estilo nos dois canais.
  - DURAÇÃO no Impérios: vídeos de 25-30 min (mediana 104) contra 33 dos menores: voltar ao tamanho longo (~24-28 mil
    caracteres). Le Disciple: duração não pesa; SÉRIES numeradas ("Histoire de la Philosophie Épisode N", média 414) são o
    melhor formato: continuar a série e criar uma no Impérios. Meditações guiadas rendem pouco (mediana 40).
  - "Vous/votre" no título não ajuda no Le Disciple (51 contra 63).
  - Canal errado: "David Hume : Pourquoi Vos Émotions…" (youtu.be/7LHr7iM1mHY) e "Carol Dweck : Pourquoi « Tu Es Doué »…"
    (youtu.be/e3uSbjkZIyg) estão no Impérios (já existem no Le Disciple). Conferir o canal antes de cada upload.
- ANIMAÇÕES (2026-12-22, aprovado pelo dono): o gerador local agora roda com CFG 2,0 + prompt negativo (`animacao.NEGATIVO_*`,
  `ANIM_CFG=1` volta ao antigo; ~50% mais lento) e cada plano pode ter `EPOCA = "antiga"|"medieval"|"moderna"|"seculo20"`
  (vai para o roteiro.json e escolhe palavras de época e o negativo). Depois da fila: `modelos/nuvem/checar_anacronismos.py
  projetos/<pasta> [--permitir=minarete,galeao] [--grade=x.jpg]` (CLIP) aponta arranha-céus, galeões, torres góticas,
  minaretes, pagodes, samurais, anime, celular etc. É uma triagem: a grade ainda precisa ser vista. Teste com a mesma
  semente: só trocar palavras do prompt NÃO resolve (o SD 1.5 sempre desenha galeão de 3-4 mastros e pagode para "cidade
  antiga"); navio/cidade antigos específicos = foto real ou obra de museu.
- THUMBS NOVAS (2026-12-23, dono: "estão muito parecidas"): estilo `automacao/thumb_forte.py` (comparação com os canais
  grandes: texto ENORME em Anton, 2-4 palavras, amarelo/branco com contorno grosso; sujeito grande recortado com luz de
  contorno; fundo da cena tingido pela paleta da mensagem; 3 layouts lado/baixo/centro). Exemplo: `modelos/nuvem/
  thumbs_forte_teste.py`. Recorte SÓ com o modelo leve (isnet, via thumb_impacto.recortar): o padrão do rembg novo
  (bria, 1 GB) matou a fila por falta de memória. Le Disciple: variar (dono aprovou em 2026-12-23): o Disciple em parte
  das opções + obra real do filósofo nas outras. Postagem: `modelos/nuvem/PLANO_POSTAGEM.md`.
- MOTION (2026-12-22): cenas de motion graphics sem IA em `automacao/motion.py` (HTML renderizado quadro a quadro,
  ~2 s por 1 s de vídeo; frase, arcos, quadro com obra real, réguas, cartões, capítulo, legenda). O vídeo que o dono mandou
  ("O universo é mental") é só referência de que dá para fazer: NÃO copiar. Cores SEMPRE pela mensagem/tipo do vídeo,
  com as mesmas 7 paletas das animações (`motion.TEMAS`). Ver `modelos/nuvem/NOVOS_FORMATOS.md`.
- 2026-12-02 (Babilônia, Montaigne): `museus acervo` rendeu muito (Babilônia: 62 obras, Montaigne: 79; AIC e SMK
  acrescentaram gravuras e pinturas antigas). O Commons liberou só 3 fotos em ~4 h, mesmo com `commons_paciente.py`
  (rodízio entre arquivos, miniatura de 960 px): arquivos vindos do Flickr ("(2689...)" no nome) ficaram em 429 sem fim.
  Pausar o vídeo à espera das fotos vale até onde já há imagens reais suficientes; as cenas que esperavam foto
  receberam imagens reais já baixadas do próprio vídeo. O AI Horde também devolve aviso como imagem ("This prompt
  generated NSFW at a SFW worker"): olhar a folha, o `conferir_avisos.py` só pega o aviso do Pollinations.

