# Disciple (personagem do Le Disciple du Savoir)

- `referencias/`: imagens do personagem criadas pelo dono. As thumbs usam SEMPRE uma delas (nunca gerar o
  personagem por IA: tem que ser exatamente ele). Melhor: imagens SEM texto, personagem de um lado e espaço livre
  do outro.
- `fundos/`: bibliotecas à luz de velas sem pessoas (AI Horde) para o lado do texto.
- Uso: `thumb_impacto.disciple(destino, referencias/ref_X.png, "PALAVRA\nGRANDE", "AUTOR", "esquerda",
  fundos/fundo_N.jpg, inicio, fim)`. inicio/fim = onde o fundo novo encontra a imagem (fração da largura);
  medidos a partir da BORDA DO LADO DO TEXTO (texto à direita: 0.515 = fundo novo cobre de 48,5% da largura em
  diante). ref_1: 0.53-0.585, ref_2: 0.475-0.515 (texto à esquerda); ref_6: 0.515-0.55 (texto à direita). Cobrem o
  texto que já vinha escrito nessas imagens. ref_7 parece outro homem: não usar.
- Exemplo com tema e tom: projetos/disciple-thumbs/carnet_2.jpg ("~LE CARNET\n~SECRET DE\nL'EMPEREUR", y_centro=0.34,
  tom=(60, 18, 80) púrpura imperial, fundo tenda_2.jpg).

## Poses extras (2026-11-28)
`referencias/poses/grade1_01..grade4_12.jpg`: 48 poses cortadas de 4 grades que o dono mandou (12 por grade).
São pequenas (414x310): servem para escolher pose/expressão e como referência de rosto, mas para a thumb
precisam do original grande (pedir ao dono o arquivo da pose escolhida). Grades 1-3: roupa de veludo escuro
com bordado dourado (a oficial). Grade 4: variação de casaco de tweed, uma com óculos (usar só se o dono quiser).

## Poses prontas para thumb (2026-11-29, pedido do dono: "vamos usar as 48")
`modelos/nuvem/preparar_poses.py` ampliou as 48 com IA (Real-ESRGAN 4x, `modelos_ia/poses_4x/`, fora do git; numa
máquina nova basta rodar o script de novo) e gravou em `referencias/poses.json` a posição do rosto e o lado livre
para o texto. Folha numerada: `referencias/poses_folha.jpg`. Uso: `thumb_impacto.disciple_pose(destino, pose,
"PALAVRA", "AUTOR", None, fundo, estilo=...)` (None = lado automático). Exemplos em `modelos/nuvem/thumbs_poses.py`.
Já usadas: Nietzsche 1_02, 1_04, 3_09; Sun Tzu 2_01, 3_03, 1_06; Lao Tseu 3_12, 2_12, 1_10; Rilke 1_07, 2_02, 1_11.

Poses usadas em 2026-12-01: Socrate 1_12, 2_06, 3_01; Camus 3_02, 1_05, 4_12; Candide 2_05, 2_10, 4_07; Walden 4_04, 3_11, 4_09.
