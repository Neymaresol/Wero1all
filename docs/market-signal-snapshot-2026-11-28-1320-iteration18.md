# PARADIGMA — Iteração 18
Data: 28/11/2026 (BRT)
Escopo: Wero1Mercados + Wero1Divulgação. Inspeção read-only, exceto esta documentação em branch isolada.

## Resultado
HOLD mantido. Não há evidência suficiente para promover produção. A única escrita desta execução é este relatório na branch documental `docs/market-signal-snapshot-2026-11-24`.

## Render — produção
- Workspace confirmado: My Workspace (`tea-dao62kn40ujc73e210eg`).
- Serviço `wero1mercados`: `srv-db2fvq4s728c73cahjq0`, branch `main`, plano Free, Oregon, 1 instância configurada, auto-deploy ativo, Health Check Path vazio.
- Nenhuma instância PostgreSQL encontrada na conta Render.
- O banco antigo `dpg-db2h93h7lnhs73ev17og-a` não aparece na lista; a expiração informada em 05/11/2026 já passou.
- Último deploy Live retornado: 23/10/2026, commit `80018a1c3b4a41d8bb052ddf798b11b10d613afa`.
- Eventos recentes: 20 `server_failed` na primeira página, todos com exit code 3; cursor indica mais histórico.
- Logs de aplicação/requisição na janela 15:16–16:16 UTC de 28/11: vazios.
- CPU, memória, instâncias, HTTP requests e latência na mesma janela: séries vazias.
- Tentativas de abertura HTTP de health/readiness não foram acessíveis; health runtime não comprovado.

## Render — staging
- Wero1Mercados staging `srv-db6k648473hc73dkvk70`: branch `dev/p0-provider-reconciliation-20261012`, auto-deploy desligado, Health Check Path vazio. Último deploy Live em 13/10/2026, commit `9a3741d30f18d172b2cacc147427b686100694a4`; anterior à candidata PR #137.
- Wero1Divulgação staging `srv-db79kdm7bikc73a1rv20`: branch `feat/wero1divulgacao-bootstrap`, auto-deploy desligado, Health Check Path vazio. Último deploy Live em 25/11/2026, commit `e07b255cd6dd400ee418a8747ad19446723ce430`.
- Nenhuma candidata P0 de Wero1Mercados foi implantada no staging nesta execução.
- HTTP `/health`, `/ready` e `/api/status` não puderam ser validados pelo navegador disponível. Nenhum GET em `/go/` ou POST em `/out/` foi executado para evitar eventos comerciais na versão antiga.

## Neon — produção
- Projeto `wero1mercados-production`, ID `long-tooth-35390946`; branch default `br-spring-hall-b5ed425u`, Ready, PostgreSQL 17.
- Consulta SQL read-only em 28/11 às 16:19:55 UTC confirmou database `neondb`, schema `public`, usuário `neondb_owner`.
- Tabelas públicas base: 0.
- `pg_database_size`: 7.520.256 bytes.
- Snapshots: 0; schedule automático: vazio.
- A consulta SQL confirma conectividade, não comprova vínculo Render → Neon nem persistência comercial recuperável.

## Neon — staging
- Projeto `wero1mercados-staging`, ID `floral-hat-53843763`; branch default `br-autumn-salad-b4cg34pj`, Ready, PostgreSQL 17.
- Tabelas públicas: 15.
- Contagens read-only:
  - `product_offers`: 19; ativas: 19; disponíveis: 0; `provider_verified`: 0; preço positivo: 0; comissão positiva: 0; atualizadas em 7 dias: 0.
  - `offers`: 20; parceiros ativos: 1.
  - `clicks`: 0; `conversions`: 0; `outbound_action_tokens`: 0.
  - auditorias de conversão: 0; ledger: 0; visitas de catálogo: 0; visitas de landing: 0.
  - `ops_persistence_probe`: 61.
- Último probe histórico: `paradigma-auto11-20261128-0011-bst`, 03:13:44 UTC. Propósito gravado: persistência operacional exclusiva de staging, sem evento comercial.
- Snapshots: 0; schedule automático: vazio. Backup restaurável/restore isolado não comprovados.

## GitHub — Wero1Mercados
- Repositório `Neymaresol/wero1mercados`, default branch `main`.
- `main.py` SHA `1b17084ee04c910d19a694bf79dd4f6bb4ea4516`.
- Defeitos confirmados na main:
  - `/api/tags/trends` não exclui ofertas com zero cliques nem cliques antigos.
  - `/api/premium/ai-ranking` não filtra zero cliques; ofertas sem atividade podem entrar.
  - GET `/go/{offer_id}` registra visita.
  - POST `/out/{offer_id}` não exige token de uso único.
