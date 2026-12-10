# Canal coreano de filosofia — plano (2026-12-10)

Pedido do dono: canal novo em coreano, com duas (ou mais) vozes, "harmonia" entre música e voz como no vídeo de
referência (teaser da Riot "Legends Never Die", T1 x JDG, Worlds 2023), legenda só na abertura, no encerramento e
em termos pouco conhecidos, psicologia das cores nas thumbs e na ambientação, e o máximo de cultura asiática.

## 1. Nome (opções)
| Nome | Tradução | Por quê |
|---|---|---|
| **밤의 철학자** (recomendado) | O Filósofo da Noite | Conversa calma antes de dormir; combina com as duas vozes e com a paleta noturna (흑·청) |
| 생각의 정원 | O Jardim do Pensamento | Lembra os jardins de pintura coreana; mais luminoso |
| 고요한 서재 | A Biblioteca Silenciosa | Elegante, ligado a livros (séries de leitura) |
| 철학 한 잔 | Uma Xícara de Filosofia | Leve, evoca o chá; bom para Shorts |
| 달빛 인문학 | Humanidades ao Luar | 인문학 é a palavra que o público busca |

@handle sugerido: @밤의철학자 (ou @NightPhilosopherKR se o YouTube recusar hangul no handle).

## 2. Descrição do canal
**Coreano**
> 잠들기 전, 한 철학자의 이야기를 들려드립니다.
> 쇼펜하우어, 니체, 마르쿠스 아우렐리우스, 노자와 장자까지.
> 동서양의 오래된 지혜로 오늘의 고민에 답합니다.
> 지친 하루 끝에, 조용히 생각을 쉬어 가는 곳. 밤의 철학자입니다.
> 새 영상: 매일 밤 9시

**Tradução**: Antes de dormir, contamos a história de um filósofo. De Schopenhauer, Nietzsche e Marco Aurélio a
Lao Tsé e Zhuangzi. A sabedoria antiga do Oriente e do Ocidente responde às dúvidas de hoje. No fim de um dia
cansativo, um lugar para descansar o pensamento. Novo vídeo: todo dia às 21h.

## 3. Formato dos vídeos (o que já está na ferramenta)
- **Três vozes** (`config.VOZES_CANAIS["coreano"]`): narrador InJoon -8% (grave, lento), ouvinte SunHi
  (`[청취자]`, só perguntas curtas, 4-6 por vídeo), voz do filósofo Hyunsu (`[철학자]`, as citações, 4-6 por vídeo:
  o papel dos depoimentos do vídeo de referência).
- **Respiros** `[쉼 N]`: 3-5 s só de música depois das frases fortes; abertura com `[쉼 6]` (imagem + música).
- **Música presente** (`config.MISTURA_CANAIS["coreano"]`): volume 0,32 (contra 0,10 dos outros canais), ducking
  leve (cai ~3-4 dB sob a voz), arco de volume (começa baixo, sobe até ~74% do vídeo, cai no fim) e volume final
  -15 LUFS como a referência (-15,7). Trilha por partes: `climas_musica` (ex.: oriente → piano → ascensao → piano).
  Climas novos em `musicas/`: oriente, piano, ascensao, noite (Kevin MacLeod, CC BY 4.0).
- **Ritmo**: uma frase por cena (~5-8 s, como a referência: mediana de corte 2,1 s no clímax, 7 s na abertura);
  frases mais curtas nos momentos fortes = cortes mais rápidos.
- **Legenda** `"legenda": "intro_fim"`: só nos primeiros 45 s e nos últimos 40 s, mais cenas com `"legenda": true`
  (termo pouco conhecido). Fonte NanumGothic.
- **Texto na tela** (datas, nomes, termos) em NanumMyeongjo, estilo de livro antigo.
- **Alinhamento sem Whisper** (`modelos/nuvem/alinhar_blocos.py`): ~10 s por vídeo em vez de ~20 min.

## 4. Cores (psicologia das cores + 오방색, as 5 cores tradicionais coreanas)
| Cor | Significado tradicional | Emoção (psicologia) | `grade` do vídeo | Paleta das animações | Música |
|---|---|---|---|---|---|
| 흑 preto | norte, água, inverno, sabedoria | mistério, profundidade, noite | `noite_azul` / `tinta` | misterio | noite, piano |
| 청 azul | leste, madeira, primavera, começo | calma, confiança, introspecção | `noite_azul` | aprendizado | piano |
| 적 vermelho | sul, fogo, verão, paixão | urgência, coragem, conflito | `carmim` | investigacao | ascensao |
| 황 amarelo | centro, terra, sabedoria | calor, nostalgia, clareza | `ouro_outono` | reflexao | oriente, piano |
| 백 branco | oeste, metal, outono, pureza | luto, despedida, clareza | `branco_luto` | melancolia | piano |
| (verde 녹, das pinturas de paisagem) | natureza, harmonia | paz, equilíbrio | `jade` | natureza | oriente |

