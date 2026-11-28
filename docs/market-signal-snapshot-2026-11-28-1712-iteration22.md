# PARADIGMA — Iteração 22
**Wero1Mercados + Wero1Divulgação · 28/11/2026 · 17:12 BRT (20:12 UTC)**

## Escopo e segurança
Inspeção read-only de GitHub, Render, Neon e Metricool. Única alteração de código desta iteração foi feita em branch isolada e PR Draft (#143), empilhada sobre a candidata #142. Nenhum merge, deploy, alteração em Render/Neon, publicação, anúncio, clique, conversão, venda, comissão ou pagamento. Wero1Operário e Wero1Elétrico fora do escopo.

## P0 — Render produção Wero1Mercados
- Serviço `srv-db2fvq4s728c73cahjq0`, branch `main`, plano Free, auto-deploy por commit ativo, Health Check Path vazio.
- Listagem do workspace não encontrou nenhum PostgreSQL Render.
- Consulta direta ao banco `dpg-db2h93h7lnhs73ev17og-a` retornou HTTP 404. A expiração informada em 05/11/2026 já passou.
- Os 20 eventos mais recentes retornados no intervalo de 7 dias são `server_failed`; o mais recente é 27/11/2026 18:54:24 UTC, exit code 3.
- Consulta de logs de produção falhou com HTTP 503 do serviço Loki; não tratar como ausência de logs.
- CPU, memória, instâncias, requisições e latência não retornaram séries no intervalo 27/11 20:12 UTC a 28/11 20:12 UTC.
- Tentativas de acesso web a `/health` da produção e `/health`/`/ready` do staging não foram acessíveis pelo cliente. Health HTTP não comprovado.

## P0 — Render staging
### Wero1Mercados staging
- Serviço `srv-db6k648473hc73dkvk70`, branch `dev/p0-provider-reconciliation-20261012`, auto-deploy desligado, Health Check Path vazio.
- Último deploy Live: 13/10/2026 14:32 UTC, commit `9a3741d30f18d172b2cacc147427b686100694a4`.
- Sem eventos recentes, logs vazios e séries de métricas vazias na janela consultada.
- A PR #142 não foi implantada; o serviço continua em branch/commit antigos.

### Wero1Divulgação staging
- Serviço `srv-db79kdm7bikc73a1rv20`, repositório `Neymaresol/Wero1all`, branch `feat/wero1divulgacao-bootstrap`, auto-deploy desligado, Health Check Path vazio.
- Último deploy Live: 25/11/2026 05:24 UTC, commit `e07b255cd6dd400ee418a8747ad19446723ce430`.
- Sem logs ou séries de métricas na janela consultada.
- A aplicação informa `published=0`, `paid_ads_enabled=false`, catálogo e ranking bloqueados até fontes autorizadas server-side.

## P0 — Neon
### Produção
- Projeto `long-tooth-35390946`, branch default `br-spring-hall-b5ed425u`, estado Ready, PostgreSQL 17.
- Zero tabelas públicas, zero snapshots e schedule de snapshots vazio.

### Staging
- Projeto `floral-hat-53843763`, branch default `br-autumn-salad-b4cg34pj`, estado Ready, PostgreSQL 17.
- 15 tabelas públicas.
- SQL read-only retornou: `product_offers=19`, ativas=19, ativas/disponíveis=0, `provider_verified=0`, elegíveis comercialmente=0; `offers=20`; parceiros ativos=1.
- Eventos financeiros/operacionais: cliques=0, conversões=0, ledger=0, auditoria=0, outbound tokens=0.
- `ops_persistence_probe=62`; última gravação observada em 28/11/2026 17:18:00 UTC. A leitura do registro já existente foi confirmada; nenhum probe novo foi criado.
- Snapshots=0 e schedule vazio.
- `quota_reset_at=2026-12-01T00:00:00Z`; isso é reset de quota, não expiração do projeto.

## P0 — GitHub Wero1Mercados
### Main
- SHA de produção: `1b17084ee04c910d19a694bf79dd4f6bb4ea4516`.
- O endpoint `/api/premium/ai-ranking` ainda inclui ofertas ativas mesmo com zero cliques (LEFT JOIN sem HAVING de atividade).
- `/api/tags/trends` também não exige clique recente.
- GET `/go/` grava visita e POST `/out/` não exige token de ação único.

### PR #142 — candidata consolidada
- Draft/open, HEAD `099fd0c1e3744f42a32f4e8749c81cdfcedc3663`, 57 commits à frente de main e 0 atrás.
- CI: 4/4 workflows success; integração PostgreSQL 17 e 18 em bancos descartáveis.
- Código candidato exige clique positivo e recente para ranking consultivo; mantém INT.1/INT.2 vazio até pipeline autenticado; protege prefetch; usa token outbound de uso único; rejeita conversão manual sem adapter autenticado.
- Não foi mesclada nem implantada.

### Novo gap encontrado e PR #143
- No HEAD #142, `p0_readiness.py` retornava HTTP 200 quando o banco estava alcançável mesmo com `storage_persistence_verified=false` e `storage_persistence_status=NOT_VERIFIED`. O teste anterior codificava esse comportamento; isso contradizia o gate de persistência durável.
- PR #143, branch `fix/p0-readiness-durable-proof-20261128-1712`, Draft/open, HEAD `fbad1abd0e769e3045a53bc64d1d29988a2f067a`, empilhada sobre #142.
- Agora `/ready` só retorna 200 com `status=ok`, `database_reachable=True`, `storage_persistent=True`, `storage_persistence_verified=True` e `storage_persistence_status=VERIFIED`. Strings truthy, payloads legados e estados inconsistentes retornam 503.
- Testes convertidos para `unittest.TestCase` e incluídos no workflow PG17/PG18.
- CI da PR #143: 4/4 workflows success, incluindo ambos jobs PostgreSQL 17 e 18.
- PR permanece Draft, sem merge/deploy. O Render Health Check Path deve continuar vazio até existir backup restaurável e prova real de persistência; a rota /ready permanece 503 até esse gate ser satisfeito.

## P1 — Wero1Divulgação
- O branch de staging contém `rank_offers()` com requisito independente `TAG1 > 0` e `TAG2 > 0`; ambas as pontuações não podem ser compensadas por soma positiva.
- Os sinais são caller-supplied e consultivos, não provam INT.1/INT.2.
- `/api/intent/rank` retorna lista vazia enquanto não houver fonte autorizada server-side; `/api/plan` bloqueado sem catálogo autorizado.
- PR #47 (TAG1/TAG2) e PR #50 (status fail-closed) permanecem Draft. Workflows associados retornaram success. Nenhuma publicação foi autorizada.

## P1 — Metricool
- Brand ID `7259526`; Instagram conectado `neymaresoloficial`, diferente do desejado `neymaresol`; Facebook e TikTok conectados.
- Posts agendados de 28/11 a 06/12: 0.
- Facebook analytics: nenhuma linha; Instagram analytics: nenhuma linha; SmartLinks timeline: nenhuma linha. Atribuição por campanha não comprovada.
- TikTok: 25 linhas de posts entre 21, 25 e 27/11; 677 views, 66 likes, 2 comentários, 0 compartilhamentos; alcance não retornado.
- Melhores horários relativos consultados para TikTok: quinta 10h score 1.471; quarta 10h 1.432; sexta 10h 1.379. São scores relativos do Metricool, não previsões nem garantias. Nenhum post foi criado/agendado.

## Sinais públicos/editoriais
- Procon-SP, 23/11/2026: monitoramento de preços desde setembro, fiscalização contra maquiagem de preços e orientação para verificar CNPJ, URL, origem e desconfiar de ofertas muito vantajosas. Pesquisa de hábitos ouviu 585 consumidores. Fonte: https://www.procon.sp.gov.br/black-friday-procon-sp-monitora-precos-e-orienta-consumidores-nesta-semana/
- Folha, 28/11/2026: Black Friday de 27/11 movimentou mais de R$ 5,4 bilhões online (+3% ante 2025), 10,5 milhões de pedidos (+10,5%); gasto médio caiu 5,5% para R$ 519,79. Sinal editorial de compra seletiva, não dado do PARADIGMA. Fonte: https://www1.folha.uol.com.br/mercado/2026/11/black-friday-movimenta-r-54-bi-em-compras-online-alta-de-3-em-relacao-a-2025.shtml

## Integridade financeira
Nenhuma venda, conversão, comissão ou pagamento comprovado nos registros consultados. Não registrar métricas editoriais ou de redes sociais como receita. Nenhuma estimativa foi contabilizada como resultado financeiro.

## Decisão
**HOLD.** A melhoria técnica desta iteração foi corrigir o falso positivo de readiness na PR #143 e tornar o teste executável pelo CI. Produção continua bloqueada por PostgreSQL Render ausente/404, Neon produção vazio, ausência de backup/restore e ausência de homologação HTTP integrada. Não contornar esses bloqueios.
