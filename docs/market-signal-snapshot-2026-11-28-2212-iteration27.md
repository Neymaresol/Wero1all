# PARADIGMA — Iteração 27 (2026-11-28 22:12 BRT)

## Resumo executivo

**Decisão: HOLD.** Foram inspecionados GitHub, Neon e Metricool. A inspeção privilegiada do Render ficou bloqueada porque o conector listou `My Workspace`, mas informou que nenhum workspace está selecionado e exige confirmação explícita do usuário antes de consultar recursos. Não selecionei o workspace por conta própria.

Nenhum merge, deploy, escrita no Neon, anúncio, publicação, clique, conversão, venda, comissão ou pagamento foi criado. Wero1Operário e Wero1Elétrico permaneceram fora do escopo.

## P0 — Render

- Workspace listado: `My Workspace`; a sessão não o tem selecionado.
- Não consultei serviços, PostgreSQL, deploys, eventos, logs ou métricas via API Render nesta execução.
- Banco Render informado: `dpg-db2h93h7lnhs73ev17og-a`.
- A data de expiração informada, 2026-11-05, já passou. O estado atual do recurso não foi revalidado nesta execução.
- A iteração anterior (28/11, aproximadamente 21:15–21:23 BRT) registrou 404 para o banco e falhas de inicialização do serviço; isso é evidência anterior, não uma nova leitura Render deste ciclo.
- `/health`, `/ready`, `/go/` e `/out/` em runtime Render: não verificados neste ciclo.

**Bloqueio:** confirmação explícita do workspace Render necessária para retomar a inspeção.

## P0 — Neon

### Produção — `wero1mercados-production`

- Projeto: `long-tooth-35390946`.
- PostgreSQL 17; branch `main` em estado `ready`.
- `public`: zero tabelas.
- Snapshots: zero.
- Schedule automático de snapshots: vazio.
- Quota reset informada: 2026-12-01 00:00 UTC.
- O projeto/branch responde às consultas de metadados, mas não contém schema comercial público.

### Staging — `wero1mercados-staging`

- Projeto: `floral-hat-53843763`.
- PostgreSQL 17; branch `main` em estado `ready`.
- 15 tabelas públicas: `affiliate_conversion_audit`, `affiliate_conversion_ledger`, `catalog_visits`, `categories`, `clicks`, `conversions`, `offer_landing_visits`, `offers`, `ops_persistence_probe`, `outbound_action_tokens`, `partners`, `premium_change_log`, `premium_settings`, `product_offers`, `products`.
- `ops_persistence_probe`: 62 registros; último `checked_at`: 2026-11-28 17:18:00.392 UTC.
- Snapshots: zero.
- Schedule automático de snapshots: vazio.
- Quota reset informada: 2026-12-01 00:00 UTC.

### Catálogo e parceiros — staging

Consulta SQL read-only, usando os nomes reais das colunas confirmados por introspecção de schema:

| Indicador | Resultado |
|---|---:|
| `product_offers` | 19 |
| Ativas | 19 |
| Disponíveis | 0 |
| Verificadas pelo provedor | 0 |
| Com `price_brl > 0` | 0 |
| Com `commission_brl > 0` | 0 |
| Com `source_updated_at` nos últimos 7 dias | 0 |
| `offers` | 20 |
| Parceiros | 2 |
| Cliques | 0 |
| Conversões | 0 |
| Ledger de comissões | 0 |
| Auditoria de conversões | 0 |
| Tokens outbound | 0 |

Parceiros: Amazon Brasil ativa; Shopee Brasil inativa.

**Ofertas comercialmente elegíveis: zero.** Persistência de staging tem histórico de read-back, mas backup/restauração e conexão Render → Neon não estão comprovados.

## P0 — GitHub: defeitos confirmados e candidatas

### Wero1Mercados

**`main` ainda contém o defeito de ranking:** `/api/tags/trends` faz `LEFT JOIN clicks`, agrupa ofertas ativas e ordena por `COUNT(c.id)`, sem `HAVING` para exigir clique positivo e recente. Portanto, ofertas sem cliques podem aparecer no resultado consultivo.

