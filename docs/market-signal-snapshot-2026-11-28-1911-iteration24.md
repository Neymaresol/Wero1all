# PARADIGMA — Iteração 24 (2026-11-28 19:11 BRT)

## Resumo executivo

**Decisão: HOLD.** A produção Render continua sem PostgreSQL localizado e sem health operacional comprovado. Neon produção está acessível, mas seu schema público está vazio e não há snapshots nem schedule de backup. Staging Neon conserva 15 tabelas e 62 probes operacionais, mas não existe prova de conexão Render → Neon nem restauração por backup.

Nenhum deploy, merge, publicação, clique, conversão, venda, comissão ou pagamento foi realizado nesta iteração. Wero1Operário e Wero1Elétrico permaneceram fora do escopo.

## P0 — Render produção

- Workspace: My Workspace.
- Serviço: `wero1mercados`, ID `srv-db2fvq4s728c73cahjq0`.
- Branch `main`; auto-deploy ligado; plano Free; Health Check Path vazio.
- Último deploy Live conhecido: 23/10/2026, commit `80018a1c3b4a41d8bb052ddf798b11b10d613afa`.
- A listagem atual de PostgreSQL Render retornou **nenhuma instância**.
- Consulta ao ID `dpg-db2h93h7lnhs73ev17og-a` retornou **404 not found**. A data de expiração informada, 05/11/2026, já passou.
- Eventos consultados: falhas `server_failed`, exit code 3; evento mais recente em 27/11/2026 18:54:24 UTC.
- Logs recuperados confirmam `psycopg.OperationalError`: falha de resolução DNS para o hostname antigo do PostgreSQL, seguida de `Application startup failed`.
- Métricas de CPU, memória, instâncias, requisições HTTP e latência: arrays vazios entre 28/11 21:00 e 22:11 UTC.
- A tentativa de abrir `/health` no navegador não conseguiu acessar o endpoint. Não é prova de status HTTP; health operacional permanece não comprovado.

## P0 — Neon produção e staging

Projetos identificados:
- Produção: `long-tooth-35390946`, PostgreSQL 17, branch principal `br-spring-hall-b5ed425u`, estado Ready.
- Staging: `floral-hat-53843763`, PostgreSQL 17, branch principal `br-autumn-salad-b4cg34pj`, estado Ready.
- Quota reset informada nos dois projetos: 01/12/2026 00:00 UTC.

Schema:
- Produção: 0 tabelas/views públicas.
- Staging: 15 tabelas públicas.

Backup:
- Snapshot schedule de produção: vazio.
- Snapshot schedule de staging: vazio.
- Snapshots listados em ambos os projetos: nenhum.

Persistência staging:
- `ops_persistence_probe`: 62 registros.
- Último read-back: `paradigma-automation-11-20261128T1718Z-staging`, observado em 28/11 17:18:00.392 UTC.
- O registro declara explicitamente que é probe operacional, sem evento comercial.
- Não foi criada nova gravação nesta execução.

## P0 — Catálogo e funil staging

A consulta SQL foi ajustada aos nomes reais das colunas (`active`, não `is_active`) após inspeção do schema.

| Indicador | Resultado |
|---|---:|
| `product_offers` | 19 |
| Ofertas de produto ativas | 19 |
| Disponíveis | 0 |
| Verificadas pelo provedor | 0 |
| Com preço positivo | 0 |
| Com comissão positiva | 0 |
| Atualizadas nos últimos 7 dias | 0 |
| Elegíveis pela regra composta | 0 |
| `offers` | 20 |
| Ofertas ativas em `offers` | 19 |
| Parceiros cadastrados | 2 |
| Parceiros ativos | 1 |
| Cliques | 0 |
| Conversões | 0 |
| Ledger financeiro | 0 |
| Auditoria de conversões | 0 |
| Tokens outbound | 0 |

Parceiros retornados por SQL read-only:
- Amazon Brasil — `amazon.com.br`, ativo.
- Shopee Brasil — `shopee.com.br`, inativo.

A primeira consulta de linhas da tabela `partners` retornou HTTP 401 do conector Neon; uma repetição read-only foi concluída com sucesso e confirmou os dois registros acima.

## P0 — GitHub e Double Check

### Wero1Mercados

