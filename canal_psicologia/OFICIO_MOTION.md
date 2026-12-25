# Ofício de motion: o que tirar do iart-ai/motion-skills (MIT) — 2026-12-25

Lido: 10 skills (explainer-video, motion-art-direction, animation-principles, chart-animation, animated-infographic,
lower-thirds, ...). São escritas para Remotion/React; o nosso motor (`automacao/motion/palco.html`) já segue a mesma
ideia (tudo é função do quadro, nada de transição CSS). Abaixo, só o que vale para o So Why Do We? e os outros canais.

## Já fazemos (conferido)
- Tudo calculado por quadro, eventos com nome ancorados na fala (`ev`), retime = uma edição.
- Easing de chegada desacelerando (expo), saída mais curta, títulos parados durante a leitura.
- Uma ideia por cena, ~6 palavras grandes na tela, legenda só quando a frase não está escrita na cena.
- Folha de amostras antes do render (`--amostras`).

## Regras novas para os próximos vídeos
1. **Linguagem de movimento fixa por canal** (uma de cada): So Why Do We? = "Premium calmo": entradas 0,4-0,6 s, curva
   `cubic-bezier(0.16,1,0.3,1)`, sem overshoot em dados e estudos (overshoot só em ícone/balão, ≤ 10%), ≥ 0,3 s parado
   depois de cada movimento.
2. **Um herói por quadro.** Se dois elementos disputam o olho, um vira coadjuvante (menor, mais apagado).
3. **Regra de 1/3:** com 3+ elementos, no máximo 1/3 se mexendo ao mesmo tempo; nada atravessa mais de 1/3 da tela num
   movimento só.
4. **Acompanhamento:** quando algo pousa, o rótulo e a sombra assentam 40-80 ms depois (não tudo no mesmo quadro).
   Antecipação de 60-120 ms (encolhe a 0,95 antes de pular) nos "pops".
5. **O assunto ocupa o quadro:** o objeto da cena em ~80% da largura / 60-70% da altura; rótulos pequenos ao lado.
   Os ícones e cartões atuais (200-440 px) ficam pequenos demais no meio da tela: subir o tamanho nas cenas novas.
6. **Um palco que continua:** num trecho de explicação, manter o MESMO objeto em cena e abrir as partes dentro dele (ou a
   câmera entrar nele) em vez de trocar de layout a cada frase; o elemento de uma cena vira o início da próxima.
7. **Um único "uau" por vídeo** (já é o `"climax": true` com riser + impacto).
8. **Números:** contador que desacelera e assenta no valor exato, com o que ele conta desenhado ao lado (pessoas,
   pontos), não um medidor genérico.

## Para o dono decidir (não mudei)
- As skills avisam que **fundo azul-marinho escuro + destaque neon/brilho + diagrama pequeno no centro** é a cara de
  vídeo "gerado". A paleta `psicologia` é justamente azul-escuro com dourado e brilho. Opção: testar num vídeo uma
  paleta clara (papel quente, tinta preta, UM destaque de cor) nas partes de "dia/aprendizado", mantendo o escuro só
  na noite/mistério. Fica como teste, se o dono quiser.
