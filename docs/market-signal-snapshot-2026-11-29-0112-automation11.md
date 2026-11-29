# PARADIGMA — Iteração 11
**Wero1Mercados + Wero1Divulgação | 29/11/2026 · 01:14 BRT**

## Decisão
**HOLD — produção não liberada.** Inspeções concluídas em GitHub, Render, Neon e Metricool. Nenhum merge ou deploy foi realizado.

## P0 — Render produção
Workspace confirmado por correspondência com o workspace anteriormente indicado pelo usuário: `My Workspace` (`tea-dao62kn40ujc73e210eg`).

Serviço `wero1mercados`:
- ID: `srv-db2fvq4s728c73cahjq0`; branch `main`; plano Free; auto-deploy ligado; Health Check Path vazio; não suspenso.
- Último deploy Live: 23/10/2026, commit `80018a1c3b4a41d8bb052ddf798b11b10d613afa`.
- Inventário Render: nenhuma instância PostgreSQL.
- Consulta direta ao banco `dpg-db2h93h7lnhs73ev17og-a`: 404.
- Eventos recentes: cinco `server_failed`, exit code 3, entre 23:24 e 23:34 UTC de 28/11.
- Logs: `psycopg.OperationalError: failed to resolve host 'dpg-db2h93h7lnhs73ev17og-a'`; inicialização abortada.
- CPU, memória, instâncias, requisições HTTP e latência: séries vazias.
- Acesso web a `/health` e `/ready`: não acessível pelo verificador; nenhum status HTTP foi inferido.
- A expiração informada em 05/11/2026 já passou; o identificador antigo segue ausente na consulta atual.

## P0 — Neon
### Produção `long-tooth-35390946`
- PostgreSQL 17; branch `main` Ready.
- Tabelas públicas: 0.
- Snapshots: 0; schedule de snapshots vazio.
- Projeto responde a consultas administrativas, mas não há schema comercial nem prova de conexão Render → Neon.

### Staging `floral-hat-53843763`
- PostgreSQL 17; branch `main` Ready; 15 tabelas públicas.
- Probe operacional não comercial inserido e relido com sucesso:
  - ID `paradigma-automation-11-20261129T0415Z-staging`
  - `checked_at=2026-11-29T04:14:13.974Z`
- Total de probes após a gravação: 64.
- Snapshots: 0; schedule de snapshots vazio.
- Reset de quota informado para 01/12/2026 00:00 UTC; isso é reset de quota, não expiração.

### Catálogo e funil staging
- `offers`: 20 total, 19 ativos.
- `product_offers`: 19 total, 19 ativos.
- Disponíveis: 0; provider_verified: 0; elegíveis (preço e comissão positivos, verificação e atualização em 7 dias): 0.
- Amazon Brasil: ativa, 19 ofertas; Shopee Brasil: inativa, 0 ofertas.
- Cliques, conversões, ledger, auditoria, tokens outbound, visitas de catálogo e landing visits: 0.

A persistência do probe de staging está comprovada. Restauração de backup e persistência da produção não estão comprovadas.

## P0 — GitHub e segurança
### Wero1Mercados
- PR #142: aberta, Draft, sem merge; HEAD `099fd0c1e3744f42a32f4e8749c81cdfcedc3663`; 4/4 workflows success.
- PR #143: aberta, Draft, sem merge; HEAD `fbad1abd0e769e3045a53bc64d1d29988a2f067a`; 4/4 workflows success; empilhada sobre #142.
- O `main.py` de `main` ainda permite ofertas com zero cliques em `/api/tags/trends`, não aplica filtro de atividade recente e mantém fluxo antigo de `/go/` e `/out/`.
- A candidata #142 exige clique positivo e recente (7 dias), protege prefetch, emite token de ação vinculado à oferta e de uso único, rejeita replay e mantém conversões manuais bloqueadas.
- O token de ação protege contra replay/CSRF; não autentica intenção comercial nem substitui a identidade do parceiro.
- PR #143 exige conectividade, persistência durável explicitamente verificada e estado `VERIFIED` para `/ready` retornar 200; ausência/contradição mantém 503.
- Os workflows testam bancos descartáveis; não comprovam Render, Neon persistente, backup/restauração ou HTTP em produção.

