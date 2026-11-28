# PARADIGMA — Iteração 20 (2026-11-28, 15:11 BRT)

Escopo: Wero1Mercados + Wero1Divulgação. Inspeção read-only de GitHub, Render, Neon e Metricool. Nenhuma publicação, anúncio, clique, conversão, venda ou pagamento criado.

## Decisão

**HOLD — produção não homologada.** A aplicação Render de produção permanece sem banco Render identificado e com falhas de inicialização por resolução DNS do hostname PostgreSQL antigo. O Neon de produção existe e está Ready, mas seu schema public não contém tabelas da aplicação. O staging Neon contém dados e comprovou persistência por um probe operacional anterior; não há snapshots nem schedule de snapshots em nenhum dos projetos.

## P0 — Render produção

Workspace: My Workspace (`tea-dao62kn40ujc73e210eg`).

Serviço `wero1mercados`:
- ID `srv-db2fvq4s728c73cahjq0`, branch `main`, plano Free, Oregon.
- Auto-deploy ligado; Health Check Path vazio; uma instância configurada; serviço não suspenso.
- Último deploy Live: 2026-10-23, commit `80018a1c3b4a41d8bb052ddf798b11b10d613afa`.
- Render não lista instâncias PostgreSQL.
- Banco solicitado `dpg-db2h93h7lnhs73ev17og-a`: não encontrado (404). A expiração informada em 2026-11-05 já passou.
- Eventos mais recentes consultados: 2026-11-27 18:54:24 UTC, `server_failed`, exit code 3.
- Logs confirmam `psycopg.OperationalError: failed to resolve host 'dpg-db2h93h7lnhs73ev17og-a'` e `Application startup failed. Exiting.`.
- Métricas CPU, memória, instâncias, HTTP requests e latência: arrays vazios.
- Tentativas de leitura HTTP de `/health` e `/ready` não foram acessíveis pelo cliente de navegação; portanto health runtime não foi comprovado.

Links: https://dashboard.render.com/web/srv-db2fvq4s728c73cahjq0

## P0 — Render staging

Wero1Mercados staging:
- Serviço `srv-db6k648473hc73dkvk70`, branch `dev/p0-provider-reconciliation-20261012`.
- Auto-deploy desligado; Health Check Path vazio.
- Último deploy Live: 2026-10-13, commit `9a3741d30f18d172b2cacc147427b686100694a4`.
- Eventos e logs consultados em 2026-11-27/28: vazios.

Wero1Divulgação staging:
- Serviço `srv-db79kdm7bikc73a1rv20`, branch `feat/wero1divulgacao-bootstrap`.
- Auto-deploy desligado; Health Check Path vazio.
- Último deploy Live: 2026-11-25, commit `e07b255cd6dd400ee418a8747ad19446723ce430`, build e deploy succeeded.
- Eventos consultados mostram esse deploy; logs de app/request no período consultado: vazios.
- Leitura HTTP de `/health` não foi acessível pelo cliente de navegação.

## P0 — Neon

Produção:
- Projeto `wero1mercados-production`, ID `long-tooth-35390946`, PostgreSQL 17.
- Branch default `br-spring-hall-b5ed425u`, Ready.
- `get_database_tables` e `describe_branch` confirmaram zero tabelas fora dos schemas de sistema; schema `public` vazio.
- Snapshots: 0. Schedule automático: vazio.
- Projeto Free v3; quota reset informada para 2026-12-01. Isso não altera o fato de que o banco Render antigo expirou.

Staging:
- Projeto `wero1mercados-staging`, ID `floral-hat-53843763`, PostgreSQL 17.
- Branch default `br-autumn-salad-b4cg34pj`, Ready, 15 tabelas públicas.
- Snapshots: 0. Schedule automático: vazio.

Consulta SQL read-only de contagens no staging:
- products 19; product_offers 19; offers 20; partners 2.
- clicks 0; conversions 0; affiliate_conversion_ledger 0; affiliate_conversion_audit 0.
- outbound_action_tokens 0; catalog_visits 0; offer_landing_visits 0.
- ops_persistence_probe 62.