- [PR #142](https://github.com/Neymaresol/wero1mercados/pull/142): aberta, Draft, sem merge. HEAD `099fd0c1e3744f42a32f4e8749c81cdfcedc3663`.
- [PR #143](https://github.com/Neymaresol/wero1mercados/pull/143): aberta, Draft, sem merge, empilhada sobre #142. HEAD `fbad1abd0e769e3045a53bc64d1d29988a2f067a`.
- #142: 4 workflows GitHub Actions concluídos com success — PARADIGMA P0, contrato comercial P0, Wero1 campaign checks e PostgreSQL 17/18.
- #143: os mesmos 4 workflows concluídos com success.
- #143 corrige readiness para exigir explicitamente conectividade, persistência durável, verificação independente e estado `VERIFIED`; caso contrário, /ready permanece 503.
- O CI usa banco descartável e não prova runtime Render, identidade do banco staging, backup/restauração ou HTTP externo.

### Wero1Divulgação

- [PR #47](https://github.com/Neymaresol/Wero1all/pull/47): aberta, Draft, sem merge; exige TAG1 > 0 **e** TAG2 > 0 independentemente. Dois workflows concluídos com success.
- [PR #50](https://github.com/Neymaresol/Wero1all/pull/50): aberta, Draft, sem merge; status de ranking explicitamente fail-closed. Dois workflows concluídos com success.
- Sinais enviados pelo caller permanecem consultivos; não autenticam INT.1/INT.2, conversões ou vendas.

Os endpoints /go/ e /out/ não foram acionados no Render staging antigo: GET /go/ pode gerar visita/token e POST /out/ pode gerar clique. A validação permanece nos testes automatizados em PostgreSQL descartável; runtime HTTP não homologado.

## Render staging

- Wero1Mercados staging: `srv-db6k648473hc73dkvk70`, branch `dev/p0-provider-reconciliation-20261012`, auto-deploy desligado, Health Check Path vazio, último deploy Live em 13/10/2026 no commit `9a3741d30f18d172b2cacc147427b686100694a4`; nenhum evento ou log na janela consultada.
- Wero1Divulgação staging: `srv-db79kdm7bikc73a1rv20`, branch `feat/wero1divulgacao-bootstrap`, auto-deploy desligado, Health Check Path vazio; último deploy Live em 25/11/2026 no commit `e07b255cd6dd400ee418a8747ad19446723ce430`.
- Nenhum deploy de #142/#143 foi realizado.

## P1 — Metricool

Brand ID `7259526`, fuso `America/Sao_Paulo`.
- Instagram conectado: `@neymaresoloficial`; identificador desejado informado pelo projeto: `@neymaresol` — divergência permanece.
- Facebook conectado; TikTok conectado como `@neymaresoltiktok`.
- Publicações Instagram e Facebook consultadas entre 21 e 28/11: nenhuma linha retornada.
- Agendamentos entre 28/11 e 06/12: nenhum.
- SmartLinks timeline entre 21 e 28/11: nenhuma linha retornada; atribuição por campanha não comprovada.

TikTok, 21–28/11: 25 vídeos, 677 visualizações, 66 likes, 2 comentários, 0 compartilhamentos; alcance não retornado.

Melhores horários relativos consultados para 29/11–05/12:
- Facebook: quarta 12h (15.834), segunda 10h (15.247), terça 10h (14.999).
- TikTok: quinta 10h (1.471), quarta 10h (1.432), sexta 10h (1.379).
- Instagram: todos os scores retornados foram zero.

Scores são indicadores relativos do Metricool, não garantia de alcance ou vendas. Nenhum post foi criado ou agendado.

## Sinal editorial público autorizado

Procon-SP, publicação de 23/11/2026: monitora preços desde setembro, verifica valores e condições de pagamento e orienta o consumidor a confirmar CNPJ/URL, evitar links não solicitados e desconfiar de preços muito abaixo do mercado. Fonte: https://www.procon.sp.gov.br/black-friday-procon-sp-monitora-precos-e-orienta-consumidores-nesta-semana/

Uso recomendado: conteúdo orgânico educativo sobre preço histórico, preço total, frete, identificação do vendedor e prevenção a links fraudulentos. Este sinal editorial **não** autentica oferta, catálogo, TAG1/TAG2, INT.1/INT.2 ou conversão.

## Integridade financeira

Os registros de staging consultados mostram 0 cliques, 0 conversões, 0 lançamentos no ledger e 0 tokens outbound. Vendas, comissões e pagamentos comprovados nesta base: R$ 0,00. A produção está indisponível para reconciliação; ausência de dados de produção não é prova de ausência de vendas.

## Decisão e gates

**HOLD — sem promoção.**

1. Recuperar/migrar PostgreSQL de produção e provar Render → Neon.
2. Configurar snapshots/backup e demonstrar restauração isolada.
3. Provisionar identidade segura do banco staging e homologar #142/#143 em runtime isolado.
4. Validar /health, /ready, /go/ e /out/ com controles que não produzam eventos financeiros artificiais.
5. Integrar adaptador autenticado de parceiro antes de aceitar conversões.
6. Homologar rollback antes de qualquer deploy.
7. Corrigir Instagram e atribuição por campanha.
8. Manter anúncios pagos, publicação automática e expansão visual bloqueados até catálogo e funil elegíveis.

Nenhuma alteração em Wero1Operário ou Wero1Elétrico.
