# Formatos novos e como produzir (proposta de 2026-12-22)

Base: análise dos canais em 2026-12-22 (`temas_publicados.md`; ver "Análise dos canais" no CLAUDE.md). Ritmo novo:
1 vídeo longo a cada 1-2 dias, com tempo para qualidade. Status: PROPOSTA, esperando o dono escolher por onde começar.

## Impérios Caídos (espanhol)
1. **Série numerada "El fin de los imperios — EP N"** (a série é o formato mais forte nos dois canais).
   Ordem cronológica (Sumeria → Egipto → Persia → Roma → Bizancio → Mongoles → Aztecas → Otomanos → URSS), abertura e
   fecho iguais em todo episódio, mapa do episódio anterior → atual. 25-35 min.
2. **Mapas animados** (diferencial visual, quase ninguém faz no canal pequeno): fronteiras crescendo e encolhendo ano a ano,
   rotas de exércitos e de comércio. Produção: contornos do Natural Earth (domínio público) + polígonos históricos
   desenhados à mão por episódio, animados em Python (matplotlib/PIL → ffmpeg), paleta épica. 6-10 mapas por vídeo.
3. **"Ciudades perdidas"** (Atlántida/Pavlopetri, Angkor, Petra, Göbekli Tepe foram bem): série de lugares, muito material
   real (fotos de sítios e museus), título de mistério.
4. **Primeira pessoa / "Estuve ahí"** ("Soy un legionario romano…" teve 125): narrador testemunha anônimo, fatos reais,
   som de ambiente. Testar 1.
5. **"¿Y si…?" história alternativa** com aviso claro de especulação: testar 1.
6. **Atual "explicado"**: duração pelo volume de fatos verificados (15 min se o assunto é curto, 30+ se há anos de
   história); linha do tempo animada e mapa; data "hasta …" no título só quando ajuda.

## Le Disciple du Savoir (francês)
1. (REVISTO em ANALISE_CONCORRENTES.md: série já tem 8 episódios e só o ep. 1 foi bem; mediana ~92) "Histoire de la Philosophie". Temporada completa
   planejada: Moyen Âge, Renaissance, Lumières (já há o 6), Romantisme, XIXe, XXe, Orient. 20-30 min.
2. **Série "Les livres qui changent une vie — N"** (livro = 20-30 min, conforme o livro).
3. **"Un philosophe répond à…"**: um problema comum (solidão, rupture, ansiedade, trabalho sem sentido) e 3-4 filósofos
   respondendo. Título pelo problema, não pelo nome.
4. **Duelos**: "Stoïciens contre Épicuriens", "Nietzsche contre Schopenhauer" (duas vozes, se o dono aprovar uma 2a voz).
5. Meditação guiada: pausar (mediana 40).

## Produção (o que muda com mais tempo por vídeo)
- Animações com movimento em TODAS as cenas animadas (paralaxe 3D já existe) + mais cenas reais; CFG 2 + negativo e
  `checar_anacronismos.py` antes de editar.
- Gráficos próprios: mapas animados, linha do tempo, citações em tipografia animada (texto que aparece palavra a palavra).
- Roteiro em 2 passadas: estrutura com re-ganchos a cada 60-90 s, depois revisão de fatos; o dono lê antes da narração.
- Depois de cada upload: ler a lista pública em ~48 h (yt-dlp) e anotar o resultado aqui, para decidir o próximo formato.

## Referências úteis do dono (pedir)
- Canais/vídeos com mapas animados e linha do tempo que ele gosta; um exemplo de "série" que ele queira imitar no ritmo.

## Estilo "motion" da referência do dono (2026-12-22, vídeo "O universo é mental", 14 min, PT)
DONO: é SÓ referência de que dá para fazer; NÃO copiar o vídeo. Cores pela mensagem de cada vídeo (as 7 paletas de
`animacao.PALETAS`: `motion.TEMAS`, campo `paleta_motion` ou `paleta_animacao` do roteiro), não o azul/roxo dele.
O que o vídeo faz: tudo animação 2D plana sobre fundo azul-noite/roxo com dourado; títulos em versalete; traço fino
que se desenha; revelações em sequência (3 arcos que acendem, 3 cartões, réguas FRIO-CALOR / MEDO-CORAGEM, ondas
ESPÍRITO-MENTE-MATÉRIA); obras reais em moldura dourada com legenda (Ficino, Fludd 1617, Kybalion 1908); personagens
fixos (Hermes, a "Clara" do exemplo do dia a dia, um iniciado que conduz as práticas); estrutura: gancho, mapa em 3
partes, exemplo de uma pessoa comum, história real (1460, Cosimo e Ficino), conceito, prática no fim de cada parte,
experimento científico prometido no início e pago no fim; legenda branca com palavras-chave em amarelo.
Feito aqui: `automacao/motion.py` + `motion/render.js` (HTML/CSS renderizado quadro a quadro pelo Chromium, ~2 s
de processamento por 1 s de vídeo, sem IA): `frase`, `arcos`, `quadro`, `reguas`, `cartoes`, `capitulo`, `cabeca`,
`com_legenda`. Demo: `projetos/demo-motion/demo_estilo_motion.mp4` (Musashi, 36 s, FR).
Falta para um vídeo inteiro: personagem fixo (o gerador não repete rosto: usar silhueta ou só objetos), mais tipos
de cena (ondas, linha do tempo, mapa, balão de pensamento) e ligar no `editar` (cena `"visual": "motion"`).
Encaixe: Le Disciple = estilo inteiro (filosofia é ideia; o roteiro ganha "partes + prática"); Impérios = misturado,
motion para mapas, datas, linhas do tempo e listas, fotos reais no resto.
