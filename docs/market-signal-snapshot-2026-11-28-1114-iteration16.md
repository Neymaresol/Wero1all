# PARADIGMA — Iteração 16 (28/11/2026 11:14 BRT)

## Decisão
HOLD. Nenhum merge, deploy, alteração de produção, escrita em banco, publicação, anúncio, gasto ou evento comercial sintético.

## Render — inspeção bloqueada nesta execução
- `list_workspaces` retornou somente `My Workspace` (ID `tea-dao62kn40ujc73e210eg`).
- `get_selected_workspace` retornou `no workspace selected` e instruiu a não escolher workspace autonomamente; exige confirmação do usuário.
- Por isso não foram consultados serviços, Postgres, deploys, eventos, logs ou métricas Render nesta rodada.
- A tentativa pública de abrir `https://wero1mercados.onrender.com/health` e `/ready` não foi acessível pelo navegador. Não há confirmação HTTP de health/readiness.
- O alerta sobre `dpg-db2h93h7lnhs73ev17og-a` e expiração informada em 05/11/2026 permanece pendente de revalidação no Render; não foi presumido que o banco está recuperável.

## Neon — leitura confirmada
### Produção
- Projeto `long-tooth-35390946`, branch default `br-spring-hall-b5ed425u`, estado Ready.
- SQL read-only: database `neondb`, PostgreSQL `17.12 (82f091e)`, schema público com 0 tabelas.
- Snapshots: 0; agenda automática de snapshots: vazia.

### Staging
- Projeto `floral-hat-53843763`, branch default `br-autumn-salad-b4cg34pj`, estado Ready, PostgreSQL 17.
- 15 tabelas públicas.
- Catálogo: 19 produtos ativos BR, 12 categorias ativas, 19 `product_offers` ativos; 0 disponíveis, 0 `provider_verified`, 0 com preço positivo, 0 com comissão positiva e 0 atualizados nos últimos 7 dias.
- `offers`: 20 total, 19 ativas. Parceiros: Amazon Brasil ativa (19 ofertas de produto) e Shopee Brasil inativa (0).
- Os 19 produtos têm `source=user_sitestripe`; isso não é prova de feed ou verificação atual pelo parceiro.
- Cliques 0; conversões 0; tokens outbound 0; auditoria 0; ledger 0; visitas de catálogo 0; visitas de landing 0.
- `ops_persistence_probe`: 61 registros históricos. Não foi criado novo probe.
- Snapshots: 0; agenda automática: vazia. Backup/restore isolado não comprovados.
- Quota reset reportado pelos metadados do projeto: 01/12/2026 00:00 UTC.

## GitHub — Wero1Mercados
- `main`: SHA `1b17084ee04c910d19a694bf79dd4f6bb4ea4516`.
- PR #137: aberta, Draft, mergeable=true; HEAD `d49bb705c8500acf4620482f209acc5a6ece4328`.
- Quatro workflows associados ao HEAD concluídos com sucesso: PARADIGMA P0 Double Check (run 191), Wero1 campaign checks (run 260), P0 Isolated PostgreSQL PG17/PG18 (run 128) e P0 Commercial Contract Double Check (run 164).
- A candidata #137 mantém INT.1/INT.2 fail-closed; `int_qualification.py` retorna lista vazia enquanto não existir pipeline de eventos autenticado e persistido. O ranking consultivo candidato exige clique positivo e recente (últimos 7 dias), mas cliques não qualificam INT.
- A candidata protege prefetch em `/go/`, emite token outbound curto vinculado à oferta e de uso único, e consome token + registra clique na mesma transação em `/out/`. O token mitiga CSRF/replay; não autentica usuário nem parceiro.
- Startup candidato não executa DDL/seeds sem opt-in explícito e exclusivo de staging. Health candidato não declara durabilidade com base em `SELECT 1`.

### Defeitos ainda presentes na main
Inspeção direta de `main.py` confirma:
- `/api/premium/ai-ranking` não possui HAVING para clique positivo/recente e inclui ofertas ativas com contagem zero.
- `/api/tags/trends` também não filtra zero clique.
- `/api/acquisition` exige algum clique, mas não exige recência de 7 dias.
- GET `/go/{offer_id}` grava visita de landing.
- POST `/out/{offer_id}` grava clique diretamente, sem token de uso único.
- GET legado `/campanha/werozinha/amazon/{offer_id}` grava clique diretamente, sem exigir ação POST.
- O endpoint manual de conversões rejeita a ingestão sem proveniência. `provider_reconciliation.py` é parser/reconciliador CSV e declara que não busca API/webhook nem autentica origem; não existe adapter de parceiro ativo comprovado. Hash e booleano `verified` isolados não bastam.