- PR #137: aberta, Draft, mergeable, HEAD `d49bb705c8500acf4620482f209acc5a6ece4328`. Corrige ranking consultivo com clique positivo nos últimos 7 dias; separa INT de cliques; adiciona guard de prefetch e token outbound de uso único; health não declara persistência sem write/read-back e restore.
- PR #140: aberta, Draft, HEAD `05306f2efe9af0d4fb7d147294a5bcce4c574b09`; conversões permanecem bloqueadas sem adapter autenticado.
- PR #141: aberta, Draft, HEAD `3187aea0ac32bfb4ce539c4154ddbc9e70dcbb2e`; cards Werozinha usam landing protegida.
- Workflows consultados no HEAD das PRs #137, #140 e #141: 4/4 success em cada. Isso é CI, não homologação runtime.
- PRs #140 e #141 são baseadas no HEAD da #137; stacks continuam não integrados em produção.
- Nenhuma PR foi mesclada.

## GitHub — Wero1Divulgação
- PR #47 aberta, Draft, HEAD `e4d47ecdf101b3184db8d8660b02bb2de107873c`; 2/2 workflows success.
- No commit Live do staging (`e07b255...`), `intent.py` exige TAG1 > 0 e TAG2 > 0 independentemente (blob SHA `24d320cc2be6006d628e0d7e6832b924fca5ca63`).
- No mesmo commit Live, `app.py` mantém o ranking da API fail-closed sem sinais server-side autorizados (blob SHA `2ac22c6f751daf4fcf49db1367d62afd0dbc79c0`), catálogo bloqueado, publicação desativada e anúncios pagos desativados.
- Testes existentes cobrem sinais caller-supplied, catálogo caller-supplied e pontuação zero em qualquer dimensão.
- Não há adapter server-side de catálogo/sinais autenticados. TAG1/TAG2 são consultivos; não são INT.1/INT.2.

## Metricool
- Marca NeyMareSol, ID `7259526`, timezone `America/Sao_Paulo`.
- Instagram conectado: `@neymaresoloficial`; perfil desejado: `@neymaresol`. Divergência confirmada.
- Facebook conectado ID `102552892426549`; TikTok `@neymaresoltiktok`.
- Analytics 21–28/11: Facebook posts `rows=[]`; Instagram posts `rows=[]`; SmartLinks timeline/buttons/images `rows=[]`.
- TikTok: 25 vídeos; 677 views; 66 likes; 2 comentários; 0 compartilhamentos; reach não retornado.
- Posts agendados 28/11–05/12: 0.
- Melhores horários relativos 29/11–05/12: Facebook quarta 12h (15.834), segunda 10h (15.247), terça 10h (14.999); TikTok quinta 10h (1.471), quarta 10h (1.432), quarta 18h (1.386); Instagram todos os scores 0.
- Nenhuma publicação, agendamento, anúncio ou gasto foi criado. Atribuição por campanha não comprovada.

## Sinais públicos recentes — uso editorial, não INT
- Folha, 28/11/2026: e-commerce registrou R$ 2,70 bilhões nas primeiras 15 horas da Black Friday de 27/11 (+5,6% ante 2025); altas em telefonia, beleza/perfumaria e ar/ventilação; quedas em eletroportáteis, moda e casa/construção. Fonte: https://www1.folha.uol.com.br/mercado/2026/11/papel-higienico-e-videogames-sao-destaque-em-vendas-na-black-friday.shtml
- A Tarde, 28/11/2026: dados reportados por plataformas apontam papel higiênico, limpeza doméstica e beleza entre itens procurados em volume; videogames, smartphones, televisores e geladeiras em valor. Fonte: https://atarde.com.br/brasil/black-friday-papel-higienico-lidera-vendas-nas-plataformas-online-1410971
- Estes sinais agregados servem apenas para pauta editorial; não validam produtos do catálogo nem disponibilidade/preço/comissão.

## Integridade financeira
Vendas comprovadas: 0. Conversões: 0. Comissões: R$ 0,00. Pagamentos: R$ 0,00. Nenhuma estimativa foi contabilizada como receita.

## Próximos gates
1. Recuperar/migrar PostgreSQL de produção e provar o vínculo Render → Neon.
2. Provar isolamento entre staging e produção.
3. Configurar e demonstrar backup restaurável e restore isolado.
4. Implantar candidata somente em staging isolado; validar health/readiness por HTTP.
5. Homologar `/go/` e `/out/` com testes isolados, sem criar eventos comerciais em bases reais.
6. Implementar adapter de parceiro com autenticação de origem/conta, assinatura ou credencial, idempotência e proteção contra replay.
7. Consolidar PRs, executar Double Check integrado e provar rollback antes de qualquer promoção.

Nenhuma alteração em Render/Neon, nenhum deploy, merge, publicação ou anúncio. Wero1Operário e Wero1Elétrico permaneceram intocados.
