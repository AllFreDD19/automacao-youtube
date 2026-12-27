# Estilo "documentário de ciência" — análise e como recriar (2026-12-26)

Referência enviada pelo dono: **"O que vai acontecer quando todo o petróleo do mundo acabar"** (canal *O Mundo e Tudo ao
Redor*, PT-BR, 15:26). É o mesmo canal que serviu de referência para o Impérios e o Le Disciple em 2026-11-20.
O arquivo original ficou só na pasta temporária, usado para medir e estudar: nada dele entra nos nossos vídeos.

## Números (medidos com pulse.py + camera_video.py)

| Medida | Referência | Nosso teste (motor novo) |
|---|---|---|
| Câmera andando | 60% | 80,5% |
| Zoom médio | 2,3%/s | 1,6%/s |
| Imagem toda parada | 6,3% (maior trecho 9,5 s) | 0% |
| Troca de plano (corte seco) | 3,3/min (planos longos, ~18 s, com movimento dentro) | — |
| Silêncios ≥ 0,5 s | 0,26/min (só 4 no vídeo inteiro) | 1,4 s entre parágrafos (voz de teste) |
| Fala | ~158 palavras/min, contínua | — |
| Legenda | **nenhuma**: só manchetes de 2-5 palavras | sem legenda (`"legenda": false`) |

## Como o vídeo é montado

1. **Gancho (0:00-0:45)**: número enorme ("1.500.000.000.000 BARRIS"), pergunta, prova de que "já aconteceu"
   (a cidade que afundou 9 m) e a pergunta do título. A revelação fica para o fim (14:00).
2. **Desmonte do mito (0:45)**: livro didático aberto com o desenho errado + manchete "IDEIA EQUIVOCADA".
3. **Explicação visual**: bloco de rocha em camadas → corte de frente → grãos ao microscópio → "15% É ESPAÇO VAZIO".
4. **Casos reais em sequência**, cada um com globo → mapa de satélite → fotos de arquivo → corte: Goose Creek 1917,
   Long Beach (contorno da cidade, grade de 6.000 poços, anéis da bacia, gráfico do afundamento), Ekofisk, Maracaibo.
5. **A solução** (injeção de água) com poço produtor x injetor no corte e a água empurrando o petróleo nos poros.
6. **CTA no meio** (11:00) com cartão do canal, colado a uma promessa ("é aqui que a história fica mais assustadora").
7. **Clímax** (lago Peigneur) e **resposta da pergunta do título** + virada final (CO₂ de volta à rocha).

## Vocabulário visual (o que recriamos em código)

| Na referência | Nosso modelo (`automacao/motion/doc3d.js`) |
|---|---|
| Terra girando, pontos acesos nos campos | `globo` (texturas NASA Blue Marble/Black Marble, pontos, zoom) |
| Satélite da cidade com contorno, grade de pontos, anéis, rótulo | `mapa` (NASA/USGS Landsat via `automacao/mapas.py`, contorno em lat/lon, `grade`, `aneis`, `marcadores`) |
| Bloco de rocha 3D com mapa no topo; corte de frente com poços e fluidos | `corte` (`vista` bloco/frente, `camadas`, `reservatorio`, `fluido`, `pocos`, `regua`, `caverna`, `mar`; ev `agua`, `esvaziar`, `encher`) |
| Grãos ao microscópio, poros com petróleo/água, compactação | `graos` (ev `agua`, `espreme`; `escala` "UM FIO DE CABELO") |
| Gráfico escuro de linha com anos, ponto final e fonte | `grafico_linha` (`serie`, `marca`, `destaque`, `fonte`) |
| Livro aberto + "IDEIA EQUIVOCADA" | `livro` (`rotulos`, `legenda_figura`, `carimbo`) |
| Régua "−9 METROS (30 ft)" | `regua` |
| Foto/vídeo real escurecido com crédito no canto | `foto` (crédito em cima, à esquerda) |
| Manchete branca em MAIÚSCULAS, unidade pequena "(30 ft)" | `texto`/`textos` em todos os modelos acima |
| "ILUSTRAÇÃO 3D" no canto | selo "ILUSTRAÇÃO" (o nosso é 2,5D, não 3D: não escrever 3D) |

O que NÃO dá para igualar aqui: o 3D de verdade (Blender), plataformas e pumpjacks em 3D, água com física, redemoinho.
Esses momentos entram como foto/vídeo real de arquivo (domínio público) ou ficam de fora. Mapas do Google/Esri/EOX não
servem (licença); só NASA (domínio público).

