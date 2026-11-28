# PARADIGMA — Iteração 23
Data da inspeção: 2026-11-28 18:18–18:21 BRT
Escopo: Wero1Mercados + Wero1Divulgação. Inspeção read-only de GitHub, Render, Neon e Metricool; sem deploy, merge ou eventos comerciais.

## P0 — Render produção
- Serviço: `wero1mercados`, ID `srv-db2fvq4s728c73cahjq0`, branch `main`, plano Free.
- Auto-deploy: ligado; Health Check Path vazio.
- Deploy Live consultado: 2026-10-23, commit `80018a1c3b4a41d8bb052ddf798b11b10d613afa`.
- Listagem da conta retornou nenhum PostgreSQL.
- Consulta do banco antigo `dpg-db2h93h7lnhs73ev17og-a` retornou 404. A expiração informada em 2026-11-05 já passou.
- Eventos Render entre 2026-11-21 e 2026-11-28: 25 registros retornados, todos `server_failed`, exit code 3; mais recente em 2026-11-27 18:54:24 UTC.
- Métricas de CPU, memória, instâncias, requisições HTTP e latência entre 17:00 e 21:18 UTC de 28/11: séries vazias.
- GET de /health não foi acessível pelo navegador; não há health runtime comprovado.

## P0 — Render staging
- Wero1Mercados staging: `srv-db6k648473hc73dkvk70`, branch `dev/p0-provider-reconciliation-20261012`, auto-deploy off, Health Check Path vazio; último deploy Live 2026-10-13, commit `9a3741d30f18d172b2cacc147427b686100694a4`.
- Wero1Divulgação staging: `srv-db79kdm7bikc73a1rv20`, branch `feat/wero1divulgacao-bootstrap`, auto-deploy off, Health Check Path vazio; último deploy Live 2026-11-25, commit `e07b255cd6dd400ee418a8747ad19446723ce430`.
- GET de /health nos dois stagings não foi acessível pelo navegador. Nenhuma configuração de staging foi alterada.

## P0 — Neon
Produção `long-tooth-35390946`, branch `br-spring-hall-b5ed425u`:
- PostgreSQL 17, branch Ready.
- 0 tabelas públicas, 0 snapshots e schedule de snapshot vazio.
- Quota reset informado: 2026-12-01 00:00 UTC; plano Free v3.
Staging `floral-hat-53843763`, branch `br-autumn-salad-b4cg34pj`:
- PostgreSQL 17, branch Ready.
- 15 tabelas públicas, 0 snapshots e schedule de snapshot vazio.
- Quota reset informado: 2026-12-01 00:00 UTC; plano Free v3.
- `ops_persistence_probe`: 62 registros. Não foi realizada nova escrita nesta iteração.
- O teste de read-back anterior permanece evidência de staging apenas; não prova conexão Render→Neon nem restore.

## P0 — Catálogo e funil staging (SQL read-only)
`product_offers`:
- total 19; active 19; available 0; provider_verified 0; price_brl > 0: 0; commission_brl > 0: 0; source_updated_at nos últimos 7 dias: 0.
`offers`:
- total 20; active 19; price_brl > 0: 0; commission_brl > 0: 0; source_updated_at nos últimos 7 dias: 0; parceiros distintos: 2.
Parceiros: Amazon Brasil ativo; Shopee Brasil inativo.
Funil: clicks 0; conversions 0; affiliate_conversion_ledger 0; affiliate_conversion_audit 0; outbound_action_tokens 0.
Nenhuma oferta está comercialmente elegível.

## P0 — GitHub e testes
Wero1Mercados:
- PR #142 Draft/open/unmerged, HEAD `099fd0c1e3744f42a32f4e8749c81cdfcedc3663`; quatro workflows associados concluídos com success.
- PR #143 Draft/open/unmerged, HEAD `fbad1abd0e769e3045a53bc64d1d29988a2f067a`; quatro workflows concluídos com success: Wero1 campaign checks, P0 Commercial Contract Double Check, PARADIGMA P0 Double Check e P0 Isolated PostgreSQL PG17/PG18.
- PR #143 corrige /ready para exigir database_reachable=true, storage_persistent=true, storage_persistence_verified=true e storage_persistence_status=VERIFIED. Testes offline agora são descobertos pelo unittest.
- CI roda em bancos descartáveis; não prova Render, Neon persistente, backup/restore ou HTTP de runtime.
Wero1Divulgação em Wero1all:
- PR #47 Draft/open/unmerged; dois workflows Double Check concluídos com success. Exige TAG1 > 0 e TAG2 > 0 independentemente.
- PR #50 Draft/open/unmerged; dois workflows Double Check concluídos com success. Expõe ranking como fail-closed sem fonte autorizada.
- PR documental #51 Draft/open/unmerged; workflow PARADIGMA P0 Double Check concluído com success (run 131).

## P1 — Metricool
Brand NeyMareSol, ID 7259526, timezone America/Sao_Paulo:
- Instagram conectado: `neymaresoloficial`; difere do perfil pretendido `neymaresol`.
- Facebook conectado (ID retornado: 102552892426549).
- TikTok conectado: `neymaresoltiktok`.
- Posts agendados de 28/11 18:18 até 06/12 23:59 BRT: nenhum.
- Analytics de posts publicados Facebook, Instagram e SmartLinks entre 21/11 e 28/11: linhas vazias.
- Melhores horários relativos retornados: TikTok quinta 10h (1471), quarta 10h (1432), sexta 10h (1379); Facebook quarta 12h (15834), segunda 10h (15247), terça 10h (14999). Scores relativos, não previsão de vendas.

## P1 — Sinais públicos/editoriais
- Senacon/MJSP, 25/11/2026: recomenda comparar histórico e preço total (frete, taxas e juros), verificar reputação/domínio e beneficiário do Pix/boleto; evitar descontos suspeitos e pressão de urgência. Fonte: https://www.gov.br/secom/pt-br/acompanhe-a-secom/noticias/2026/11/cartilha-do-ministerio-da-justica-e-seguranca-publica-orienta-consumidores-nas-compras-da-black-friday
- Procon-SP, 23/11/2026: monitora preços e reforça orientação contra golpes e ofertas enganosas. Fonte: https://www.procon.sp.gov.br/noticias/
Esses sinais são editoriais e não autenticam produto, oferta, INT.1/INT.2, clique ou conversão.

## Limites e decisão
- /go/ e /out/ não foram chamados no Render antigo: GET/POST poderiam gerar eventos comerciais. A cobertura atual é CI isolado; runtime não homologado.
- Não houve merge, deploy, escrita em Neon, mudança de configuração Render, publicação, anúncio pago, clique, conversão, venda, comissão ou pagamento.
- Wero1Operário e Wero1Elétrico não foram alterados.
- Receita comprovada nesta inspeção: R$ 0,00; nenhuma estimativa foi contabilizada como receita.
- Decisão: HOLD até recuperar/migrar o banco de produção, comprovar backup/restore e identidade do staging, homologar /health, /ready, /go/ e /out/ em runtime isolado, integrar adapter autenticado e demonstrar rollback.