Elegibilidade atual de `product_offers`:
- total 19; active 19; available 0; provider_verified 0.
- price_brl > 0: 0; commission_brl > 0: 0.
- source_updated_at nos últimos 7 dias: 0.
- elegíveis com todos os critérios: 0.
- Parceiro associado às 19 ofertas: Amazon Brasil (amazon.com.br), ativo. Nenhuma oferta comercialmente elegível.

Persistência:
- Último probe encontrado por leitura: `paradigma-automation-11-20261128T1718Z-staging`, em 2026-11-28 17:18:00.392 UTC.
- Finalidade registrada: verificação operacional staging write/read-back, sem cliques, conversões, vendas, comissões ou pagamentos.
- Esta iteração não criou um novo probe; apenas consultou a contagem e o último registro. O read-back comprova persistência em staging, não em produção nem conexão Render → Neon.

## P0 — ranking, /go/, /out/ e proveniência

Leitura da `main` do Wero1Mercados:
- SHA `1b17084ee04c910d19a694bf79dd4f6bb4ea4516`.
- `/api/tags/trends` e `/api/premium/ai-ranking` ainda não aplicam o filtro de atividade positiva e recente da candidata.
- `/api/acquisition` ainda usa apenas `HAVING COUNT(c.id) > 0`, sem janela de 7 dias.
- GET `/go/{offer_id}` registra `offer_landing_visits`.
- POST `/out/{offer_id}` insere clique sem token de ação de uso único.
- O endpoint manual de conversão em main chama o bloqueio fail-closed e não aceita conversão manual como prova de parceiro.

PR #137:
- Aberta, Draft, mergeable; HEAD `d49bb705c8500acf4620482f209acc5a6ece4328`.
- Implementa filtro consultivo de clique positivo e recente (7 dias), guard de prefetch/prerender, token outbound curto vinculado à oferta e de uso único, consumo e clique na mesma transação, health que não declara persistência durável por `SELECT 1`.
- Workflows associados ao HEAD consultados: PARADIGMA P0 Double Check, Wero1 campaign checks, P0 Commercial Contract Double Check e PostgreSQL PG17/PG18 — todos concluídos com success.

PR #140:
- Aberta, Draft, mergeable; HEAD `05306f2efe9af0d4fb7d147294a5bcce4c574b09`.
- Mantém `AUTHENTICATED_ADAPTER_AVAILABLE = False`; flag caller-supplied `verified=True` e hash não liberam ingestão sem adapter autenticado.
- Quatro workflows associados ao HEAD — success.

PR #141:
- Aberta, Draft, mergeable; HEAD `3187aea0ac32bfb4ce539c4154ddbc9e70dcbb2e`.
- Faz cards da Werozinha entrarem por `/go/`; endpoint GET legado redireciona sem inserir clique.
- Quatro workflows associados ao HEAD — success.

Os status checks combinados retornaram arrays vazios; a confirmação de CI acima vem dos workflow runs associados aos commits, não do endpoint de status combinado.

Não foram feitos GET /go/ ou POST /out/ no runtime: a versão atualmente implantada de staging é antiga e essas rotas podem gravar visitas/cliques. Os testes automatizados usam bancos PostgreSQL descartáveis; não substituem homologação HTTP em staging.

## P1 — Wero1Divulgação

Código Live de staging no commit `e07b255cd6dd400ee418a8747ad19446723ce430`:
- `rank_offers()` exige TAG1 > 0 e TAG2 > 0 independentemente.
- Os sinais recebidos pelo endpoint são caller-supplied e não autenticam INT.1/INT.2.
- `/api/plan` permanece `BLOCKED_NO_AUTHORIZED_CATALOG_SOURCE`.
- `/api/intent/rank` permanece `BLOCKED_NO_AUTHORIZED_SIGNAL_SOURCE`.
- `publication_enabled=false`, `paid_ads_enabled=false`, campanhas publicadas 0.
- PR #47 continua Draft; o HEAD `e4d47ecdf101b3184db8d8660b02bb2de107873c` também exige TAG1 e TAG2 positivas e tem dois workflows associados concluídos com success. Não foi mesclada nem promovida.

