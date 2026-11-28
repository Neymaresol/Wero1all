# PARADIGMA — Iteração 19
Data: 28/11/2026, 14:11 BRT
Escopo: Wero1Mercados + Wero1Divulgação. Inspeção read-only de Render/GitHub/Metricool e Neon; única escrita operacional é um probe dedicado em Neon staging, sem dados comerciais. Este relatório é documental.

## Decisão
**HOLD — produção não homologada.** A persistência de Neon staging foi comprovada por write/read-back em tabela operacional isolada. Isso não comprova a ligação Render → Neon, persistência em produção, backup restaurável ou saúde HTTP.

## P0 — Render produção
- Workspace confirmado: `My Workspace`.
- Serviço `wero1mercados`, ID `srv-db2fvq4s728c73cahjq0`, branch `main`, plano Free, Oregon, 1 instância configurada, não suspenso, auto-deploy por commit ativo.
- Health Check Path vazio; último deploy Live retornado em 23/10/2026, commit `80018a1c3b4a41d8bb052ddf798b11b10d613afa`.
- `list_postgres_instances`: nenhum PostgreSQL encontrado.
- Consulta direta ao ID `dpg-db2h93h7lnhs73ev17og-a`: HTTP 404 / not found. A expiração informada em 05/11/2026 já passou.
- Eventos: 20 eventos na página mais recente, todos `server_failed` com `nonZeroExit=3`; último em 27/11/2026 18:54 UTC. Há cursor para eventos mais antigos.
- Logs de aplicação/requisição entre 28/11 16:00–17:15 UTC: 0 linhas.
- Logs de 27/11 18:43–18:54 UTC mostram repetidas falhas de startup: `psycopg.OperationalError: failed to resolve host 'dpg-db2h93h7lnhs73ev17og-a'`, originadas em `startup → init_db → psycopg.connect`, seguidas de `Application startup failed. Exiting.`
- CPU, memória, instâncias, HTTP requests e latência na mesma janela: séries vazias.
- Tentativas HTTP de `/health` em produção e nos dois serviços de staging não foram acessíveis pelo navegador desta execução. Health runtime não comprovado.

## P0 — Render staging
- Wero1Mercados staging: `srv-db6k648473hc73dkvk70`, branch `dev/p0-provider-reconciliation-20261012`, auto-deploy desligado, Health Check Path vazio. Último deploy Live: 13/10/2026, commit `9a3741d30f18d172b2cacc147427b686100694a4` — anterior à candidata #137.
- Wero1Divulgação staging: `srv-db79kdm7bikc73a1rv20`, branch `feat/wero1divulgacao-bootstrap`, auto-deploy desligado, Health Check Path vazio. Último deploy Live: 25/11/2026, commit `e07b255cd6dd400ee418a8747ad19446723ce430`.
- Logs Wero1Divulgação staging na janela consultada: 0 linhas.
- Nenhum deploy, variável, serviço ou configuração Render foi alterado.

## P0 — Neon produção
- Projeto `wero1mercados-production`, ID `long-tooth-35390946`; branch default `br-spring-hall-b5ed425u`, estado Ready, PostgreSQL 17.
- `get_database_tables`: 0 tabelas/views de aplicação fora dos schemas de sistema.
- Snapshots: 0.
- SQL/branch disponíveis não comprovam vínculo da aplicação Render com este projeto nem persistência comercial.

## P0 — Neon staging e prova write/read-back
- Projeto `wero1mercados-staging`, ID `floral-hat-53843763`; branch default `br-autumn-salad-b4cg34pj`, estado Ready, PostgreSQL 17; 15 tabelas públicas.
- Contagens read-only: `product_offers=19`, `offers=20`, `partners=2`, `products=19`, `categories=12`, `ops_persistence_probe=62`.
- Qualidade de `product_offers`: 19 ativas; 0 disponíveis; 0 `provider_verified`; 0 com preço positivo; 0 com comissão positiva; 0 atualizadas nos últimos 7 dias.
- Eventos comerciais: `clicks=0`, `conversions=0`, `outbound_action_tokens=0`, auditoria=0, ledger=0, visitas de catálogo=0, visitas de landing=0.
- Probe novo: `paradigma-automation-11-20261128T1718Z-staging`; inserido em `ops_persistence_probe` com propósito explicitamente operacional, sem clique/conversão/venda/comissão/pagamento. Leitura posterior retornou a mesma chave, timestamp e propósito. Total passou de 61 para 62.
- Snapshots: 0; schedule automático: vazio. Nenhum backup ou restore foi criado.
- Resultado: persistência SQL staging confirmada por write/read-back dedicado. Não é prova de persistência do serviço Render nem de recuperação/backup.