Thumb: a cor dominante do vídeo no fundo + a palavra principal na cor complementar + o **selo vermelho (낙관)** do
canal no canto, como as pinturas tradicionais assinadas com carimbo.

## 5. Elementos de cultura asiática (banco para os roteiros e as imagens)
달항아리 (jarro da lua), 일월오봉도 (sol, lua e cinco picos), 산수화 (paisagem a tinta), 사군자 (ameixeira, orquídea,
crisântemo, bambu), 소나무와 학 (pinheiro e grou), 한지 (papel), 낙관 (selo vermelho), 다도 (chá), 서예 (caligrafia),
온돌, 한옥, 처마 (beiral), 단청 (pintura dos templos), 범종 (sino do templo), 연꽃 (lótus), 보름달, 가야금 e 대금
(instrumentos), 시조 (poesia), 사계절. Abertura de cada vídeo com uma metáfora tirada de um desses elementos.

## 6. Série e ordem de postagem (1 vídeo longo por dia + 2 Shorts)
Séries com número no título (no Disciple, a série numerada foi o que mais teve views). Partes da mesma série
espaçadas 2-3 dias, para o espectador voltar.

| Dia | Vídeo | Série / parte | Cor | Abertura (metáfora) |
|---|---|---|---|---|
| 1 | 원하는 것을 얻어도 왜 공허할까 | 쇼펜하우어의 인생론 1부 | 흑·청 | 달항아리 |
| 2 | 물처럼 살아라 — 노자의 상선약수 | 동양의 지혜 1 | 녹 | 계곡물 |
| 3 | 남의 시선에서 자유로워지는 법 | 쇼펜하우어의 인생론 2부 | 백 | 탈춤의 탈 (máscara) |
| 4 | 황제의 비밀 노트 — 마르쿠스 아우렐리우스 | 흔들리지 않는 마음 1 | 황 | 일월오봉도 |
| 5 | 혼자 있는 법을 배워라 — 고슴도치의 딜레마 | 쇼펜하우어의 인생론 3부 | 청 | 겨울 고슴도치 |
| 6 | 나비의 꿈 — 장자, 쓸모없음의 쓸모 | 동양의 지혜 2 | 녹·황 | 나비 그림 |
| 7 | 잠들기 전 철학 명상 1 — 내려놓기 (25 min, sem legenda) | 밤의 명상 1 | 흑 | 범종 소리 |
| 8 | 통제할 수 있는 것과 없는 것 — 에픽테토스 | 흔들리지 않는 마음 2 | 황 | 활 쏘는 궁수 |
| 9 | 너 자신이 되어라 — 니체 1부 | 니체, 나를 넘어서는 법 1부 | 적 | 산에 오르는 사람 |
| 10 | 왜 마흔은 아픈가 | 마흔의 철학 1 | 황·백 | 가을 단풍 |
| 11 | 이 삶을 다시 살겠는가 — 영원회귀 | 니체 2부 | 적·흑 | 물레방아 |
| 12 | 논어에서 배우는 어른의 품격 1부 | 동양의 지혜 3 | 황 | 서당 |
| 13 | 인생은 짧지 않다 — 세네카 | 흔들리지 않는 마음 3 | 백 | 모래시계와 달 |
| 14 | 잠들기 전 철학 명상 2 — 비교하지 않기 | 밤의 명상 2 | 흑·청 | 보름달 |
| 15 | 논어에서 배우는 어른의 품격 2부 | 동양의 지혜 4 | 황 | 붓과 먹 |
| 16 | 인간관계에 지쳤을 때 | 마흔의 철학 2 | 녹 | 소나무 |
| 17 | 사람은 본래 선한가 — 맹자 | 동양의 지혜 5 | 청 | 우물가의 아이 |
| 18 | 일이 의미 없게 느껴질 때 — 카뮈와 시시포스 | 마흔의 철학 3 | 적·황 | 돌을 굴리는 사람 |
| 19 | 붓다의 마지막 말 | 동양의 지혜 6 | 백·황 | 연꽃 |
| 20 | 나이 듦과 죽음 — 몽테뉴 | 마흔의 철학 4 | 백 | 낙엽 |

Shorts (2 por dia): a citação mais forte de cada vídeo dita pela voz do filósofo + a pergunta da ouvinte
(30-50 s), e a série "철학자의 한 문장" (uma frase, uma pintura, 20-30 s).

