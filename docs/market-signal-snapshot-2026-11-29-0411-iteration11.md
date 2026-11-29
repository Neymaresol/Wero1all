# PARADIGMA — execução operacional 2026-11-29 04:15 BRT

**Escopo:** Wero1Mercados + Wero1Divulgação. Inspeção read-only de Render, Neon, GitHub e Metricool. Sem deploy, merge, publicação, evento financeiro sintético ou alteração em Wero1Operário/Wero1Elétrico.

## P0 — Render produção

Workspace confirmado: `My Workspace`.

- Serviço: `wero1mercados`, ID `srv-db2fvq4s728c73cahjq0`, branch `main`, plano Free, auto-deploy ligado, não suspenso.
- Health Check Path vazio; URL pública registrada: `https://wero1mercados.onrender.com`.
- Deploy Live mais recente: 23/10/2026, commit `80018a1c3b4a41d8bb052ddf798b11b10d613afa`.
- `list_postgres_instances`: nenhum Postgres.
- `get_postgres(dpg-db2h93h7lnhs73ev17og-a)`: HTTP 404.
- Último evento `server_failed`: 28/11/2026 23:34:49 UTC (20:34:49 BRT), `nonZeroExit=3`; eventos anteriores mostram falhas repetidas com o mesmo código.
- Logs de aplicação em 29/11 00:00–07:15 UTC: nenhuma linha retornada. CPU, memória, instâncias, requisições e latência: séries vazias.

A expiração informada do banco gratuito em 05/11/2026 já passou. Não há evidência de que o recurso Render antigo tenha sido recuperado.

### Código implantado versus candidata

No commit implantado `80018a1`, `/go/{offer_id}` registra visita de landing e `POST /out/{offer_id}` registra clique sem token de ação de uso único. O endpoint manual de conversões chama `reject_unverified_manual_conversion()` e bloqueia a ingestão não autenticada.

A PR #142 acrescenta guarda contra prefetch, token aleatório vinculado à oferta, expiração de 10 minutos, consumo atômico e rejeição de replay. A PR mantém `AUTHENTICATED_ADAPTER_AVAILABLE = False`; cliques não autenticam INT.1/INT.2 e conversões manuais continuam bloqueadas. A lista INT qualificada fica vazia até existir adaptador server-side confiável.

A PR #143 torna `/ready` fail-closed: só retorna 200 com conectividade, persistência e prova independente de restauração explicitamente verificadas; caso contrário, 503.

## Neon — produção e staging

### Produção — `long-tooth-35390946`

- Projeto Free v3, PostgreSQL 17, branch `main` Ready.
- `SELECT 1` executado com sucesso em 29/11 07:14:42 UTC (04:14:42 BRT), database `neondb`.
- Tabelas públicas: 0.
- Snapshots: 0; agenda automática de snapshots: vazia.
- Reset de quota informado: 01/12/2026 00:00 UTC; isso não é expiração.
- A consulta bem-sucedida ao Neon não comprova conexão do Render com esse projeto.

### Staging — `floral-hat-53843763`

- PostgreSQL 17, branch `main` Ready; 15 tabelas públicas.
- Contagens SQL: 20 `offers`, 2 `partners`, 19 `product_offers`, 19 ativas.
- Nas 19 `product_offers`: 0 com flag `available=true`, 0 `provider_verified=true`, 0 com preço positivo e 0 com comissão positiva.
- Última atualização de fonte em `product_offers`: 13/10/2026 14:32:05 UTC.
- Parceiro com ofertas: Amazon Brasil (19); nenhuma oferta de Shopee.
- Cliques, conversões, conversões confirmadas, auditoria, ledger, tokens outbound, visitas ao catálogo e visitas às landings: 0.
- `ops_persistence_probe`: 65 registros; último `checked_at` 29/11 05:20:55 UTC (02:20:55 BRT). Nenhuma nova escrita foi feita nesta execução.
- Snapshots: 0; agenda automática: vazia.

A leitura SQL de staging e o histórico de probes demonstram persistência operacional anterior, mas não comprovam backup restaurável. A elegibilidade comercial do catálogo continua em zero.

## GitHub — PRs e Double Check

Todas as PRs abaixo permanecem abertas e Draft, sem merge:

