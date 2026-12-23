# Fontes de imagem e vídeo: o que trava e como resolver (testado em 2026-12-23, na nuvem)

| Fonte | Hoje | Problema | Solução |
|---|---|---|---|
| Wikimedia Commons (fotos/vídeos) | **429 em tudo**, até 1 pedido isolado à API ou a uma miniatura | Mensagem: "não cumpre a política de robôs". Os tamanhos que usamos (960/1280/1920) são padrão, e o User-Agent tem contato: o bloqueio é do **IP da nuvem** (compartilhado com outros robôs) | 1) **Token OAuth 2.0** (conta grátis do dono no Wikimedia + "owner-only consumer" em meta.wikimedia.org, Special:OAuthConsumerRegistration/propose/oauth2): a política diz que pedidos autenticados evitam bloqueio coletivo e dão limite maior (API: 3 simultâneos e 10/s). Vai em Network secrets (hosts commons.wikimedia.org e upload.wikimedia.org, Authorization Bearer). 2) No Windows do dono (IP de casa) o Commons responde normal: montar lá os acervos grandes do Commons. 3) Já ajustado: no máximo 2 downloads de mídia ao mesmo tempo (regra de 2026). |
| Openverse (Flickr etc.) | busca OK, mas a cota anônima diária acaba em ~60 termos | Anônimo = cota pequena | Cadastro grátis de app (POST api.openverse.org/v1/auth_tokens/register/, com e-mail do dono) dá cota bem maior. O token vence em 12 h e é trocado com id+segredo no corpo do pedido: funciona no Windows (.env); na nuvem, só se o dono salvar o token do dia. |
| Pollinations (animação) | 402 (limite grátis) | Sem chave | Chave `sk_` grátis em enter.pollinations.ai → Network secrets (gen.pollinations.ai, Bearer). Pendente desde 2026-12-02. |
| AI Horde (animação) | no ar, mas 0 de 8 imagens em 13 min | Anônimo = última posição da fila | Conta grátis em aihorde.net → chave (cabeçalho `apikey`) em Network secrets. Com conta, a prioridade sobe com os "kudos". |
| Gerador local (animação) | funciona, ~1 imagem/min (CFG 2) | CPU de 4 núcleos | `ANIM_CFG=1` volta a ~1,5x mais rápido (mais anacronismo); e menos cenas de IA: mais fotos reais, clipes e motion. |
| Met Museum | **consertado hoje** | A busca da API v1 saiu em 2026-10-01 | `museus.py` usa a busca v1.1 e os objetos v1. Rendeu 78 obras assírias de uma vez. |
| Unsplash | **voltou (200)** | Antes dava 401 | Ligado hoje: `fotos_reais acervo <pasta> "unsplash:termo"`. Chave demo = 50 pedidos/hora (o aviso de download conta: só é enviado para as fotos usadas). Para 5.000/h, o dono pede "production" no painel do Unsplash. Ótimo para cenas do dia a dia, paisagens e objetos. |
| Coverr (vídeos) | OK | — | Biblioteca geral montada: `projetos/acervo-videos-gerais` (95 clipes: água, rio, ondas, chuva, fogo, vela, nuvens, névoa, gente andando, mãos, escrita, livro, deserto, montanhas, floresta, nascer do sol, oceano, areia, fumaça, vento, cidade, janela). Usar com `videos_arquivo usar <pasta> '{"cena": [n, seg]}' --de=projetos/acervo-videos-gerais`. |
| Pexels (vídeos) | 401 | Nenhuma chave salva | Se o Pexels liberar chave de novo: Network secrets (api.pexels.com, cabeçalho Authorization, só a chave). |
| Cleveland, AIC, Rijksmuseum, Wellcome, LoC, NASA, Internet Archive | OK | SMK derruba a conexão | Manter `MUSEUS_SEM=smk`. |

## Vídeos curtos de apoio (água, gente andando...)
- Coverr resolve rápido e com qualidade (vídeo real 1080p, licença grátis para uso comercial). Encaixa onde a cena é
  genérica: Le Disciple (cenas do dia a dia, natureza, vela, escrita); Impérios só com elementos SEM época (dunas, fogo,
  névoa, nuvens, chuva, água). Nada com prédio, carro ou roupa moderna em vídeo antigo.
- Gerar vídeo por IA aqui (CPU) não compensa: minutos por segundo de vídeo e qualidade abaixo do Coverr.
- Nos dois vídeos de teste entraram 26 clipes no lugar de animações (mais movimento e menos espera na fila).

## Ordem sugerida (o que o dono faz, 10-15 min no total)
1. Chave grátis do AI Horde (maior ganho de velocidade nas animações).
2. Chave `sk_` do Pollinations.
3. Conta Wikimedia + token OAuth 2.0 (destrava o Commons na nuvem).
4. (Opcional) Pedir "production" no Unsplash e app do Openverse para o Windows.