## 7. Cenário de 6 a 8 vídeos no dia (entre todos os canais)
Gargalos medidos e como ficam:
| Etapa | Tempo por vídeo | 8 vídeos | Observação |
|---|---|---|---|
| Roteiro (Claude) | 10-15 min | ~2 h | em paralelo às outras etapas |
| Narração (Edge TTS) | 2-4 min | ~25 min | rodam várias ao mesmo tempo |
| Alinhamento | **10 s** no coreano (sem Whisper); 15-25 min nos outros | — | Whisper: 1 por vez |
| Imagens reais | acervos baixados ANTES (`projetos/coreano-acervo-*`) | — | Commons/Openverse limitam: não depender deles no dia |
| Animações | 60-90 por vídeo, ~130/h com Pollinations + Horde | ~4-5 h | começar logo depois do plano visual |
| Edição | 20-30 min | ~3-4 h | uma por vez |
| Shorts + pacote | 5 min | 40 min | |
Total: ~8-9 h de máquina para 8 vídeos, com as filas em paralelo. Acervos prontos do canal coreano:
`projetos/coreano-acervo-arte` (arte coreana, chinesa e japonesa), `coreano-acervo-filosofos` (retratos e bustos),
`coreano-acervo-videos` (108 vídeos de natureza, chuva, lua, névoa, cidade à noite, chá, velas).

## 8. Produção (2026-12-10)
Seis primeiros vídeos da série com roteiro, 3 vozes, plano visual, fotos/vídeos reais, meta (título, 3 alternativos,
descrição com 6 hashtags, tags, fontes, 2 Shorts) e 3 thumbs cada:
| Dia | Pasta | Duração | Cor (grade / paleta) | Abertura |
|---|---|---|---|---|
| 1 | `projetos/coreano-schopenhauer-1` | 13:04 | noite_azul / tinta_noite | 달항아리 |
| 2 | `projetos/coreano-laozi` | 11:08 | jade / tinta_jade | 낙숫물 (처마) |
| 3 | `projetos/coreano-schopenhauer-2` | 11:12 | branco_luto / tinta_branco | 하회탈 (máscara Joseon real, Cleveland) |
| 4 | `projetos/coreano-marco` | 10:33 | ouro_outono / tinta_ouro | 일월오봉도 |
| 5 | `projetos/coreano-schopenhauer-3` | 10:43 | noite_azul / tinta_noite | 세한도 (foto real do Commons) |
| 6 | `projetos/coreano-zhuangzi` | 10:34 | jade / tinta_jade | 화접도 (borboletas) |
Planos visuais: `modelos/nuvem/planos/plano_ko1..ko6.py`. Cerca de 35-45% das cenas são obras/vídeos reais dos acervos.

Lições:
- Animações são o gargalo (~300 para 5 vídeos). A Pollinations caiu para ~1 imagem a cada 5 min e o AI Horde ficou
  horas sem entregar: o gerador local (`--local`, ~130/h) é o que resolve, mas não junto com `editar` nem com rembg
  (o rembg das thumbs morreu por falta de memória com o local rodando: fazer thumbs ANTES ou DEPOIS da fila local).
- Cenas que se repetem em todo vídeo (lanternas das CTAs, "abrir os olhos", mão no ombro, meditação) podem ser
  copiadas do piloto e recoloridas para a paleta do vídeo (colorize + blend 0,75): 14 imagens a menos neste lote.
- Os vídeos do acervo Coverr cobrem bem chuva, névoa, lua, velas, chá, cidade à noite, mar: 20-30 cenas por vídeo.
- Conferir a folha: vídeo com a palavra "LOVE" escrita, céu diurno no fecho noturno, avião na fala da ouvinte.
- O estilo de tinta (`tinta_*`) funcionou muito bem no Pollinations/Horde, mas puxa para a estética JAPONESA: samurais
  com espada, máscara oni, quimono. Nos prompts, evitar "warrior", "figure with" em cenas de conflito; revisar a folha e
  trocar espadas/samurais (média de 10 trocas por vídeo). Vídeos do Coverr com palmeiras, avião ou céu azul de dia não
  servem para os fechos noturnos: o fim de cada vídeo deve ter lua/noite.
- Ordem que rendeu: roteiro → voz → `alinhar_blocos` → plano → obras (`museus usar --de`) e vídeos (`videos_arquivo usar
  --de`) → cópia das cenas recorrentes → fila de animações → thumbs (sem a fila local) → folhas → `aplicar_trocas` →
  `editar` em cadeia (um por vez) → Shorts → pacote.