| PR | HEAD | Workflows consultados |
|---|---|---|
| Wero1Mercados #142 | `099fd0c1e3744f42a32f4e8749c81cdfcedc3663` | 4/4 concluídos com sucesso |
| Wero1Mercados #143 | `fbad1abd0e769e3045a53bc64d1d29988a2f067a` | 4/4 concluídos com sucesso |
| Wero1Divulgação #47 | `e4d47ecdf101b3184db8d8660b02bb2de107873c` | 2/2 concluídos com sucesso |
| Wero1Divulgação #50 | `b8203686def6e9036a19425f7dec135b0d0cb6f5` | 2/2 concluídos com sucesso |
| Documentação #51 | `e615f1ec392b4a83f95df10b683c9e2a1d1dcffe` | 1/1 concluído com sucesso |

Os resultados vieram de execuções individuais de GitHub Actions. O endpoint de status combinado não retornou contextos.

A #142 tem 57 commits e 24 arquivos; a #143 está empilhada sobre a #142. As #47 e #50 também são empilhadas sobre branches de desenvolvimento; não mesclar isoladamente.

Após esta atualização, a PR documental #51 contém 97 commits, 50 arquivos e 5.324 adições. O HEAD anterior tinha um workflow documental aprovado; para o novo commit desta nota, a consulta de workflow-runs retornou lista vazia. O read-back do arquivo foi confirmado, mas não há Double Check CI registrado para este novo commit. Recomenda-se revisão/limpeza de escopo antes de qualquer merge.

## Wero1Divulgação — staging

- Serviço Render: `wero1divulgacao-staging`, branch `feat/wero1divulgacao-bootstrap`, auto-deploy desligado, Health Check Path vazio.
- Último deploy Live: 25/11/2026 05:24:58 UTC, commit `e07b255cd6dd400ee418a8747ad19446723ce430`.
- Eventos de build e deploy concluídos com sucesso; isso não comprova health HTTP atual.
- O código exato do commit implantado exige TAG1 > 0 e TAG2 > 0 separadamente para ranking consultivo.
- A API `/api/intent/rank` permanece `BLOCKED_NO_AUTHORIZED_SIGNAL_SOURCE`, pois os sinais enviados pelo chamador não autenticam proveniência. Publicação e anúncios pagos continuam desativados.
- PR #47 reforça o teste de regressão das duas dimensões; PR #50 mantém o status `registered_fail_closed`.

Wero1Mercados staging continua na branch antiga `dev/p0-provider-reconciliation-20261012`, deploy de 13/10/2026, commit `9a3741d30f18d172b2cacc147427b686100694a4`; auto-deploy desligado e Health Check Path vazio. As candidatas #142/#143 não foram implantadas em staging.

## Metricool

Brand `NeyMareSol`, ID `7259526`:

- Instagram conectado: `@neymaresoloficial`; conta desejada: `@neymaresol` (divergência confirmada).
- Facebook conectado (ID `102552892426549`); TikTok conectado `@neymaresoltiktok`.
- Consultas de posts Instagram, posts Facebook e SmartLinks para 22–29/11 retornaram linhas vazias.
- Agendamentos de 29/11 a 06/12: nenhum.
- Melhores horários relativos consultados: Facebook quarta 12h (15.834), segunda 10h (15.247), terça 10h (14.999); TikTok quinta 10h (1.471), quarta 10h (1.432). Instagram: todos os scores zero.
- Não houve publicação, agendamento ou atribuição por campanha comprovada.

Scores são métricas relativas do Metricool, não previsão de alcance, tráfego ou venda.

## Decisão e gates

**HOLD — produção e divulgação comercial.**

1. Recuperar/migrar o banco de produção com autorização e plano de rollback; comprovar Render → Neon.
2. Criar backup/snapshot e demonstrar restauração isolada antes de marcar persistência como VERIFIED.
3. Provisionar segredos de staging por canal seguro e confirmar identidade do banco; não registrar credenciais no GitHub ou relatório.
4. Implantar #142 + #143 somente no staging isolado após Double Check; validar health/readiness e rotas com testes que não gerem eventos comerciais.
5. Integrar adaptador server-side autenticado de parceiro e catálogo com disponibilidade, preço, comissão e atualização verificáveis.
6. Só então habilitar INT.1/INT.2, atribuição e divulgação orgânica. Corrigir a conta Instagram e validar campanhas no Metricool.

O relatório foi gravado em branch documental isolada e relido. Nenhum workflow CI foi retornado para o commit desta nota; a validação ficou limitada ao read-back e à conferência manual do conteúdo. Nenhum deploy, merge, escrita Neon, publicação, anúncio pago, clique, conversão, venda, comissão ou pagamento foi criado nesta execução. Wero1Operário e Wero1Elétrico permaneceram intocados.