## P0 — GitHub e ranking
- Main `Neymaresol/wero1mercados`, `main.py` SHA `1b17084ee04c910d19a694bf79dd4f6bb4ea4516`.
- Na main, `/api/tags/trends` não filtra `COUNT(c.id)>0` nem recência; `/api/premium/ai-ranking` também admite ofertas com zero cliques.
- Main antiga: GET `/go/{offer_id}` grava visita; POST `/out/{offer_id}` grava clique sem token de uso único; rota GET legada `/campanha/werozinha/amazon/{offer_id}` grava clique.
- PR #137: aberta, Draft, mergeable, HEAD `d49bb705c8500acf4620482f209acc5a6ece4328`. Código candidato filtra ranking consultivo para clique positivo e recente (7 dias), separa INT do clique, mantém lista INT qualificada vazia sem eventos autenticados, adiciona guard de prefetch e token curto/vinculado/uso único para `/out/`. Os 4 workflows do HEAD consultados concluíram `success`.
- PR #140: aberta, Draft, HEAD `05306f2efe9af0d4fb7d147294a5bcce4c574b09`; 4 workflows `success`. `AUTHENTICATED_ADAPTER_AVAILABLE=False`; conversões seguem bloqueadas sem adapter autenticado de parceiro.
- PR #141: aberta, Draft, HEAD `3187aea0ac32bfb4ce539c4154ddbc9e70dcbb2e`; 4 workflows `success`. A rota legada candidata redireciona sem registrar clique e os cards passam pelo landing protegido.
- As PRs permanecem Draft; nenhuma foi mesclada ou implantada. CI não equivale a homologação HTTP.
- Não foram chamados GET `/go/` nem POST `/out/` para evitar gravações de visitas/cliques na versão antiga implantada.

## P0/P1 — Wero1Divulgação
- Código em `feat/wero1divulgacao-bootstrap`: `intent.py` SHA `24d320cc2be6006d628e0d7e6832b924fca5ca63`; exige TAG1 > 0 e TAG2 > 0 independentemente no ranking consultivo.
- `app.py` SHA `2ac22c6f751daf4fcf49db1367d62afd0dbc79c0`: API de ranking permanece fail-closed até fonte server-side autorizada; publicação e anúncios pagos desativados; planner bloqueado sem catálogo autorizado.
- Sinais públicos/caller-supplied não são INT.1/INT.2. Não há adapter autenticado de catálogo/sinais.

## P1 — Metricool
- Marca NeyMareSol, ID `7259526`, timezone `America/Sao_Paulo`.
- Instagram conectado `@neymaresoloficial`, diferente do desejado `@neymaresol`; Facebook conectado ID `102552892426549`; TikTok conectado `@neymaresoltiktok`.
- Posts agendados de 28/11 14h a 05/12 23:59: nenhum.
- Analytics 21–28/11: Facebook posts `rows=[]`; Instagram posts `rows=[]`; SmartLinks timeline `rows=[]`.
- TikTok: 25 vídeos, 677 views, 66 likes, 2 comentários, 0 compartilhamentos; reach não retornado.
- Melhores horários relativos na semana 29/11–05/12: Facebook quarta 12h (15.834); TikTok quinta 10h (1.471). São scores de horário, não previsão de venda.
- Nenhuma publicação, agendamento, anúncio ou gasto foi criado. Atribuição por campanha não comprovada.

## Sinais públicos — apenas pauta editorial
- Folha, 28/11/2026: e-commerce movimentou R$ 2,70 bilhões nas primeiras 15 horas da Black Friday, alta de 5,6% ante 2025; telefonia, beleza/perfumaria e ar/ventilação tiveram altas; eletroportáteis, moda e casa/construção recuaram. Fonte: https://www1.folha.uol.com.br/mercado/2026/11/papel-higienico-e-videogames-sao-destaque-em-vendas-na-black-friday.shtml
- Senacon/MJSP, 25/11/2026: cartilha recomenda verificar histórico de preços, preço total, reputação/URL, frete, juros e beneficiário do pagamento. Fonte: https://www.gov.br/mj/pt-br/assuntos/noticias/senacon-lanca-cartilha-com-orientacoes-para-compras-seguras-na-black-friday
- Estes sinais agregados não provam oferta, disponibilidade, comissão ou venda do PARADIGMA; não foram importados como INT.

## Integridade financeira
Vendas comprovadas: 0. Conversões: 0. Comissões: R$ 0,00. Pagamentos: R$ 0,00. Nenhuma estimativa foi tratada como receita.

## Próximos gates
1. Recuperar/migrar PostgreSQL de produção e provar o vínculo Render → Neon.
2. Provar isolamento de staging, backup restaurável e restore isolado.
3. Implantar a candidata #137 somente em staging isolado e homologar health/readiness por HTTP.
4. Homologar `/go/` e `/out/` em banco descartável ou staging dedicado, sem eventos comerciais.
5. Integrar adapter de parceiro com autenticação de origem/conta, assinatura/credencial, idempotência e proteção contra replay.
6. Consolidar PRs, Double Check integrado e rollback comprovado antes de qualquer promoção.
7. P2 visual e escala permanecem adiados.

Nenhuma alteração em Wero1Operário ou Wero1Elétrico. Nenhum merge, deploy, anúncio, gasto, publicação, clique, conversão ou venda foi criado nesta rodada.