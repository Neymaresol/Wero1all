# PARADIGMA — Registro de fontes públicas/autorizadas (P1)

## Objetivo
Definir fontes que podem alimentar **sinais consultivos** do Wero1Divulgação, sem confundir tendências públicas com intenção autenticada, afiliado autorizado ou eventos financeiros.

## Fontes e limites de uso

| Fonte | Acesso verificado | Uso permitido nesta fase | Bloqueio |
|---|---|---|---|
| Google Trends API (Alpha) | Inscrição e aprovação de testador exigidas | Integração futura após aprovação; dados de interesse de busca, região e períodos | Sem aprovação, não chamar API nem usar acesso de terceiros pago |
| Google Trends (site/CSV) | Pesquisa manual pública | Curadoria manual com URL, data, região e termo registrados | Export manual não é INT.1/INT.2 e não autoriza scraping |
| TikTok Creative Center — Trends | Painel público de tendências | Revisão humana e registro de referência pública | Não automatizar coleta por scraping; usar API somente se autorizada e aplicável |
| Metricool conectado | Dados da marca via conector autorizado | Monitorar posts, alcance, cliques e SmartLinks quando retornados | Dados vazios não equivalem a zero histórico universal nem a venda |
| APIs/feeds de parceiros afiliados | Acesso depende da aprovação/credencial do parceiro | Catálogo, preço, disponibilidade, comissão e conversões somente pelos campos oficiais autorizados | Não inferir aprovação de afiliado nem venda a partir de URL, clique ou sinal público |

## Registro mínimo de proveniência

Cada sinal consultivo deve preservar:
- `provider` e `source_type` (public_manual, authorized_api ou partner_feed);
- `query`/termo, país/região e intervalo temporal;
- `source_url`, `retrieved_at_utc` e versão do método;
- hash do payload bruto quando houver coleta automatizada;
- `auth_status` explícito (public/manual não é autenticado);
- `review_status`, frescor/expiração e justificativa de inclusão.

Dados de caller, flags, pontuações postadas pelo cliente, impressões, visualizações, tendência, cliques ou SmartLink **não autenticam** INT.1/INT.2.

## Gates de ranking e catálogo

1. TAG1 e TAG2 devem ser positivos individualmente; não basta soma positiva.
2. Sinais públicos alimentam somente ranking consultivo/editorial, com fonte, período e região.
3. INT.1/INT.2 ficam bloqueados até pipeline server-side autenticado, persistido e reconciliado.
4. Oferta comercial requer afiliação autorizada, URL verificável, preço/comissão atuais e disponibilidade confirmada; sem dados, oferta não é elegível.
5. Atribuição por campanha exige identificador estável e validado, não atribui comissão nem venda.
6. Falhas de fonte, autenticação, frescor ou reconciliação resultam em `BLOCKED`, nunca em fallback inventado.

## Operação sem gastos

- Preferir fontes públicas/manual e conectores já autorizados.
- Não contratar APIs, ativar trial, criar anúncios, impulsionar posts ou publicar automaticamente.
- Não fabricar cliques, conversões, vendas, comissões ou pagamentos.
- Não alterar Wero1Operário nem Wero1Elétrico.
- Manter implementação em branch/PR e homologação isolada até Double Check, backup restaurável e rollback.

## Links oficiais

- [Google Trends API Alpha](https://developers.google.com/search/apis/trends) — API oficial, acesso alpha mediante aplicação.
- [TikTok Creative Center](https://ads.tiktok.com/business/creativecenter) — painel público de tendências/insights.
- [Metricool](https://metricool.com/) — fonte conectada para métricas da marca; use apenas resultados efetivamente retornados.

## Critérios de aceite para integração
- Fonte e permissões documentadas.
- Sem custos e sem credenciais expostas.
- Testes offline para proveniência, frescor, duplicatas, falhas e ranking fail-closed.
- Double Check aprovado.
- Homologação no staging sem eventos comerciais sintéticos.
- Revisão humana antes de merge/publicação.
