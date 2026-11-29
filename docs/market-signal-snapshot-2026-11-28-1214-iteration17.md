# PARADIGMA — Iteração 17
**Coleta:** 28/11/2026, 12:14 BRT  
**Escopo:** Wero1Mercados + Wero1Divulgação. Inspeção read-only de Render, Neon, GitHub e Metricool; única escrita desta rodada é este relatório na branch documental da PR #51.

## 🔴 P0 — Render produção

Workspace confirmado: `My Workspace` (`tea-dao62kn40ujc73e210eg`).

Serviço `wero1mercados`:
- ID `srv-db2fvq4s728c73cahjq0`; branch `main`; plano Free; região Oregon.
- Auto-deploy por commit ligado; 1 instância configurada; serviço não suspenso.
- Health Check Path vazio.
- Último deploy Live consultado: `dep-dbdm4oivcj2c7388b7cg`, commit `80018a1c3b4a41d8bb052ddf798b11b10d613afa`, concluído em 23/10/2026 13:34:48 UTC.
- `list_postgres_instances`: nenhum Postgres encontrado.
- Consulta direta ao ID `dpg-db2h93h7lnhs73ev17og-a`: HTTP 404 / not found. A expiração informada em 05/11/2026 já passou.
- Primeira página de eventos: 20 `server_failed`, todos `nonZeroExit=3`; existe cursor. Página seguinte trouxe falhas mais antigas (21, 20, 19/11), portanto 20 não é o total histórico.
- Logs de 27/11, 18:43–18:54 UTC: repetidas falhas `psycopg.OperationalError: failed to resolve host 'dpg-db2h93h7lnhs73ev17og-a'`, seguidas de `Application startup failed. Exiting.`
- Logs de aplicação 28/11, 14:00–15:15 UTC: nenhum registro.
- CPU, memória, instâncias, HTTP request count e latência: séries vazias no mesmo intervalo.
- Abertura HTTP de `/health` e `/ready` não acessível pelo navegador desta execução.

**Conclusão:** serviço configurado, mas health runtime não confirmado; o banco antigo não existe no Render e o hostname configurado falhou em resolução DNS. Não há comprovação de persistência Render em produção.

## 🔴 P0 — Render staging

**Wero1Mercados staging**
- Serviço `srv-db6k648473hc73dkvk70`, branch `dev/p0-provider-reconciliation-20261012`.
- Auto-deploy desligado; Health Check Path vazio.
- Último deploy Live: 13/10/2026, commit `9a3741d30f18d172b2cacc147427b686100694a4`.
- Eventos e logs da janela 28/11 14:00–15:15 UTC: nenhum registro; séries de CPU, memória, instâncias, HTTP e latência vazias.
- A branch implantada é anterior à candidata PR #137.

**Wero1Divulgação staging**
- Serviço `srv-db79kdm7bikc73a1rv20`, branch `feat/wero1divulgacao-bootstrap`.
- Auto-deploy desligado; Health Check Path vazio.
- Último deploy Live: 25/11/2026, commit `e07b255cd6dd400ee418a8747ad19446723ce430`, build/deploy success.
- Logs da janela 28/11 14:00–15:15 UTC: nenhum registro; séries de métricas vazias.
- `/api/status` não acessível pelo navegador desta execução.

Nenhuma alteração de branch, variável, deploy ou configuração Render foi feita. A conexão do serviço de staging ao Neon staging não foi provada por fingerprint de identidade.

## 🔴 P0 — Neon: SQL e persistência

**Produção — projeto `wero1mercados-production`**
- Project ID `long-tooth-35390946`; branch `br-spring-hall-b5ed425u`, estado Ready, PostgreSQL 17.
- Consulta SQL read-only retornou `current_database=neondb`, `current_schema=public`.
- Tabelas/views fora dos schemas de sistema: 0.
- Snapshots: 0; schedule automático: vazio.

**Staging — projeto `wero1mercados-staging`**
- Project ID `floral-hat-53843763`; branch `br-autumn-salad-b4cg34pj`, estado Ready, PostgreSQL 17.
- 15 tabelas públicas.

