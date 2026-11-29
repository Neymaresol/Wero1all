# PARADIGMA — Iteração 11 (2026-11-29 00:14–00:20 BRT)

## Decisão
**HOLD — nenhuma promoção para produção.** A inspeção Render ficou bloqueada porque a sessão não tem workspace selecionado e a ferramenta exige confirmação explícita do workspace antes de consultar recursos. O restante da rodada foi executado em modo read-only, exceto por um probe operacional de persistência no Neon staging, com read-back confirmado.

## P0 — Render
- `get_selected_workspace` retornou `no workspace selected`.
- A listagem retornou um workspace: `My Workspace`, ID `tea-dao62kn40ujc73e210eg`; a ferramenta exige confirmação do usuário antes de usá-lo. Nenhuma consulta de serviço, banco, logs, eventos ou métricas Render foi feita nesta rodada.
- A inspeção anterior de 28/11 havia reportado o PostgreSQL Render `dpg-db2h93h7lnhs73ev17og-a` ausente na listagem e 404 na consulta direta, com falhas de DNS no serviço. Isso é evidência anterior, não revalidação de 29/11.
- A expiração informada de 05/11/2026 já passou. Health, persistência Render e endpoints públicos não foram revalidados nesta execução.

## P0 — Neon produção
Projeto `wero1mercados-production` / `long-tooth-35390946`:
- PostgreSQL 17; branch `main` (`br-spring-hall-b5ed425u`) em estado `ready`.
- Consulta SQL read-only a `current_database()` e `now()` executada com sucesso em 29/11 03:18:04 UTC.
- Tabelas/views públicas: 0.
- Snapshots: 0; schedule automático: vazio.
- Não há evidência de conexão Render → Neon.

## P0 — Neon staging
Projeto `wero1mercados-staging` / `floral-hat-53843763`:
- PostgreSQL 17; branch `main` (`br-autumn-salad-b4cg34pj`) em estado `ready`.
- 15 tabelas públicas.
- Catálogo: `offers` 20 total/19 ativas; `product_offers` 19 total/19 ativas, 0 disponíveis, 0 verificadas pelo provedor, 0 com preço positivo, 0 com comissão positiva e 0 atualizadas nos últimos 7 dias.
- Parceiros: Amazon Brasil ativa; Shopee Brasil inativa.
- Funil: 0 cliques, 0 conversões, 0 tokens outbound, 0 landing visits, 0 catalog visits, 0 auditorias e 0 ledger de comissões.
- `ops_persistence_probe`: 63 registros após o probe desta rodada.
- Probe gravado e relido: `paradigma-automation-11-20261129T0014Z-staging`, `checked_at=2026-11-29T03:20:39.236Z` (00:20:39 BRT). O propósito registrado declara explicitamente que é probe operacional, sem clique, conversão, venda, comissão ou pagamento.
- Snapshots: 0; schedule automático: vazio.
- O read-back comprova escrita/leitura no staging, não restauração de backup nem durabilidade recuperável.

## P0 — GitHub / Wero1Mercados
### PR #142
- Draft, aberta, sem merge; base `main`; HEAD `099fd0c1e3744f42a32f4e8749c81cdfcedc3663`.
- Workflows associados ao HEAD: 4/4 concluídos com sucesso — PostgreSQL isolado PG17/PG18 run 158; contrato comercial run 194; Wero1 campaign checks run 290; PARADIGMA P0 run 221.
- Candidata adiciona filtro de cliques positivos e recentes (7 dias) a `/api/tags/trends` e `/api/premium/ai-ranking`; ofertas com zero atividade deixam de entrar no ranking consultivo.
- `/go/` recebe proteção contra prefetch e emite token de ação vinculado à oferta, de curta duração.
- `/out/` consome token de uso único atomicamente antes de inserir o clique; token expirado, reutilizado ou de outra oferta é rejeitado.
- Conversões permanecem fail-closed: `AUTHENTICATED_ADAPTER_AVAILABLE = False`; flag `verified=True`, digest e dados enviados pelo chamador não autenticam o parceiro.
- Startup DDL/seeds exige opt-in explícito de staging e fingerprint do banco.
- `/health` separa conectividade de persistência; a versão desta PR ainda tinha uma regra de readiness permissiva, corrigida pela PR #143.
- CI usa bancos descartáveis; não comprova runtime Render, banco staging conectado, backup/restore ou comportamento HTTP implantado.

### PR #143
- Draft, aberta, sem merge; empilhada sobre a branch da #142; HEAD `fbad1abd0e769e3045a53bc64d1d29988a2f067a`.
- Workflows associados ao HEAD: 4/4 concluídos com sucesso — Wero1 campaign checks run 291; contrato comercial run 195; PARADIGMA P0 run 222; PostgreSQL isolado PG17/PG18 run 159.
- `/ready` só retorna 200 com `status=ok`, `database_reachable=True`, `storage_persistent=True`, `storage_persistence_verified=True` e `storage_persistence_status=VERIFIED`; ausência, string truthy ou contradição resulta em 503.
- A PR continua sem prova real de restore; o comportamento esperado, por enquanto, é permanecer não-ready.

