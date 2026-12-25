# Engenharia reversa do vídeo de referência "O Universo é Mental" (2026-12-25)

Ferramenta: skill `reverse-engineer-video` (github.com/Bajanpunkw/reverse-engineer-video, MIT), instalada em
`.claude/skills/reverse-engineer-video/`. Medições em TODOS os quadros (10 por segundo, 14:21 de vídeo) com o
`pulse.py` da skill e o nosso `modelos/nuvem/camera_video.py` (zoom e deslocamento da câmera entre quadros). Olhados
a olho: 1 quadro por segundo (15 folhas de 60 quadros). Comparado com o nosso vídeo 2 (procrastinação, 14:25).

## Os números

| Medida | Referência | Nosso (antes) | Nosso (motor novo, trecho 7:55-9:05) |
|---|---|---|---|
| Câmera andando (zoom ou deslocamento) | **63%** do tempo | 18% | **61%** |
| Imagem INTEIRA parada | 9% | 27% (52% no trecho) | **0%** |
| Trechos parados > 5 s | 2 | 8 | 0 |
| Maior trecho parado | 6,4 s | 14,3 s | 0 |
| Movimento médio por quadro (pulse) | 1,40 | 0,49 | — |
| Cortes secos | ~5,4 por minuto | ~0 (tudo fusão) | corte é o padrão agora |
| Silêncios ≥ 0,5 s na narração | 17 em 14 min | **110** | pausa 0,75 → 0,4 s nos próximos |
| Velocidade do zoom quando anda | ~1,2%/s | ~1%/s (só na chegada) | ~0,6%/s, contínuo |

## Como a referência faz (o que se vê nos quadros)

1. **A câmera nunca para.** Toda cena tem aproximação lenta e contínua (Ken Burns) ou deriva de lado. Na cena do
   escritor (4:13-4:28) a câmera vai fechando aos poucos e, de repente, CORTA de volta para o plano aberto:
   **reenquadramento** dentro da mesma cena. A cena dos dois controles "frio/calor, medo/coragem" dura 40 s, mas muda de
   enquadramento várias vezes e os ponteiros andam a cada frase.
2. **Algo vivo no fundo, sempre.** Estrelas que derivam, velas que tremem, raio de luz, ondas que correm sem parar,
   brilho que pulsa. Mesmo com o "personagem" parado, a tela respira.
3. **O que já entrou continua trabalhando.** Ponteiros que vão e voltam, ondas em laço, a garrafa que borbulha. Nunca
   "entra, para e fica 8 s igual".
4. **Corte seco é o padrão.** Fusão é exceção. Trocas com "objeto que continua": a garrafa vira a garrafa dentro da
   cabeça, a cabeça se dissolve na sala.
5. **Legenda curta e constante:** pedaços de 2 a 5 palavras, trocando a cada ~1,5 s, com a palavra-chave em amarelo.
   É o "pulso" do vídeo mesmo nas cenas longas.
6. **Fala contínua:** quase sem silêncios. A calma vem da imagem que demora, não de pausas na voz.
7. **Cenários cheios:** parede de tijolos com velas, sala com janela e luz de abajur, mesa com livro. O assunto ocupa
   boa parte da tela; pouco fundo vazio.
8. **Títulos rápidos:** os cartões de texto ficam 3-4 s e já viram imagem.

## O que estava errado no nosso (e por quê)

- Na versão do dia 24 eu tinha seguido o guia do HyperFrames: "a câmera assenta na chegada e fica parada; nada de zoom
  contínuo". Para este estilo isso estava ERRADO: a referência faz justamente o zoom contínuo. Resultado: imagens
  paradas.
- A pausa de 0,75 s entre parágrafos (pedido de "menos pressa") + `[pausa 0.6]` deixou 110 silêncios com a imagem
  congelada: era o "ritmo estranho".
- Frases grandes começavam com a tela vazia até a palavra ser dita (ex.: 8:37-8:41, só "The" na tela).
- Título de parte parado por 10 s; barras paradas 9 s depois de subir; tudo com fusão.

## O que já mudou no motor (automacao/motion)

- **Câmera viva** em toda cena: aproximação ou afastamento contínuo (até 12%) + deriva lateral, alternando o sentido.
- **Reenquadramento automático** em cenas ≥ 9 s (corte para um plano 10% mais fechado e de volta, a cada ~6 s), só
  nos modelos em que não corta texto de leitura. Cena pode desligar: `"reenquadrar": false` ou `"camera": false`.
- **Fundo vivo**: 3 manchas de luz grandes que derivam + poeira mais visível.
- **Frase nunca vazia**: as palavras ainda não ditas aparecem bem apagadas (13%) e acendem no tempo da voz.
- **Corte seco como padrão** (fusão, whip e dip alternados; título continua com zoom, pergunta com íris).
- **Pausa entre parágrafos 0,4 s** (vale nas próximas narrações).

## Ainda a fazer nos próximos vídeos (roteiro e storyboard)

- Título de parte ≤ 4 s; barras, ícones e gráficos com movimento depois de entrarem (ponteiros, laços).
- Cenários cheios (sala, rua, mesa) em vez de fundo liso com objeto pequeno no meio.
- Trocas com objeto que continua de uma cena para a outra (match cut).
- Legenda em pedaços menores (2-5 palavras).