Contagens SQL read-only:
| Tabela/indicador | Linhas |
|---|---:|
| product_offers | 19 |
| offers | 20 |
| partners | 2 |
| products | 19 |
| categories | 12 |
| ops_persistence_probe | 61 |
| outbound_action_tokens | 0 |
| clicks | 0 |
| conversions | 0 |
| affiliate_conversion_audit | 0 |
| affiliate_conversion_ledger | 0 |
| catalog_visits | 0 |
| offer_landing_visits | 0 |

Elegibilidade de `product_offers`: 19 ativas; 0 disponíveis; 0 `provider_verified`; 0 com preço positivo; 0 com comissão positiva; 0 atualizadas nos últimos 7 dias. Parceiros: Amazon Brasil ativa; Shopee Brasil inativa.

Último probe histórico: `paradigma-auto11-20261128-0011-bst`, 03:13:44 UTC (00:13:44 BRT), descrito como persistência operacional exclusiva de staging, sem evento comercial. Nenhum probe novo foi gravado nesta execução.

Staging tem dados operacionais persistidos por SQL; isso não prova backup restaurável. Snapshots: 0; schedule automático: vazio. Nenhum backup/restore foi criado ou executado.

## 🛡️ P0 — GitHub, ranking e conversões

**Main Wero1Mercados**
- Repositório `Neymaresol/wero1mercados`; arquivo `main.py` blob SHA `1b17084ee04c910d19a694bf79dd4f6bb4ea4516`.
- `/api/tags/trends` agrega ofertas ativas com `LEFT JOIN clicks`, mas não tem `HAVING COUNT(c.id)>0` nem recência. Portanto, ofertas com zero cliques podem aparecer.
- `/api/premium/ai-ranking` também ordena por cliques de 7 dias e total, mas não filtra `tracked_clicks=0`; ofertas sem cliques podem ocupar o ranking.
- O GET `/go/{offer_id}` na main grava visita. O POST `/out/{offer_id}` na main registra clique sem token de uso único. Não foram chamados para evitar evento comercial.

**Candidatas isoladas**
- PR #137, HEAD `d49bb705c8500acf4620482f209acc5a6ece4328`, Draft/open. O candidato adiciona filtros `COUNT(c.id)>0` e clique nos últimos 7 dias, guard de prefetch, token curto/por oferta/uso único no `/out/`, consumo e inserção de clique na mesma transação, e health que distingue reachability de persistência não verificada.
- O token protege contra replay/submissão cruzada; não prova visita humana nem INT.1/INT.2.
- PR #140, HEAD `05306f2efe9af0d4fb7d147294a5bcce4c574b09`, mantém `AUTHENTICATED_ADAPTER_AVAILABLE=False`; `verified=True` e hash correto não liberam conversões sem adapter autenticado.
- PR #141, HEAD `3187aea0ac32bfb4ce539c4154ddbc9e70dcbb2e`, encaminha cards da Werozinha para `/go/` e mantém o legado como redirecionamento sem clique.
- PR #138, HEAD `8e3b351afc8c357ce8866789c32b3d3c7ef1ef86`, adiciona guard de fingerprint de banco para bootstrap de staging.
- PR #139, HEAD `0cd32771a37f20a68d836914e4eea252b4a8cbf5`, exige fingerprint HMAC-SHA256 completo.

GitHub Actions consultado diretamente: 4 workflows concluídos com success em cada uma das PRs #137, #138, #139, #140 e #141. Os runs incluem PARADIGMA P0 Double Check, Wero1 campaign checks, P0 Commercial Contract e PostgreSQL PG17/PG18. PRs permanecem Draft; os stacks não formam ainda um único HEAD integrado e homologado. Nenhuma PR foi mesclada.

**Wero1Divulgação**
- Deploy Live de staging `e07b255cd6dd400ee418a8747ad19446723ce430`.
- `intent.py` nesse commit exige TAG1>0 e TAG2>0 independentemente; blob SHA `24d320cc2be6006d628e0d7e6832b924fca5ca63`.
- `app.py` mantém `publication_enabled=false`, `paid_ads_enabled=false`, integração não configurada e planner bloqueado por ausência de catálogo autorizado server-side.
- PR #47 e PR #50 permanecem Draft; dois workflows success em cada PR.
- TAG1/TAG2 são sinais consultivos não autenticados; não são INT.1/INT.2.