- PR [#142](https://github.com/Neymaresol/wero1mercados/pull/142), Draft, aberta, sem merge; HEAD `099fd0c1e3744f42a32f4e8749c81cdfcedc3663`.
- A candidata adiciona `HAVING COUNT(c.id) > 0` e exige ao menos um clique nos últimos sete dias.
- INT.1/INT.2 continua explicitamente bloqueado: `filter_int_qualified_offers()` retorna lista vazia enquanto não houver pipeline de eventos autenticado e persistido.
- Conversão manual continua rejeitada: token administrativo não autentica proveniência do parceiro.
- `/go/{offer_id}` inclui proteção contra prefetch e emite token curto, vinculado à oferta.
- `/out/{offer_id}` consome token de uso único e registra clique atomicamente; replay, token expirado ou token de outra oferta são rejeitados.
- O token reduz CSRF/replay, mas **não prova humanidade nem intenção autenticada do parceiro**.

PR [#143](https://github.com/Neymaresol/wero1mercados/pull/143), Draft, aberta, sem merge; HEAD `fbad1abd0e769e3045a53bc64d1d29988a2f067a`, empilhada sobre #142.

- `/ready` retorna 200 somente quando status, conectividade, persistência durável, verificação independente e estado `VERIFIED` são explicitamente verdadeiros.
- Ausência, inconsistência ou strings truthy em vez de booleanos resultam em 503.
- O arquivo de testes cobre banco acessível sem prova de restore, conectividade falsa, payload legado e valores inconsistentes.

Workflows consultados por commit:
- PR #142: 4/4 concluídos com `success`.
- PR #143: 4/4 concluídos com `success`.

São testes CI isolados, não prova de runtime Render, identidade do banco staging, backup restaurável ou comportamento HTTP implantado.

### Boundary review — rotas comerciais em `main`

A comparação estática de `main.py` em `main` com a candidata #142 confirmou mais três diferenças operacionais:

- `GET /go/{offer_id}` na base registra visita no carregamento, sem a proteção contra prefetch presente na candidata.
- `POST /out/{offer_id}` na base grava clique com `channel`/`campaign` fornecidos na requisição, sem token vinculado, uso único ou consumo atômico. A candidata exige token de landing, oferta vinculada, validade de 10 minutos e rejeita replay.
- A rota GET legada de campanha Amazon na base grava clique durante o GET; a candidata redireciona para `/go/` e não registra clique até a ação explícita.

A proveniência de conversão manual já está fail-closed em `main`: `p0_conversion_gate.reject_unverified_manual_conversion()` sempre rejeita ingestão manual; um bearer administrativo não substitui prova autenticada do parceiro. O adaptador oficial exige objeto de proveniência verificado e identidade de parceiro correspondente.

Essas são constatações de código. Não foram feitos requests às rotas, pois o runtime Render não está liberado e as rotas de saída podem criar eventos de clique.

### Wero1Divulgação

A branch-base da PR #47 ainda usa `tag1 + tag2 == 0` como único filtro, permitindo a entrada de oferta com apenas um dos sinais positivo.

- PR [#47](https://github.com/Neymaresol/Wero1all/pull/47), Draft, aberta, sem merge; HEAD `e4d47ecdf101b3184db8d8660b02bb2de107873c`.
- A candidata exige `tag1_score > 0` **e** `tag2_score > 0` independentemente.
- Workflows: 2/2 `success`.

PR [#50](https://github.com/Neymaresol/Wero1all/pull/50), Draft, aberta, sem merge; HEAD `b8203686def6e9036a19425f7dec135b0d0cb6f5`.

- Status de ranking explicitamente `registered_fail_closed`, sem sugerir liberação comercial.
- Workflows: 2/2 `success`.

Dependências de branch verificadas:
- PR #47 está empilhada sobre #39 → #38 → #37; todas permanecem abertas em Draft. A correção de TAG1/TAG2 não é uma PR independente pronta para merge em `main`.
- PR #50 está empilhada sobre #49 → #45 → #44; todas permanecem abertas em Draft. O ajuste de status depende dessa cadeia.
- As PRs #142/#143 de Wero1Mercados também são sequenciais: #143 usa #142 como base.

Total das quatro candidatas técnicas: **12 workflows concluídos com sucesso**. Nenhuma PR foi mesclada.

### Nota de reconciliação — código do deploy staging Wero1Divulgação

A revisão adicional do commit de staging informado como último deploy Live (`e07b255cd6dd400ee418a8747ad19446723ce430`) mostrou que:

- `wero1divulgacao/intent.py` nesse commit já exige `tag1 > 0` **e** `tag2 > 0` na função consultiva.
- `POST /api/intent/rank` no mesmo commit retorna lista vazia porque `public_queries` e `trending_topics` recebidos no corpo são `caller_supplied_unverified`; o status é `BLOCKED_NO_AUTHORIZED_SIGNAL_SOURCE`.
- `GET /api/status` declara `intent_ranking_endpoint=registered_fail_closed`, `publication_enabled=false`, `paid_ads_enabled=false` e catálogo/planejamento bloqueados sem fonte autorizada.

Isso reconcilia a diferença entre a branch-base antiga da PR #47 e o código do commit implantado em staging: a função de pontuação no deploy já tem o filtro independente, mas o endpoint continua fechado por falta de proveniência server-side. É uma inspeção estática do commit, não um teste HTTP atual do Render.

## P1 — Metricool

Brand ID `7259526`, label `NeyMareSol`, timezone `America/Sao_Paulo`.

Conexões verificadas:
- Facebook: ID `102552892426549`.
- Instagram conectado: `@neymaresoloficial`.
- Instagram desejado: `@neymaresol` — divergência confirmada.
- TikTok: `@neymaresoltiktok`.

Período analítico: 2026-11-21 a 2026-11-28.

| Canal | Linhas de analytics |
|---|---:|
| Facebook posts | 0 |
| Instagram posts | 0 |
| SmartLinks timeline | 0 |

TikTok: 25 vídeos em três dias com dados, 677 visualizações, 66 likes, 2 comentários e 0 compartilhamentos. Esses números são analytics da conta, não tráfego ou vendas PARADIGMA.

Posts agendados entre 28/11 e 06/12: zero.

Melhores horários relativos consultados para 29/11–05/12:
- Facebook: quarta 12h (15.834), segunda 10h (15.247), terça 10h (14.999).
- TikTok: quinta 10h (1.471), quarta 10h (1.432), sexta 10h (1.379).
- Instagram: todos os scores retornados foram zero; não há recomendação utilizável.

Scores são valores relativos do Metricool, não previsões de alcance ou vendas. Nenhuma publicação foi criada, agendada ou impulsionada. Atribuição por campanha permanece sem evidência.

## P1 — Sinais públicos/autorizados para conteúdo editorial

1. **Senacon/MJSP, 25/11/2026:** cartilha “Black Friday nas compras on-line”. Orienta comparar preço final com frete, taxas e juros; verificar reputação, domínio e destinatário do Pix/boleto; desconfiar de falsa urgência; guardar anúncios e comprovantes. Fonte: https://www.gov.br/mj/pt-br/assuntos/noticias/senacon-lanca-cartilha-com-orientacoes-para-compras-seguras-na-black-friday/
2. **Senacon/MJSP, 18/11/2026:** notificações preventivas a Amazon, Mercado Livre, TikTok Shop, Shopee, Temu e IDV sobre proteção do consumidor, publicidade patrocinada/afiliada, descontos artificiais, vendedores terceiros e pós-venda. Fonte: https://www.gov.br/mj/pt-br/assuntos/noticias/senacon-notifica-plataformas-e-varejistas-para-prevenir-problemas-durante-a-black-friday/
3. **Procon-SP, 25/11/2026:** pesquisa comportamental com 585 participantes; 69,85% dos consumidores pesquisados disseram já ter se sentido enganados em compras da Black Friday. Preço final, percentual de desconto e confiança na loja/site aparecem como fatores importantes. Fonte: https://www.procon.sp.gov.br/black-friday-procon-sp-lanca-consulta-virtual-para-entender-habitos-dos-consumidores/

Uso permitido nesta fase: pauta editorial orgânica sobre comparação de preço total, vendedor, frete, publicidade afiliada identificada e prevenção a golpes. Esses sinais não autenticam catálogo, oferta, TAG, INT.1/INT.2 ou conversão e ainda não foram conectados a um adaptador de dados server-side.

## Integridade financeira

Staging: 0 cliques, 0 conversões, 0 ledger e 0 auditorias. Nenhuma venda, comissão ou pagamento foi comprovado nesta execução. Produção não está acessível para reconciliação; ausência de dados não foi tratada como prova de ausência de vendas externas.

## Ações e limites desta iteração

- Inspeção read-only de GitHub, Neon e Metricool.
- Revisão do código-base versus candidatas #142, #143 e #47.
- Confirmação de 12 workflows técnicos aprovados.
- Nenhuma escrita no Neon; nenhuma mudança no Render.
- Nenhum merge, deploy, publicação, anúncio pago ou evento comercial sintético.
- Wero1Operário e Wero1Elétrico não foram alterados.

## Próximos gates

1. Obter confirmação explícita do workspace Render para consultar o serviço e o banco.
2. Revalidar o identificador antigo do PostgreSQL, deploys, eventos, métricas, `/health` e `/ready`.
3. Recuperar/migrar o banco de produção e provar conexão Render → Neon.
4. Configurar snapshots e demonstrar restauração isolada.
5. Provisionar identidade segura do staging e homologar #142 + #143 sem tocar produção.
6. Validar `/go/` e `/out/` em ambiente descartável; não gerar eventos financeiros em produção.
7. Integrar fonte autenticada de conversões e sinais autorizados.
8. Corrigir a conexão Instagram e restabelecer atribuição por campanha.
9. Demonstrar rollback antes de qualquer promoção.

**Decisão final: HOLD.** Otimizações visuais e escala continuam adiadas até a persistência, segurança e atribuição serem comprovadas.
