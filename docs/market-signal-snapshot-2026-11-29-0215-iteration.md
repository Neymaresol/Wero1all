# PARADIGMA — Iteração Wero1Mercados / Wero1Divulgação
**Data:** 29/11/2026, 02:15–02:22 BRT  
**Escopo:** inspeção de produção, persistência staging, segurança comercial, ranking, Metricool e sinais públicos.

## Decisão
**HOLD — nenhuma promoção para produção.** A produção Wero1Mercados segue sem PostgreSQL Render e sem schema comercial no Neon de produção. As correções estão em PRs Draft e CI isolado; não houve homologação HTTP em runtime.

## P0 — Render produção
Workspace confirmado: `My Workspace` (`tea-dao62kn40ujc73e210eg`).

Serviço `wero1mercados`:
- ID `srv-db2fvq4s728c73cahjq0`, branch `main`, plano Free, auto-deploy por commit.
- Health Check Path vazio; não suspenso.
- Último deploy Live consultado: 23/10/2026, commit `80018a1c3b4a41d8bb052ddf798b11b10d613afa`.

Banco `dpg-db2h93h7lnhs73ev17og-a`:
- Inventário Render: nenhum PostgreSQL.
- Consulta direta: HTTP 404.
- A expiração informada em 05/11/2026 já passou; não há instância atual com esse ID.

Eventos entre 28/11 05:15Z e 29/11 05:16Z: cinco `server_failed`, todos exit code 3, entre 23:24Z e 23:34Z de 28/11. Logs mostram `psycopg.OperationalError: failed to resolve host 'dpg-db2h93h7lnhs73ev17og-a'` durante startup, seguido de `Application startup failed. Exiting.`

Métricas de CPU, memória, instâncias, HTTP requests e latência retornaram séries vazias. `/health` e `/ready` não puderam ser consultados pelo verificador web; não foi inferido código HTTP. `/go/` e `/out/` não foram acionados em serviço implantado para evitar gerar visitas, tokens ou cliques.

## P0 — Neon produção e staging
Projetos:
- Produção `long-tooth-35390946`, branch `br-spring-hall-b5ed425u`, Ready, PostgreSQL 17.
- Staging `floral-hat-53843763`, branch `br-autumn-salad-b4cg34pj`, Ready, PostgreSQL 17.

Produção:
- `information_schema.tables` confirmou zero tabelas-base em `public`.
- Snapshots: 0; schedule automático: vazio.
- Reset de quota informado: 01/12/2026 00:00 UTC (não é expiração).

Staging:
- 15 tabelas públicas.
- `ops_persistence_probe`: 64 registros antes desta iteração.
- Probe não comercial inserido e lido de volta com sucesso:
  - ID `paradigma-auto-11-20261129T0215-BRT-staging`
  - `checked_at=2026-11-29T05:20:55.305Z`
  - propósito: verificação de persistência, sem evento comercial.
- A leitura posterior encontrou exatamente o mesmo ID e timestamp. Contagem esperada após a inserção: 65.
- Metadado Neon `written_data_bytes` permaneceu 0 apesar do read-back SQL; não usar esse contador como substituto da leitura transacional.

Catálogo staging:
- 20 linhas em `offers`; 19 ativas, todas Amazon Brasil.
- Uma oferta Shopee está inativa e o parceiro Shopee está inativo.
- 19 `product_offers`.
- Nas 20 linhas de `offers`, `price_brl` e `commission_brl` são NULL.
- 19 URLs autorizadas presentes, mas nenhuma oferta está comercialmente elegível sem preço/comissão e verificação de disponibilidade pelo provedor.
- Cliques 0; conversões 0; ledger 0; auditoria 0.

Snapshots e schedule automático seguem ausentes em ambos os projetos. A persistência do staging está comprovada por escrita/read-back; restauração de backup ainda não.