Não foi feita integração de feed/catálogo autorizado nesta iteração.

## P1 — Metricool

Brand NeyMareSol, ID `7259526`, timezone `America/Sao_Paulo`:
- Instagram conectado: `@neymaresoloficial`, diferente do perfil desejado `@neymaresol`.
- Facebook conectado: ID `102552892426549`.
- TikTok conectado: `@neymaresoltiktok`.

Período consultado: 2026-11-21 a 2026-11-28 15:11 BRT.
- Facebook feed posts: rows vazias.
- Instagram feed posts: rows vazias.
- SmartLinks timeline: rows vazias.
- Posts agendados de 28/11 a 05/12: nenhum.
- TikTok evolution: 25 vídeos, 677 views, 66 likes, 2 comentários, 0 compartilhamentos. Linhas diárias retornadas: 21/11 (14 vídeos, 403 views, 43 likes, 2 comentários), 25/11 (2, 113, 12, 0), 27/11 (9, 161, 11, 0). Dados agregados da plataforma; não são tráfego ou vendas atribuídos ao PARADIGMA.
- Atribuição por campanha: sem registros SmartLinks e sem eventos comerciais no Neon staging.

Nenhuma publicação foi criada, agendada ou enviada para revisão.

## Sinais públicos/editoriais

- Senacon/MJSP, 25/11/2026: orientação oficial para pesquisar histórico de preços, comparar valor final com frete/taxas/juros, verificar reputação e domínio oficial, conferir o destinatário do Pix/boleto e evitar falsa urgência. Fonte: https://www.gov.br/secom/pt-br/acompanhe-a-secom/noticias/2026/11/cartilha-do-ministerio-da-justica-e-seguranca-publica-orienta-consumidores-nas-compras-da-black-friday
- Folha, 28/11/2026: parcial da Black Friday de 27/11 reportou R$ 2,70 bilhões nas primeiras 15 horas, +5,6% ano a ano; telefonia, beleza/perfumaria e ar/ventilação tiveram altas, enquanto eletroportáteis, moda e casa/construção recuaram. Fonte: https://www1.folha.uol.com.br/mercado/2026/11/papel-higienico-e-videogames-sao-destaque-em-vendas-na-black-friday.shtml

Esses sinais servem apenas para pauta editorial e pesquisa. Não são catálogo, oferta verificada, INT, clique, conversão, venda ou receita do PARADIGMA.

## Integridade financeira

No Neon staging: clicks 0; conversions 0; ledger 0; audit 0; outbound tokens 0; catalog visits 0; landing visits 0. Vendas, comissões e pagamentos comprovados do motor nesta consulta: nenhum.

## Gates pendentes

1. Recuperar/migrar banco de produção e provar conexão efetiva Render → Neon.
2. Criar e validar backup restaurável e restore isolado, sem custo não autorizado.
3. Confirmar isolamento de produção e staging.
4. Promover PR #137 + #140 + #141 apenas para staging isolado, com revisão integrada e sem alterar main.
5. Configurar health/readiness no Render e homologar /health e /ready.
6. Homologar /go/ e /out/ com procedimento de teste isolado que não gere eventos comerciais em bases reais.
7. Integrar adapter autenticado dos parceiros e fonte server-side autorizada de catálogo/sinais.
8. Corrigir a divergência do Instagram e restabelecer observabilidade de posts/SmartLinks e atribuição.
9. Executar Double Check integrado e demonstrar rollback antes de qualquer promoção.

**Resultado:** nenhuma alteração em produção, nenhum deploy, merge, anúncio, gasto, publicação, clique, conversão, venda, comissão ou pagamento. Nenhuma alteração em Wero1Operário ou Wero1Elétrico. Única alteração planejada nesta iteração: documentação em branch isolada do GitHub.