### Código atualmente em main
- `/api/tags/trends` não possui HAVING que exija clique positivo/recente.
- `/api/premium/ai-ranking` também não exclui explicitamente ofertas com zero cliques/zero cliques nos últimos 7 dias.
- `/go/` GET registra landing visit sem guard de prefetch ou token.
- `/out/` POST aceita channel/campaign pela query e grava clique sem token de ação de uso único.
- Portanto, as proteções das PRs #142/#143 ainda não estão no branch de produção.

## P0/P1 — Wero1Divulgação
- A árvore de `main` contém apenas `wero1divulgacao/README.md); o README descreve a especificação inicial como não implantada.
- Na branch-base da PR #47, `rank_offers()` aceitava oferta quando `tag1_score + tag2_score > 0`, permitindo TAG1 positiva/TAG2 zero ou o inverso.
- PR #47 altera a condição para exigir `tag1_score > 0` **e** `tag2_score > 0), com regressões para sinais parciais. HEAD `e4d47ecdf101b3184db8d8660b02bb2de107873c`; 2/2 workflows concluídos com sucesso (Wero1Divulgacao run 25; PARADIGMA P0 run 40). Draft, empilhada sobre `fix/p1-task-attribution-20261029-0513`.
- PR #50 troca `intent_ranking_endpoint=available` por `registered_fail_closed`; mantém planner, catálogo, ranking e publicação bloqueados sem fonte autorizada. HEAD `b8203686def6e9036a19425f7dec135b0d0cb6f5`; 2/2 workflows concluídos com sucesso (PARADIGMA P0 run 80; Wero1Divulgacao run 34). Draft, empilhada sobre `test/p0-divulgacao-failclosed-on-campaign-stack-20261119-1311`.
- As PRs não estão mescladas em `main`; sinais caller-supplied não autenticam INT.1/INT.2; publicação permanece desativada.

## P1 — Metricool
Brand `NeyMareSol`, ID `7259526`, timezone `America/Sao_Paulo`:
- Instagram conectado: `@neymaresoloficial`; conta desejada: `@neymaresol` — divergência confirmada.
- Facebook conectado; TikTok conectado: `@neymaresoltiktok`.
- Posts agendados entre 29/11 e 06/12: 0.
- Analytics 22/11 00:00–29/11 00:14 BRT: Facebook 0 linhas; Instagram 0 linhas; SmartLinks 0 linhas; TikTok 11 linhas, 274 views, 23 likes, 0 comentários e 0 shares.
- Melhores horários relativos consultados para 29/11–05/12: Facebook quarta 12h (15.834), segunda 10h (15.247), terça 10h (14.999); TikTok quinta 10h (1.471), quarta 10h (1.432), sexta 10h (1.379). Instagram: scores zero.
- SmartLinks sem dados; atribuição por campanha não comprovada. Scores são indicadores relativos, não garantias.
- Nenhuma publicação foi criada/agendada; nenhum anúncio ou gasto foi feito.

## P1 — Sinais públicos (editoriais, não INT)
- Balanço da Black Friday de 27/11 publicado em 28/11: e-commerce brasileiro R$ 5,45 bilhões (+3% a/a), 10,49 milhões de pedidos (+10,5%), tíquete médio R$ 519,79 (-5,5%); beleza/perfumaria +21,2%, eletrônicos -18,4%, informática -13,9%, games -1,2%. Fonte: Confi/Neotrust reportada pelo UOL: https://economia.uol.com.br/noticias/estadao-conteudo/2026/11/28/vendas-online-na-black-friday-crescem-3-e-movimentam-r-545-bilhoes-aponta-neotrust.amp.htm
- Cartilha oficial Senacon/MJSP publicada em 25/11: comparar preço total, frete, taxas, prazo, reputação e domínio oficial; conferir destinatário Pix/boleto; preservar comprovantes. https://www.gov.br/mj/pt-br/assuntos/noticias/senacon-lanca-cartilha-com-orientacoes-para-compras-seguras-na-black-friday
- Uso permitido nesta rodada: pauta editorial orgânica de comparação de preço total e compra segura. Não foi integrado como feed autenticado, catálogo ou pontuação INT.

## Integridade e ações
- Pagamentos, vendas e comissões confirmadas não foram encontrados no staging; todos os contadores comerciais consultados estão em zero. Isso não prova ausência de vendas fora dos registros acessíveis.
- Uma única escrita foi realizada: probe operacional na branch Neon staging, com read-back confirmado. Nenhuma escrita em Neon produção.
- Nenhum merge, deploy, publicação, anúncio pago, clique, conversão, venda, comissão ou pagamento sintético.
- Wero1Operário e Wero1Elétrico permaneceram intocados.
- Sem promoção para produção; rollback ainda não demonstrado.

## Próximos gates
1. Obter confirmação explícita do workspace Render para revalidar o serviço e o PostgreSQL antigo.
2. Recuperar/migrar o banco e comprovar conexão Render → Neon.
3. Configurar snapshots e demonstrar restauração isolada.
4. Homologar #142 + #143 em staging com identidade segura e endpoints HTTP reais, sem eventos financeiros sintéticos.
5. Integrar adaptador server-side autenticado de parceiros; até lá, INT.1/INT.2 e conversões permanecem bloqueados.
6. Corrigir a conta Instagram, validar publicação orgânica com revisão humana e instrumentar SmartLinks/atribuição.
7. Só então preparar Double Check final e rollback.

**Status final: HOLD.**