## P0 — GitHub, ranking e conversões
PRs abertas, Draft, sem merge:
- [Wero1Mercados #142](https://github.com/Neymaresol/wero1mercados/pull/142), HEAD `099fd0c1e3744f42a32f4e8749c81cdfcedc3663`, base `main`.
- [Wero1Mercados #143](https://github.com/Neymaresol/wero1mercados/pull/143), HEAD `fbad1abd0e769e3045a53bc64d1d29988a2f067a`, empilhada sobre #142.
- [Wero1Divulgação #47](https://github.com/Neymaresol/Wero1all/pull/47), HEAD `e4d47ecdf101b3184db8d8660b02bb2de107873c`, empilhada sobre branch de campanha.
- [Wero1Divulgação #50](https://github.com/Neymaresol/Wero1all/pull/50), HEAD `b8203686def6e9036a19425f7dec135b0d0cb6f5`, empilhada sobre branch de testes/status.

CI associado aos HEADs consultados:
- #142: 4/4 workflows concluídos com sucesso.
- #143: 4/4 workflows concluídos com sucesso.
- #47: 2/2 workflows concluídos com sucesso.
- #50: 2/2 workflows concluídos com sucesso.
Total: 12 workflows success. São testes isolados; não comprovam Render runtime, identidade de staging, backup/restore ou APIs externas.

Comparação de código:
- `main` ainda permite que `/api/premium/ai-ranking` inclua ofertas ativas com zero cliques: a consulta não tem `HAVING` de atividade.
- A candidata #142 acrescenta `HAVING COUNT(c.id) > 0` e exige pelo menos um clique nos últimos sete dias. O mesmo filtro aparece no ranking consultivo de tendências.
- Na candidata #142, ranking consultivo é separado de INT-qualified; `filter_int_qualified_offers` retorna lista vazia até existir adaptador autenticado de eventos.
- `/go/{offer_id}` tem proteção contra prefetch, valida oferta/URL e emite token curto vinculado à oferta.
- `POST /out/{offer_id}` exige token de formulário, vinculado à oferta, com consumo atômico, uso único e validade de dez minutos. Token protege CSRF/replay; não prova intenção humana nem proveniência do parceiro.
- Rota Amazon GET legada redireciona para `/go/` sem registrar clique.
- Conversão manual/provider endpoint continua bloqueado: `AUTHENTICATED_ADAPTER_AVAILABLE=False`; admin token, flag `verified=True` e hash enviado pelo chamador não autenticam origem.
- #143 exige explicitamente `database_reachable=True`, `storage_persistent=True`, `storage_persistence_verified=True` e `storage_persistence_status=VERIFIED` antes de `/ready` retornar 200; demais casos retornam 503.

Wero1Divulgação:
- O branch implantado em staging (`feat/wero1divulgacao-bootstrap`) já exige TAG1 > 0 **e** TAG2 > 0.
- A PR #47 aplica a mesma regra e testes de regressão.
- TAG1/TAG2 recebidas do chamador são consultivas; não autenticam INT.1/INT.2.
- PR #50 troca o rótulo ambíguo `available` por `registered_fail_closed`.
- Nenhuma publicação é liberada.

## Render staging
- Wero1Mercados staging: serviço `srv-db6k648473hc73dkvk70`, branch antiga `dev/p0-provider-reconciliation-20261012`, auto-deploy desligado, Health Check Path vazio; nenhum evento no intervalo consultado.
- Wero1Divulgação staging: serviço `srv-db79kdm7bikc73a1rv20`, branch `feat/wero1divulgacao-bootstrap`, auto-deploy desligado, Health Check Path vazio; último build/deploy consultado concluiu com sucesso em 25/11/2026 05:24Z.
- Endpoints públicos de ambos os serviços não puderam ser consultados pelo verificador web. Deploy concluído não é health HTTP.

## P1 — Metricool
Brand `NeyMareSol`, ID `7259526`, fuso `America/Sao_Paulo`.
- Instagram conectado: `@neymaresoloficial`; desejado: `@neymaresol` — divergência confirmada.
- Facebook e TikTok conectados.
- Posts agendados 29/11–06/12: 0.
- Linhas por post Facebook e Instagram no intervalo 22–29/11: vazias.
- SmartLinks timeline: 0 linhas.
- Facebook: snapshot de 2 seguidores em 22–27/11; feed posts no dia 29/11: 0.
- Instagram: snapshot de 45 seguidores em 22–27/11; posts/views/reels retornados no dia 29/11: 0.
- TikTok: 11 vídeos nos dias com dados (2 em 25/11 e 9 em 27/11), 274 views, 23 likes, 0 comentários e 0 shares; snapshots de seguidores 6.103 em 23/11 e 6.091 em 26/11.
- Melhores horários relativos: Facebook quarta 12h (15.834), segunda 10h (15.247), terça 10h (14.999); TikTok quinta 10h (1.471), quarta 10h (1.432), sexta 10h (1.379). Instagram scores zero.
- Nenhuma publicação, agendamento ou anúncio foi criado. SmartLinks não comprovam atribuição de campanha.

## Sinais públicos — somente contexto editorial
- Confi/Neotrust, resultado divulgado em 28/11: Black Friday de 27/11 movimentou R$ 5,45 bilhões (+3% a/a), 10,49 milhões de pedidos (+10,5%) e tíquete médio de R$ 519,79 (-5,5%). Fonte: [BOL/Neotrust, 28/11/2026](https://www.bol.uol.com.br/economia/2026/11/28/vendas-online-na-black-friday-crescem-3-e-movimentam-r-545-bilhoes-aponta-neotrust.htm).
- Beleza/perfumaria cresceu 21,2%; eletrônicos recuaram 18,4% e informática 13,9%, conforme balanço publicado em 28/11: [Folha, 28/11/2026](https://www1.folha.uol.com.br/mercado/2026/11/black-friday-movimenta-r-54-bi-em-compras-online-alta-de-3-em-relacao-a-2025.shtml).
- Senacon/MJSP publicou em 25/11 cartilha sobre preço total, frete, taxas, reputação, pagamento e comprovantes: [Senacon, 25/11/2026](https://www.gov.br/mj/pt-br/assuntos/noticias/senacon-lanca-cartilha-com-orientacoes-para-compras-seguras-na-black-friday).
Esses dados servem apenas para pauta orgânica/editorial; não foram inseridos no pipeline, não autorizam catálogo nem pontuação INT.

## Integridade e ações
- Nenhuma venda, conversão, comissão ou pagamento foi comprovado no staging.
- Produção não foi reconciliada; zeros de staging não provam ausência de vendas fora dos registros acessíveis.
- Única escrita desta iteração: probe operacional não comercial no Neon staging, com read-back confirmado.
- Nenhum merge, deploy, escrita no Neon de produção, clique, conversão, venda, anúncio pago ou publicação.
- Wero1Operário e Wero1Elétrico permaneceram intocados.

## Próximos gates
1. Recuperar/migrar o PostgreSQL de produção e comprovar Render → Neon.
2. Configurar snapshots e executar restore isolado.
3. Homologar #142 + #143 em runtime staging com identidade/fingerprint segura.
4. Validar `/health`, `/ready`, `/go/` e `/out/` sem eventos financeiros artificiais.
5. Integrar adaptador server-side autenticado dos parceiros.
6. Atualizar preços, comissões e disponibilidade com feed autorizado.
7. Corrigir conexão Instagram e provar atribuição por campanha.
8. Demonstrar rollback antes de qualquer promoção.

**Status final: HOLD.**