Não foram chamados endpoints comerciais para evitar visitas/cliques reais ou artificiais.

## GitHub — Wero1Divulgação
- Branch `feat/wero1divulgacao-bootstrap`: `intent.py` (blob SHA `24d320cc2be6006d628e0d7e6832b924fca5ca63`) exige TAG1 > 0 e TAG2 > 0 independentemente.
- Os sinais permanecem caller-supplied/unverified; não autenticam INT.1/INT.2 e não autorizam publicação.
- PR #47 aberta, Draft; HEAD `e4d47ecdf101b3184db8d8660b02bb2de107873c`; dois workflows concluídos com sucesso.
- A inspeção GitHub confirma o código da branch, não o commit efetivamente implantado no Render; runtime não foi revalidado porque o workspace Render não estava selecionado.

## Metricool — marca NeyMareSol (7259526)
- Instagram conectado: `@neymaresoloficial`; alvo informado: `@neymaresol` (não corresponde).
- Facebook e TikTok conectados.
- Agendamentos de 28/11 11:00 a 05/12 23:59 BRT: 0.
- Analytics de feed Facebook: 0 linhas; Instagram: 0 linhas; SmartLinks timeline: 0 linhas. Isso não permite concluir que não houve publicações, apenas que esses relatórios não retornaram linhas.
- TikTok: 25 vídeos no período 21–28/11; 677 visualizações, 66 likes, 2 comentários, 0 compartilhamentos. Reach ausente nos 25 registros.
- Melhores scores relativos para a semana 29/11–05/12: Facebook quarta 12h (15.834), segunda 10h (15.247), terça 10h (14.999); TikTok quinta 10h (1.471), quarta 10h (1.432), sexta 10h (1.379). Instagram retornou score 0 em todos os horários.
- Scores são recomendações históricas, não previsão de vendas. Nenhum post foi criado, agendado ou publicado. Atribuição de campanha permanece sem dados.

## Sinais públicos autorizados
- Senacon/MJSP, 25/11/2026: cartilha de compras online orienta comparar preço histórico e preço final, reputação/domínio do vendedor, frete, taxas, juros, destinatário de Pix/boleto, prazo e direito de arrependimento: https://www.gov.br/mj/pt-br/assuntos/noticias/senacon-lanca-cartilha-com-orientacoes-para-compras-seguras-na-black-friday
- Procon Goiás, 25/11/2026: alerta para pesquisa prévia de preços e prática de “metade do dobro”: https://goias.gov.br/seguranca/procon-goias-orienta-consumidores-sobre-compras-durante-a-black-friday/
- Procon-ES, 18/11/2026: pesquisa em mais de 40 produtos identificou variações de até 230% entre lojas; sinal editorial para comparar produto, vendedor e preço total, não para inferir demanda: https://www.procon.es.gov.br/
- Esses sinais são editoriais; não alimentam TAG1/TAG2 automaticamente nem validam ofertas.

## Integridade financeira
Vendas comprovadas: 0; conversões: 0; comissões: R$ 0,00; pagamentos: R$ 0,00. Nenhuma estimativa tratada como receita.

## Próximos gates
1. Seleção explícita do workspace Render para consultar serviços, Postgres, deploys, logs e métricas.
2. Revalidar o ID antigo e recuperar/migrar o PostgreSQL de produção.
3. Provar vínculo Render → Neon e isolamento staging.
4. Backup e restauração isolada comprovados.
5. Homologar health/ready e rotas comerciais no staging sem eventos sintéticos.
6. Implementar adapter autenticado do parceiro, com identidade de conta, assinatura/autenticação, hash dos bytes originais, idempotência, replay protection e auditoria.
7. Double Check combinado e rollback comprovado antes de qualquer merge/deploy.

Nenhuma alteração em Render/Neon, nenhum merge/deploy, nenhum anúncio/gasto/publicação/evento comercial sintético. Wero1Operário e Wero1Elétrico intocados.
