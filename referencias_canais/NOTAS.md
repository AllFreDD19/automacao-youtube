# Notas de estilo de canais de referência

Histórico de números: `metricas.jsonl` (`python -m automacao.referencias tabela`).
Análises completas: `canal_psicologia/ANALISE_REFERENCIA.md` e `canal_psicologia/ANALISE_CANAIS_ANIMACAO.md`.

## 2026-12-25
- "O Universo é Mental" (enviado pelo dono): câmera andando 63% do tempo; reenquadra dentro da cena; fundo sempre
  vivo; legenda em pedaços de 2-5 palavras; títulos de parte de 3-4 s. → aplicado (câmera viva, reenquadramento).
- Kurzgesagt (acervo oficial, CC BY-NC-SA): troca de plano a cada ~2,5 s; fonte do estudo no canto; semicírculo de
  luz atrás do personagem; transição em círculo; palavras que rolam; órbita no título; explosão na revelação;
  folhas escuras na frente da cena. → todos aplicados no motor.
- TED-Ed (CC BY-NC-ND): panorâmica longa atravessando o cenário; objetos que se acumulam e deslizam para o lado;
  paleta cinza + 1 cor; texto escrito à mão; personagem animado "em dois" (12 poses/s). → ainda não aplicados.

## Vídeo institucional de HQ (mandado pelo dono, 2026-12-30; 2 min 50 s)
Medido: câmera andando 63% do tempo, zoom ~1,6%/s, imagem parada 2%, maior trecho parado 1,4 s, -16,7 LUFS. Só TÉCNICAS (nada dos personagens/marca):
1. Fundo-assinatura em 2-3 cores (colagem + emblema) que nunca para e aproxima: a tela nunca fica vazia e tudo parece do mesmo mundo.
2. O personagem recortado entra primeiro e o quadro desliza por trás; ele passa por cima da borda.
3. Quadros se acumulam lado a lado conforme a fala; quem chega vem com rastro (~0,3 s) e assenta.
4. Lista de pessoas: alguém de costas em primeiro plano e os outros entrando um a um atrás.
5. Personagem colorido sobre cena em preto e branco; quadro velho perde a cor quando o foco muda.
6. Energia que vaza do quadro para o fundo; relâmpago e mosaico de quadrados como transição.
No motor: `automacao/motion/mesa.js` (modelo `hq_mesa`), peças em `modelos/nuvem/mesa_hq.py`.