### Wero1Divulgação
- PR #47: aberta, Draft, sem merge; HEAD `e4d47ecdf101b3184db8d8660b02bb2de107873c`; 2/2 workflows success. Exige TAG1 > 0 e TAG2 > 0 independentemente.
- PR #50: aberta, Draft, sem merge; HEAD `b8203686def6e9036a19425f7dec135b0d0cb6f5`; 2/2 workflows success. Usa `registered_fail_closed` para não confundir endpoint registrado com ranking liberado.
- Ambas estão empilhadas em branches que não são `main`; não mesclar isoladamente.
- INT.1/INT.2 permanece bloqueado sem pipeline de eventos autenticado e persistido.

Total das candidatas técnicas: 12/12 workflows aprovados.

## Render staging
- Wero1Mercados staging: serviço `srv-db6k648473hc73dkvk70`, branch antiga `dev/p0-provider-reconciliation-20261012`, último deploy Live 13/10/2026, commit `9a3741d30f18d172b2cacc147427b686100694a4`; Health Check Path vazio; métricas vazias.
- Wero1Divulgação staging: serviço `srv-db79kdm7bikc73a1rv20`, branch `feat/wero1divulgacao-bootstrap`, último deploy Live 25/11/2026, commit `e07b255cd6dd400ee418a8747ad19446723ce430`; Health Check Path vazio; métricas vazias.
- As candidatas #142/#143/#47/#50 não foram implantadas nesses serviços.
- Acesso web a `/health`, `/ready` e `/api/status` não acessível nesta rodada.
- Não foram exercitados `/go/` e `/out/` no Render: a execução poderia criar visitas, tokens ou cliques. A validação permanece em CI com banco descartável.

## P1 — Metricool
Brand NeyMareSol, ID `7259526`, timezone `America/Sao_Paulo`.
- Instagram conectado: `@neymaresoloficial`; conta desejada: `@neymaresol` — divergência confirmada.
- Facebook conectado; TikTok `@neymaresoltiktok`.
- Posts agendados de 29/11 a 06/12: 0.
- Facebook, 22–29/11: métricas de conteúdo retornadas como zero no último dia e sem linhas de publicação nos dias anteriores; SmartLinks timeline: 0 linhas.
- Instagram: conteúdo/views/reels sem atividade útil; scores de melhores horários zerados.
- TikTok, analytics agregado: 2 vídeos/113 views/12 likes em 25/11 e 9 vídeos/161 views/11 likes em 27/11; comentários e compartilhamentos 0.
- Melhores horários relativos para 29/11–05/12: Facebook quarta 12h (15.834), segunda 10h (15.247), terça 10h (14.999); TikTok quinta 10h (1.471), quarta 10h (1.432), sexta 10h (1.379). São scores relativos, não garantia de alcance ou venda.
- Nenhuma publicação foi criada ou agendada. Atribuição por campanha não comprovada.

## Sinais públicos/autorizados
Nenhum adaptador server-side novo foi integrado nesta iteração. Sinais enviados pelo chamador não autenticam TAG1/TAG2 ou INT.1/INT.2. O catálogo permanece inelegível; não alimentar ranking nem publicação até existir fonte autorizada, identidade do provedor, frescor e persistência verificáveis.

## Integridade financeira
No staging: 0 cliques, 0 conversões, 0 ledger e R$ 0,00 de pagamentos comprovados. Produção não reconciliada; zeros do staging não provam ausência global de vendas.

## Ações desta iteração
- Inspecionados serviços, deploys, eventos, logs e métricas Render.
- Consultados projetos, branches, tabelas, schemas, snapshots e schedules Neon.
- Executado um único probe não comercial em staging, com read-back confirmado.
- Inspecionados PRs e workflows GitHub.
- Consultados analytics, melhores horários, contas e agendamentos Metricool.
- Nenhuma alteração de código foi necessária: as correções estão nas PRs Draft existentes e não devem ser promovidas antes dos gates.

## Próximos gates
1. Recuperar/migrar PostgreSQL de produção e comprovar Render → Neon.
2. Configurar snapshot e provar restauração isolada.
3. Provisionar identidade segura de staging e homologar #142 + #143.
4. Validar `/health`, `/ready`, `/go/` e `/out/` em runtime isolado sem eventos financeiros sintéticos.
5. Integrar adaptadores autorizados para sinais, catálogo e conversões.
6. Corrigir a conexão Instagram e estabelecer atribuição por campanha.
7. Demonstrar rollback antes de qualquer promoção.

Nenhum merge, deploy de produção, publicação, anúncio pago, clique, conversão, venda ou pagamento sintético foi criado. Wero1Operário e Wero1Elétrico permaneceram intocados.