## Regras de roteiro tiradas da referência
- Fala contínua, quase sem pausas; a "respiração" vem da imagem (troca de plano a cada ~15-20 s, câmera sempre andando).
- Cada caso começa situando no mundo (globo → mapa) e termina mostrando embaixo da terra (corte).
- Todo número vem com unidade e, nos EUA, a conversão pequena entre parênteses.
- Fonte na tela em todo gráfico ("Fonte: City of Long Beach") e crédito em toda foto real.
- Re-gancho a cada ~60-90 s ("mas estava longe de ser o pior", "e lembra daquele vazio...?").

## Onde usar (resumo de `python -m automacao.estilo_doc avaliar`)
- **Impérios Caídos: SIM** (30-50% do vídeo): mapas de batalhas/fronteiras, globo, gráficos com fonte, régua, livro
  para mitos; corte só em arqueologia (Troia, Pompeia).
- **So Why Do We?: EM PARTE** (10-20%): gráfico de linha, livro ("MYTH"), globo/mapa em estudos entre países.
- **Le Disciple e canal coreano: POUCO** (livro; mapa/globo de biografia).
- **Fora da Missão e Urso Popô: NÃO.**
- **Canal novo de ciência do planeta (PT): SIM, 80-100%** — nicho da própria referência: só com temas próprios.

## Como fazer (passo a passo)
1. `python -m automacao.mapas globo` (uma vez) e `python -m automacao.mapas mapa <pasta> <nome> "<lugar>" --km 30`.
2. `python -m automacao.estilo_doc planejar <pasta> --canal <canal>` → `plano_doc.md` (revisar) e `plano_doc.json`.
3. Motion puro: copiar os blocos para o `storyboard.json` (`"legenda": false` para o visual da referência).
   Documentário: `--aplicar` marca as cenas no `roteiro.json`; depois `python -m automacao.motion.cenas <pasta>`.
4. Exemplo completo: `projetos/teste-doc3d/storyboard.json` (Cidade do México, 1 min, renderiza a ~6 quadros/s).

## Tempos medidos (2026-12-26, nuvem com 4 núcleos, sem placa de vídeo)

Teste de 59 s (Cidade do México), mesma narração nos dois:

| | A: documentário v2 | B: motion (com peças do doc) |
|---|---|---|
| Render do vídeo | 5 min 24 s | 4 min 40 s |
| Escrever o storyboard + conferir amostras | ~10 min | ~8 min |
| Câmera andando / imagem parada | 84% / 0% | 91% / 0% |

Segundos de render por segundo de vídeo (`tempo_render.json`, que o render grava agora em toda pasta):

| Modelo | s/s | Modelo | s/s |
|---|---|---|---|
| regua | 2,3 | globo | 5,8 |
| grafico_linha | 2,8 | mapa | 5,7-7,3 |
| frase | 2,9 | corte | 5,0-5,5 |
| pergunta | 3,2 | livro | 5,3 |
| ano | 3,4 | graos | 6,2-6,6 |
| comparacao | 3,9 | cena_personagem | 3,1-5,4 |

Projeção para um vídeo de 15 min só de render: tudo doc ≈ 80-90 min; tudo motion ≈ 55-65 min; vídeo do Impérios
com 30-50% de cenas doc e o resto foto real (fotos não passam pelo navegador) ≈ 30-45 min. Mapas: ~20 s cada para baixar.
No Windows do dono o render usa 2 núcleos a menos de propósito (para não travar o PC): contar ~1,5x.


## v3 (2026-12-27) — retorno do dono aos testes Pompeya, Ebbinghaus e Diogène

O que ele gostou: rotação do globo, zoom no mapa, a maior parte do vídeo de Pompeia. O que pediu: movimento sem travar e
com sentido, destaque de palavra com impacto, página que vira no livro, e não ficar preso às referências (montanhas, mar,
lugares).

- Travada medida: a diferença entre quadros tinha um padrão de 5 quadros (baixo, baixo, alto, baixo, alto) em todas as
  cenas = grão de filme mudando 12 vezes por segundo num vídeo de 30 q/s. Agora muda a cada quadro (ritmo regular).
- Câmera: aproximação contínua e única por cena (até 11%), deriva lateral máx. 18 px; reenquadrar = movimento de 1,4 s.
- `paisagem`: params e eventos no comentário do modelo em `automacao/motion/doc3d.js`. Custo parecido com o mapa.
- Livro: `virar` (padrão true), `ev.virar`. Frase: `impacto` (padrão true quando há destaque).
- Corte de frente: textura 512 px sem listras onduladas; `ruinas {camada, x, largura}`; `caverna {forma: "corpo"}` + `ev.gesso`.
- 2026-12-27, aprovado pelo dono para os próximos vídeos, com 3 ajustes: sombras da paisagem assadas uma vez por camada
  (antes recalculadas por quadro e "se mexiam"), transição `mergulho` do globo para mapa/paisagem, lápis na mesa.
  Também: molde de gesso com mãos/pés, ruínas mais visíveis, camelos com corcova, pescoço e joelhos.