## 🟠 P1 — Metricool

Marca `NeyMareSol`, ID `7259526`, timezone `America/Sao_Paulo`.
- Instagram conectado: `@neymaresoloficial`; perfil desejado: `@neymaresol` — divergência confirmada.
- Facebook conectado (ID `102552892426549`); TikTok conectado `@neymaresoltiktok`.
- Posts agendados de 28/11 a 05/12: 0.
- Facebook posts 21–28/11: consulta retornou `rows=[]`.
- Instagram posts 21–28/11: `rows=[]`.
- SmartLinks timeline, buttons e images: `rows=[]`; atribuição por campanha não demonstrada.
- TikTok 21–28/11: 25 vídeos, 677 views, 66 likes, 2 comentários, 0 compartilhamentos. Reach veio ausente/nulo nos registros.
- Melhores horários relativos 29/11–05/12: Facebook quarta 12h (15.834), quarta 10h (15.528), segunda 10h (15.247); TikTok quinta 10h (1.471), quarta 10h (1.432), quarta 18h (1.386); Instagram todos os scores 0.
- Nenhuma publicação foi criada/agendada; nenhum anúncio ou gasto.

## 🟠 Sinais públicos para pauta orgânica (não importados como oferta/INT)

1. Senacon/MJSP, cartilha publicada em 25/11/2026: comparar histórico e preço total (frete, taxas e juros), verificar reputação e URL oficial, conferir destinatário Pix/boleto, evitar falsa urgência e guardar comprovantes. Fonte: https://www.gov.br/secom/pt-br/acompanhe-a-secom/noticias/2026/11/cartilha-do-ministerio-da-justica-e-seguranca-publica-orienta-consumidores-nas-compras-da-black-friday
2. Folha, 27/11/2026, citando levantamento Confi/Neotrust: R$ 2,70 bi nas primeiras 15 horas da Black Friday (+5,6% ano a ano); 26/11 antecipado R$ 2,94 bi (+16,1%). Altas reportadas: telefonia +14,7%, beleza/perfumaria +13,4%, ar/ventilação +10,7%; quedas: eletroportáteis -16,1%, moda/acessórios -7,6%, casa/construção -5,2%. São sinais agregados de mercado, não vendas PARADIGMA nem disponibilidade de produtos do catálogo. Fonte: https://www1.folha.uol.com.br/mercado/2026/11/papel-higienico-e-videogames-sao-destaque-em-vendas-na-black-friday.shtml

Pauta sugerida: “Antes do clique: preço total, histórico, vendedor/domínio e beneficiário do pagamento”. Não publicada.

## Integridade financeira e segurança

No Neon staging: 0 cliques, 0 conversões, 0 tokens outbound, 0 auditorias e 0 lançamentos de ledger. Vendas/comissões/pagamentos comprovados nesta rodada: nenhum. Nenhuma estimativa foi tratada como receita.

Nenhuma escrita em Render ou Neon; nenhum deploy, merge, clique, conversão, venda, comissão, pagamento, publicação ou gasto. Wero1Operário e Wero1Elétrico não foram alterados.

## Gatilhos obrigatórios antes de promoção

1. Recuperar ou migrar PostgreSQL de produção e confirmar a configuração efetiva da aplicação.
2. Provar fingerprint Render staging → Neon staging; não implantar candidato sem isolamento.
3. Comprovar backup e restore isolado.
4. Implantar somente em staging isolado e validar `/health`, `/ready`, `/go/` e `/out/` por testes sem eventos comerciais.
5. Integrar adapter real de parceiro com autenticação de origem/conta, assinatura ou credencial, idempotência e proteção contra replay.
6. Consolidar stacks das PRs, Double Check integrado e rollback comprovado.
7. Só então reavaliar produção. P2 visual/escala permanece adiado.

**Decisão: HOLD.** A única escrita desta iteração é documentação nesta branch isolada.
