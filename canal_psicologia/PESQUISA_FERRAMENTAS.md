# Pesquisa de ferramentas para melhorar os vídeos (2026-12-24)

Pedido do dono: "explorar o GitHub e procurar ferramentas ou skills que ajudem a aperfeiçoar os vídeos, tanto as
animações como qualquer outro". Critérios: custo zero, licença que permite uso comercial, funciona na nuvem (Linux,
sem placa) e no Windows, e encaixa no nosso motor (`automacao/motion/`, HTML → Chromium → MP4).

## Achado principal: HyperFrames (heygen-com/hyperframes, Apache 2.0, ~113 mil estrelas)
Faz o mesmo que o nosso motor (HTML virando MP4, quadro a quadro), feito para agentes como o Claude. Clonado em
`/home/user/heygen-com/hyperframes` (fora do nosso repositório). O que serve para nós:
- **20 efeitos sonoros** (`skills/media-use/audio/assets/sfx/`): whoosh (3), pop, click, tecla, digitação, riser,
  impacto grave (2), sparkle, chime, ping, glitch (3)... Licença Pixabay: uso comercial, sem atribuição.
- **Guia de ofício** (`skills/hyperframes/references/motion.md`, `sound.md`, `story.md`, `review.md`), medido quadro a
  quadro nos filmes deles. Regras que nos faltam:
  - entrada com desaceleração longa (expo.out), saída 40-50% mais curta, elementos se sobrepondo 30-50%;
  - título POUSA e fica parado; "respirar/flutuar/zoom lento contínuo" é citado como cara de vídeo gerado;
  - 3 a 5 tipos de transição por vídeo, cada uma com causa na tela (whip, cor que inunda, objeto que vira o mundo,
    íris, dip cut, troca com desfoque); mundos diferentes nunca se fundem;
  - texto que precisa ser lido fica 0,5 s + 0,3 s por palavra;
  - som: whoosh só em troca de cena, pop em selo/número que pousa, tique de tecla em texto letra a letra, riser +
    impacto UMA vez (a revelação); efeito 1 quadro depois da imagem; 3-6 dB acima da música; alternar 2-3 versões
    do mesmo som; mixagem final -16 a -14 LUFS, pico -1 dBTP.
- **~500 blocos e componentes** de animação (HTML/GSAP) para estudar e adaptar: `mascot-rig` (personagem em SVG com
  expressões: feliz, triste, surpreso, olhar, piscar, apontar, acenar), `lottie-character-walk` (andar com pés
  plantados), `vox-annotate`/`marker-highlight`/`hw-callout-circle` (marcador desenhado à mão sobre a palavra),
  `svg-stroke-trace`/`whiteboard-ink` (traço sendo desenhado), `grain-overlay` (grão de filme), 15 famílias de
  transições, gráficos, mapas.

## Achado caseiro: tempo exato das palavras pelo próprio Edge TTS
`edge_tts.Communicate(..., boundary="WordBoundary")` devolve cada palavra com início e duração (testado: funciona).
Somando o deslocamento de cada bloco, sai o `palavras.json` EXATO sem Whisper: acabam os erros de alinhamento (ex.:
o "The" que o Whisper pôs antes da pausa no Zeigarnik) e economiza ~4-6 min por vídeo.

## Outras ferramentas avaliadas
| Ferramenta | Licença | Para quê | Veredito |
|---|---|---|---|
| resemble-ai/chatterbox (29 mil ★) | MIT | voz mais natural, com controle de emoção | testar uma amostra; troca o timbre do canal e é lenta na CPU |
| m-bain/whisperX, ctc-forced-aligner | BSD | alinhamento fino de palavras | dispensável com o tempo do Edge TTS |
| motion-canvas, manim, anime.js, GSAP | MIT / grátis | animação por código | GSAP (agora grátis, plugins inclusos) e anime.js podem entrar no palco.html |
| remotion | paga para empresas | vídeo em React | não: licença e troca de motor inteiro |
| rough.js | MIT | traço "desenhado à mão" | bom para destaques e setas |
| doorlessai/explainer-video, stickman-video-director | MIT | skills de vídeo explicativo | só como referência de técnica; não copiar o visual de canais famosos |
| wyzowl/sfx-kit (CC0, 320 efeitos), iart-ai/motion-skills (56 skills) | CC0 / MIT | efeitos e técnicas | acesso recusado nesta sessão; os 20 efeitos do HyperFrames cobrem o básico |

## Plano proposto (ordem de impacto)
1. Efeitos sonoros nas ações da tela (regras acima).
2. Tempo exato das palavras pelo Edge TTS (sem Whisper).
3. Movimento com ofício: curvas de entrada/saída, títulos parados, transições variadas com causa no lugar da fusão em
   tudo, câmera com intenção no lugar do zoom contínuo.
4. Personagem mais expressivo (rosto: boca, sobrancelha, surpresa, tristeza; mãos), a partir do `mascot-rig`.
5. Destaques desenhados à mão (marcador na palavra, círculo, seta) e grão leve de filme.
6. (Opcional) amostra da voz Chatterbox para comparar com Brian/Ava.

## Aplicado (2026-12-24)
Itens 1 a 5 aplicados no vídeo da procrastinação (ver seção do canal no CLAUDE.md). Falta testar: Chatterbox.
