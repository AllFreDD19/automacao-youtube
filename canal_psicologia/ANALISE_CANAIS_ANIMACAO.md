# Análise de canais de animação (2026-12-25) e o que entrou no nosso motor

Pedido do dono: usar a skill `reverse-engineer-video` para analisar canais de animação e melhorar tudo o que der.

## Fontes (só material com licença declarada; usado só para medir, nada entra nos vídeos)

- O YouTube (pede "confirme que não é robô") e o Vimeo (pede login ou fingir ser navegador) bloqueiam downloads
  daqui. Não usamos esses caminhos.
- Internet Archive: acervo oficial do **Kurzgesagt** (CC BY-NC-SA 4.0): "Change Your Life – One Tiny Step at a Time"
  (hábitos), "An Antidote to Dissatisfaction" (gratidão) e "Loneliness". Também 2 aulas do **TED-Ed** (TED publica
  as aulas com CC BY-NC-ND): "What Orwellian really means" e "Why should you read War and Peace".
- Ficaram de fora as cópias de outros canais no Archive sem licença declarada (Psych2Go, School of Life etc.).

## Números (pulse.py da skill + camera_video.py, quadro a quadro)

| Vídeo | Câmera andando | Zoom/s | Imagem toda parada | Maior parado | Cortes/min | Plano médio | Silêncios/min |
|---|---|---|---|---|---|---|---|
| Kurzgesagt: hábitos | 54% | 1,5% | 4,5% | 2,7 s | 26 | 2,3 s | 0,3 |
| Kurzgesagt: gratidão | 65% | 2,0% | 3,6% | 1,7 s | 23 | 2,6 s | 0,3 |
| Kurzgesagt: solidão | 65% | 1,7% | 11,9% | 2,9 s | 21 | 2,8 s | 0,3 |
| TED-Ed: Orwell | 41% | 4,3% | 10,1% | 9,9 s | 39 | 1,5 s | 8,5 |
| TED-Ed: Tolstói (calmo) | 6,5% | 0,6% | 10,6% | 9,3 s | 8 | 7,7 s | 1,6 |
| "O Universo é Mental" (referência do dono) | 63% | 1,2% | 8,8% | 6,4 s | 5 | 10,9 s | 1,2 |
| **Nosso, antes (procrastinação)** | 18% | 1,0% | 27% | 14,3 s | ~0 | — | 7,6 |
| **Nosso, motor novo (teste)** | **81%** | 1,0% | **0%** | **0 s** | reenquadra a cada ~4 s | — | voz nova: pausa 0,4 s |

Leitura:
- O Kurzgesagt quase nunca para: troca de plano a cada ~2,5 s e quase não tem silêncio na fala.
- O TED-Ed calmo (Tolstói) mal mexe a câmera, mas não para: os objetos entram, se juntam e saem.
- Mesmo o canal calmo tem menos de 11% de imagem toda parada. O nosso tinha 27%; o motor novo, 0%.

## O que cada um faz (visto nos quadros)

**Kurzgesagt**
1. Fonte do estudo pequena no canto inferior direito, em toda cena com dado ("Smith A., 2017").
2. Semicírculo colorido que cresce atrás do personagem no momento-chave (holofote).
3. A cena encolhe num círculo e vai para o lado, e a próxima abre de um círculo: comparações em painéis.
4. Palavras que rolam numa janela, como caça-níquel (inveja → comparação → narcisismo → materialismo).
5. Título de parte com uma curva fina que se desenha e um ponto de luz correndo por ela.
6. Revelação com explosão de quadradinhos e raios saindo do centro.
7. Primeiro plano escuro (folhas) numa borda, andando mais rápido que o fundo: dá profundidade.
8. Cenários cheios e coloridos; o caminho "acende" aos poucos (linhas de luz crescendo).

**TED-Ed**
1. Panorâmica longa atravessando o cenário (estante → personagem).
2. Objetos que se acumulam na tela enquanto o narrador lista, e depois deslizam para o lado.
3. Paleta limitada (cinza + 1 cor de destaque, o vermelho) e texto escrito à mão.
4. Personagens animados "em dois" (12 poses/s): parece feito à mão.

## O que entrou no motor (automacao/motion)

Pedidos do dono nesta rodada: zoom mais rápido; personagem que acelera e freia devagar, recua antes do salto e
continua se mexendo depois que o corpo para; luz melhor; sons de passo, de objeto voando e de entrada e saída.

- **Câmera:** zoom ~3%/s, até 18%, começando e terminando devagar. Reenquadramento a cada ~4 s em cenas de 8 s ou
  mais, alternando plano aberto, fechado e deslocado (era a cada 6 s, só aberto e fechado).
- **Personagem (princípios de animação):**
  - cada cena tem um ritmo próprio;
  - a caminhada acelera e freia devagar, e a passada fica presa ao chão (o pé não patina);
  - inclina para frente ao acelerar e para trás ao frear;
  - ao chegar, o peso assenta (agacha um pouco e volta), e braços e cabeça continuam balançando e param aos poucos;
  - os gestos recuam um pouco antes de ir e passam do ponto antes de assentar;
  - no "explicar", os gestos têm intervalos diferentes e o braço desce suave (antes pulava);
  - antes de sair andando, agacha e inclina para trás;
  - ação nova `pular`: agacha, estica na subida, braços sobem atrasados, amassa ao cair (`ev.pula`).
- **Luz:**
  - halo quente atrás do personagem, que tremula com a lâmpada;
  - sombra de contato no chão, que encolhe no salto;
  - dois feixes de luz diagonais que balançam e respiram no fundo, além das manchas de luz.
- **Sons ligados ao que a tela faz** (o palco grava, o render mistura):
  - passo a cada toque do pé (sintetizado aqui, 4 versões, sem licença de terceiros);
  - "fuu" leve quando o personagem cruza a borda da tela, entrando ou saindo;
  - salto (swish) e aterrissagem (baque + passo);
  - pop dos "?" e do balão que some;
  - tique em cada palavra da roleta;
  - pop do holofote;
  - transição em círculo com sopro.
- **Do Kurzgesagt:**
  - `"cita"` na cena (fonte no canto);
  - `"holofote": true` (+ `ev.holofote`) na `cena_personagem`;
  - transição `circulo`;
  - modelo `roleta` (`itens`, `rotulo`, `ev.item0..`);
  - órbita no `titulo`;
  - explosão automática em toda cena `"climax": true`;
  - primeiro plano com folhas nas cenas com cenário (`"primeiro_plano": false` desliga).
- **Desempenho:** o desfoque com mistura nos feixes e o filtro de sombra no SVG deixavam o render 2,3 vezes mais
  lento. Foram trocados por gradientes. Ficou ~10% mais lento que antes (~6,5 quadros/s).

## Ainda não feito (ideias para os próximos)

- Animação "em dois" (12 poses/s) como opção, para um ar feito à mão.
- Objetos que se acumulam e deslizam para o lado, como no TED-Ed (modelo "esteira").
- Texto escrito à mão (traço que se desenha).
- Caminho de luz que acende aos poucos.
- Personagem animal (os mesmos princípios valem; o motor ainda não tem um bicho).
