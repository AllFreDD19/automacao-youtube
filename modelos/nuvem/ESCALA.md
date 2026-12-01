# Escala: mais de 4 vídeos por dia (medido na maratona de 2026-11-29)

Pedido do dono: "achar soluções para não ter problema caso um dia precisemos fazer mais de 4 vídeos/dia".
Na maratona saíram 11 vídeos em ~20 h de máquina (Profeta, Venezuela, Nietzsche, Angkor, Sun Tzu, Groenlândia,
Lao Tseu, Pérsia, Rilke, Coreia, gratidão, maias, Pequeno Príncipe), com o Claude revisando cada folha.

## Quanto cada etapa leva (nuvem, 4 CPUs, 15 GB, sem placa)
| Etapa | Tempo | Limite |
|---|---|---|
| Roteiro (Claude) + checagem de fatos | 10-20 min | - |
| Narração Edge TTS | 2-4 min | leve, roda junto com tudo |
| Transcrição Whisper (CPU) | ~1,3x o áudio (15 min de vídeo = ~20 min) | UMA por vez (memória) |
| Animações | ~130 imagens/h somando Pollinations (1 a cada 45 s por IP) + AI Horde | vídeo de 15 min = ~80-100 cenas animadas = ~45 min |
| Fotos reais Flickr/Openverse | segundos por termo | cota DIÁRIA anônima, acaba com ~60 termos |
| Fotos do Commons | ~1 foto a cada 10-20 min (429 + 600 s) | só 1 busca por vez |
| Museus (Cleveland, Met...) | ~5 min por lista | sem limite visto |
| Edição (paralaxe + cenas + render final) | 30-45 min por vídeo (mais com outras coisas rodando) | UMA por vez |
| Revisão das folhas pelo Claude | 5-10 min por vídeo | essencial: a IA erra época e lugar |

Gargalo real: EDIÇÃO (~45 min) e ANIMAÇÕES (~45 min por vídeo). Com uma edição por vez, o teto na nuvem é
~25 vídeos/dia em teoria, mas na prática ~8-10/dia com revisão de qualidade.

## O que travou e o que já foi resolvido
1. Máquina da nuvem reinicia quando a sessão fica parada esperando o dono e mata tudo (2 vezes).
   - `modelos/nuvem/retomar.py`: mostra o que falta em cada projeto; `--rodar` relança tudo na ordem certa
     (fila de animação + cadeia em série de narração, transcrição e edição). Marcar entregues com `--entregue`.
   - `edicao._valido`: mp4 cortado pela metade no reinício não é mais reaproveitado.
   - Na prática: não deixar a sessão parada; acompanhar com esperas de até 10 min (loops com `kill -0 PID`).
2. Openverse: cota diária anônima. A ferramenta agora desiste na hora (não trava); gastar a cota nos termos
   de lugar/objeto mais importantes (`--max=3` a 5).
3. Fotos reais sumiam do roteiro (plano reaplicado): `aplicar_plano.py` agora preserva `_r/_m/_w/_d`;
   `fotos_soltas.py` confere antes de editar.
4. Aviso "NSFW" do Pollinations no lugar da imagem: a fila detecta e refaz; `conferir_avisos.py --apagar`.
5. Disco: apagar `cenas/`, mp4 e `visuais/*_vivo_*.mp4` de cada vídeo logo depois de entregar (pedido do dono:
   "pode apagar tudo, mantenha as imagens"). Cada vídeo ocupa ~700 MB até ser limpo.

## Para passar de 4 vídeos/dia com folga (ordem de impacto)
1. EDITAR NO WINDOWS DO DONO (RTX 3050): o `edicao.py` já usa NVENC sozinho quando há placa (~2x mais rápido no
   render), e a paralaxe/IA local roda na placa. Fluxo: a nuvem prepara roteiro, narração, fotos, animações e
   revisão; o dono roda `.\rodar.bat` só para o `editar`. Libera a CPU da nuvem para a próxima leva.
2. ANIMAÇÕES NA PLACA DO DONO: FLUX (créditos NVIDIA, só funciona no Windows) ou o gerador local
   (DreamShaper + LCM, `fila_animacoes --local`) numa RTX 3050 faz ~1 imagem a cada 2-4 s, contra 27 s na CPU daqui.
3. Conta grátis do Openverse (registro com nome do app + e-mail do dono, dá cota maior). Só com o dono:
   a chave entraria pelo formulário seguro de credenciais, nunca pelo chat.
4. Duas sessões da nuvem em paralelo (cada uma com sua máquina e seu IP): dobra Pollinations, edição e
   transcrição. Atenção ao Commons (limite é por User-Agent/contato, não por máquina: nunca 2 buscas juntas).
5. Pollinations com conta grátis (token) tira o limite de 1 imagem/45 s por IP. O dono recusou a chave em
   2026-12-01: não pedir de novo. A fila já aceita `POLLINATIONS_INTERVALO` se um dia houver chave.
6. Reaproveitar: planos de cena parecidos entre vídeos do mesmo tema; banco de animações já aprovadas
   (silhuetas genéricas de "multidão", "estrelas", "lanternas") para os CTAs e trechos abstratos.

## Fluxo diário recomendado para 6-8 vídeos (só nuvem) — meta do dono desde 2026-12-01: 3-4 por canal
- Manhã: escrever e narrar todos os roteiros (Edge TTS é leve); fotos (Flickr/museus) logo depois de cada roteiro,
  antes de acabar a cota do Openverse; transcrições em fila, uma por vez.
- Plano visual de cada vídeo assim que a transcrição sai; animar DEPOIS das fotos aplicadas.
- Uma cadeia única de edição a tarde/noite toda (`retomar.py --rodar` monta isso sozinho).
- Revisar a folha de cada vídeo antes de ele entrar na edição; entregar, marcar `--entregue` e limpar o disco.
