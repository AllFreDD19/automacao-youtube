# Pipeline da nuvem (roteiro escrito à mão)

Scripts usados nas sessões da nuvem para produzir os vídeos do Impérios e do Le Disciple. Ordem:

1. `prep.py <pasta> "<título>" "<seção1|seção2|seção3|seção4>"` (Impérios, ~905 car./min) ou
   `prep_dis.py ... reflexao` (Disciple): para_gravar.txt + roteiro.json a partir de `roteiro_completo.txt` (`## 1..4`).
2. Disciple: `juntar_dis.py <pasta>` (junta cenas curtas).
3. `python3 main.py voz <imperios|le-disciple> <pasta>/para_gravar.txt`, depois
   `python3 -m automacao.transcrever <mp3> <pasta>/palavras.json <es|fr>` e `python3 modelos/doc_voz.py <pasta> alinhar`.
   Depois: `conferir_narracao.py <pasta>` (parágrafo do texto que não aparece no áudio = narração com defeito).
4. Plano visual `plano_X.py` (dict P: `A(prompt, efeito, texto)` = animação) aplicado com `aplicar_plano.py`.
5. Animações: `python -m automacao.fila_animacoes <pastas...>` (uma fila só usa o Pollinations; filas extras com
   `--sem-pollinations` rodam só no AI Horde em paralelo) e `registrar.py <pasta>`.
6. Fotos reais: `python -m automacao.fotos_reais acervo|usar`, `python -m automacao.museus` + `aplicar_museus.py`,
   `wiki_busca.py`/`wiki_direto.py` (Commons, devagar).
7. Revisão: `folha_todas.py <pasta> saida.jpg inicio fim`; trocas com `anims_troca.py` + `aplicar_trocas.py`
   (`COPIAR='destino:origem'` reaproveita um visual), `virar_anim.py` troca foto por animação.
   Antes de editar: `fotos_soltas.py <pasta>` (foto baixada que o roteiro não usa) e `conferir_avisos.py <pasta>`
   (aviso "NSFW" do Pollinations no lugar da cena). Animação local na CPU: `fila_animacoes --local`.
8. `aplicar_meta.py <pasta>` (meta.json com títulos, descrição, tags, fontes) e `python3 modelos/doc_voz.py <pasta> editar`.
