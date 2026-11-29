# PARADIGMA — Iteração 25 (2026-11-28 20:10 BRT)

## Resumo executivo

**Decisão: HOLD.** A inspeção foi concluída para GitHub, Neon e Metricool. A inspeção privilegiada do Render não foi concluída: o conector exige que o usuário selecione/confirme o workspace antes de consultar serviços. Não contornei essa exigência.

Nenhum merge, deploy, anúncio, publicação, clique, conversão, venda, comissão ou pagamento foi criado. Wero1Operário e Wero1Elétrico ficaram fora do escopo.

## P0 — Render

- Workspace listado: My Workspace; a seleção não foi confirmada neste run.
- Por segurança, não consultei serviços, eventos, logs ou métricas via API Render.
- Tentativas de abrir os endpoints públicos `/health`, `/ready` do Wero1Mercados e `/api/status` do Wero1Divulgação pela ferramenta web retornaram erro interno de acesso; isso **não** é um status HTTP verificado.
- Banco Render antigo `dpg-db2h93h7lnhs73ev17og-a`: a data de expiração informada, 05/11/2026, já passou, mas seu estado atual não foi revalidado neste run.
- Health, persistência de produção, `/go/` e `/out/`: não comprovados nesta execução.

## P0 — Neon (read-only)

### Produção `long-tooth-35390946`

- PostgreSQL 17; projeto e branch `main` reportados Ready.
- Query read-only em `information_schema.tables` retornou **0 tabelas públicas**.
- Branch: `br-spring-hall-b5ed425u`; logical size 30.957.568 bytes (~29,5 MiB).
- `written_data_bytes`: 0 no período de consumo consultado.
- Snapshots: 0.
- Schedule de snapshots automáticos: vazio.
- Projeto Free v3; reset de quota informado em 01/12/2026 00:00 UTC.

O banco Neon de produção responde à consulta SQL, mas o schema público está vazio. Isso não comprova que Render esteja conectado a ele.

### Staging `floral-hat-53843763`

- PostgreSQL 17; branch `br-autumn-salad-b4cg34pj`, estado Ready.
- 15 tabelas públicas.
- Snapshots: 0; schedule automático: vazio.
- `ops_persistence_probe`: 62 registros; último read-back em 28/11/2026 17:18:00.392 UTC (não foi criada nova probe).
- Quota reset: 01/12/2026 00:00 UTC.

### Catálogo e funil staging

| Indicador | Resultado |
|---|---:|
| `product_offers` | 19 |
| Ativas | 19 |
| Disponíveis | 0 |
| Verificadas pelo provedor | 0 |
| Preço positivo | 0 |
| Comissão positiva | 0 |
| Atualizadas em 7 dias | 0 |
| `offers` | 20 |
| `partners` | 2 |
| Cliques | 0 |
| Conversões | 0 |
| Auditoria de conversões | 0 |
| Ledger de comissões | 0 |
| Tokens outbound | 0 |

Parceiros: Amazon Brasil ativa (19 ofertas); Shopee Brasil inativa (0 ofertas). Nenhuma oferta está comercialmente elegível.

## P0 — GitHub e correções candidatas

### Wero1Mercados

- PR #142: Draft, aberta, sem merge; head `099fd0c1e3744f42a32f4e8749c81cdfcedc3663`; 4 workflows concluídos com success.
- PR #143: Draft, aberta, sem merge; head `fbad1abd0e769e3045a53bc64d1d29988a2f067a`; 4 workflows concluídos com success.

A revisão de código confirmou:
- `filter_int_qualified_offers()` retorna lista INT qualificada vazia enquanto não existir pipeline autenticado de eventos.
- A resposta `offers` usa essa lista qualificada.
- `consultative_offers` é uma lista distinta, baseada em cliques públicos recentes, explicitamente não INT, não vendas e não comissões. Isso ainda exige rótulo claro na interface para não confundir os dois rankings.
- Teste de contrato `test_premium_ranking_separates_int_from_consultative_clicks` verifica a separação.
- PR #143 exige conectividade e prova explícita de persistência/restore antes de `/ready` retornar 200; ausência, strings truthy ou estado contraditório falham fechados.

### Wero1Divulgação

- PR #47: Draft, aberta; 2 workflows success. Exige TAG1 e TAG2 estritamente positivas e independentes.
- PR #50: Draft, aberta; 2 workflows success. Status passa a `registered_fail_closed`, não sugere ranking liberado.

A inspeção do branch implantado anteriormente indicado (`feat/wero1divulgacao-bootstrap`) confirmou no código:
- `rank_offers()` exclui oferta quando TAG1 ou TAG2 é zero.
- `/api/status` mantém publicação desligada, integrações não configuradas, catálogo/ranking bloqueados por fontes autorizadas ausentes.
- O código declara modo staging; a implantação atual não foi confirmada via Render neste run.

### PR documental

- PR #51: Draft, aberta, sem merge; workflow PARADIGMA P0 Double Check concluído com success no commit consultado.
- Status combinados de commits retornaram arrays vazios; o estado CI acima foi verificado pelos workflow runs, não por status check agregado.

## P1 — Metricool

Brand NeyMareSol, ID `7259526`, fuso `America/Sao_Paulo`.

- Instagram conectado: `@neymaresoloficial`; desejado: `@neymaresol` (divergência confirmada).
- Facebook conectado; TikTok `@neymaresoltiktok`.
- Agendamentos entre 28/11 e 05/12: 0.
- Facebook e Instagram: analytics sem linhas no período 21–28/11.
- TikTok: 25 linhas de publicação; totais de métricas retornados: 677 views, 66 likes, 2 comments, 0 shares; alcance, conclusão e tempo de exibição não retornaram valores.

### Melhores horários relativos para 28/11–05/12

- Facebook: quarta 12h (15.834); segunda 10h (15.247); terça 10h (14.999).
- TikTok: quinta 10h (1.471); quarta 10h (1.432); sexta 10h (1.379).
- Instagram: todos os scores consultados são zero — sem recomendação útil.

Scores são relativos, não garantem alcance, tráfego ou vendas. Não criei ou agendei posts.

## Integridade financeira

Nenhuma venda, conversão, comissão ou pagamento foi comprovado nesta execução. A produção não foi reconciliada; portanto, não inferir ausência de vendas fora dos registros acessíveis.

## Próximos gates

1. Confirmar workspace Render para permitir inspeção de serviços, eventos, logs e métricas.
2. Revalidar status do banco Render antigo e health/readiness públicos.
3. Provar conexão Render → Neon e configurar/testar backup-restauração.
4. Homologar PR #142/#143 em staging isolado, incluindo `/health`, `/ready`, `/go/` e `/out/` sem gerar eventos comerciais.
5. Integrar fontes autenticadas e catálogo verificável.
6. Corrigir Instagram conectado e medir atribuição por campanha.
7. Manter rollback comprovado antes de qualquer promoção.

Nenhuma produção foi alterada.