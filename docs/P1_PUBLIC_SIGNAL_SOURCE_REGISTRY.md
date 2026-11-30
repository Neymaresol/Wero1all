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

## Manual public-signal snapshot — Brazil, 2026-11-29

**Status:** research-only, not ingested into TAG1/TAG2 or INT.1/INT.2. This is a dated editorial snapshot, not a live API feed, partner catalog, verified affiliate availability, or conversion data.

| Candidate category / signal | Observation | Source date | Confidence / use |
|---|---|---|---|
| Phones, beauty/perfume, air/ventilation | Black Friday coverage reported category growth of 14.7%, 13.4%, and 10.7% respectively during the reported period | 2026-11-27 | Secondary market reporting; candidate for manual TAG1 research only |
| Everyday essentials and hygiene | Toilet paper, moisturizers, fabric softeners, shampoo, cotton, hair oil, deodorant and toothpaste were cited among marketplace highlights | 2026-11-27 | Editorial coverage, not product-level partner proof |
| Video game consoles | GTA 6-related interest was reported alongside increased PS5 demand; consoles, smart TVs, and notebooks were among higher-value highlights | 2026-11-27 | Candidate category signal; verify SKU/catalog independently |
| Air conditioning and fans | Google-search interest reported up 87% and 84% week-over-week | 2026-11-26 | Search-interest signal, not intent authentication |
| 3D printers, electric motorcycles, Kindle, e-bikes, body splash | Reported search increases of 159%, 140%, 46%, 36%, and 21% year-over-year respectively | 2026-11-26 | Search-interest signal; review manually and verify supply |
| TikTok Shop / Black Friday tags | A third-party trend report described shopping-related tags as prominent in Brazil, including the Black Friday tag and the earlier 11.11 tag | 2026-11-21 | Lower-confidence, third-party social trend signal; campaign tag may be stale |

### Source references and limits

- Folha, 27 Nov 2026: [Black Friday ecommerce, everyday essentials and videogames](https://www1.folha.uol.com.br/mercado/2026/11/papel-higienico-e-videogames-sao-destaque-em-vendas-na-black-friday.shtml). Reports marketplace observations and category-level sales growth.
- Folha, 26 Nov 2026: [Search trends for consoles, cooling, 3D printers and electric mobility](https://www1.folha.uol.com.br/mercado/2026/11/gta-6-faz-buscas-por-consoles-dispararem-na-semana-da-black-friday-veja-os-mais-procurados.shtml). Summarizes Google search comparisons for the cited periods.
- DiscoTok, 21 Nov 2026: [Brazil TikTok shopping hashtags](https://discotok.com/en/blog/brazil-tiktok-trending-hashtags-20261121). Third-party estimate; not an official TikTok analytics export.

**Promotion gate:** No candidate may be published from this snapshot alone. Keep the source URL, capture date, region/period, method, manual-review status and freshness expiry attached to any later signal record. Public/manual observations cannot qualify as INT.1/INT.2, affiliate approval, sale, commission or payment.

## Supplemental manual snapshot — Brazil Black Friday, 2026-11-29

**Status:** manual research update; not ingested into the live ranking, catalog, campaign attribution or INT.1/INT.2.

Folha's report published 27 Nov and updated that evening describes the first 15 hours of Black Friday e-commerce as R$2.70 billion (+5.6% versus the same interval in 2025); the preceding day was reported at R$2.94 billion (+16.1%), with the combined periods totaling R$5.6 billion. It identifies a 11:00–12:00 sales peak and category growth for phones (+14.7%), beauty/perfumery (+13.4%), and air/ventilation (+10.7%). It also reports daily essentials/hygiene and videogames as prominent marketplace items; PS5 demand was linked to GTA 6. Small appliances, fashion/accessories, and home/construction declined in the cited comparison.

| Candidate | Current manual signal | Required next check |
|---|---|---|
| Hygiene/household essentials | Toilet paper, moisturizers, fabric softener, shampoo and cleaning products appeared in marketplace highlights | Verify individual SKU, authorized affiliate link, live stock and price |
| Phones | Category reported +14.7% | Verify current catalog and partner availability; no ranking promotion from category signal alone |
| Beauty/perfumery | Category reported +13.4% | Verify SKU, authorized partner offer, price, commission and availability |
| Air/ventilation | Category reported +10.7% | Verify current offers and source freshness |
| Gaming/consoles | PS5 and consoles mentioned with GTA 6-related demand | Verify product-level listing, authorized link and inventory |

### Source and provenance

- Folha, 27 Nov 2026, updated 21:58: [Black Friday 2026 e-commerce, hygiene and videogames](https://www1.folha.uol.com.br/mercado/2026/11/papel-higienico-e-videogames-sao-destaque-em-vendas-na-black-friday.shtml). Retrieved 2026-11-29. Reported results are market-level and partly based on marketplace statements and Confi/Neotrust survey data.

**Limits:** Market-level sales and search signals are not product-level demand proof, affiliate authorization, partner commission, conversion, payment, or authenticated INT.1/INT.2. Keep the snapshot manual, dated, region-scoped, reviewed and expiring; do not auto-promote offers or publish from this data.

## Supplemental manual snapshot — Brazil, 2026-11-29 (search interest vs. realized sales)

**Captured:** 2026-11-29T23:20:00-03:00. **Status:** public/manual research only. No ingestion into live TAG1/TAG2, catalog, campaign attribution or INT.1/INT.2.

### Google search-interest observations

Folha's 26 Nov report attributes the following comparisons to Google search data for Brazil:
- GTA 6 searches: +320% through 24 Nov versus the preceding week.
- Xbox Series S: +337% and PlayStation 5 Pro: +303% versus the same period in 2025; the cited window is 23–25 Nov.
- Air conditioning: +87% and fans: +84% week over week; portable air conditioners +343%, window units +323%, split units +125%, and air coolers +117%.
- Air fryers: -31% year over year; blenders: -16%; creatine: -24%.
- 3D printers: +159%, electric motorcycles: +140%, Kindle: +46%, e-bikes: +36%, and body splash: +21% year over year.
- Washer-dryers: +19% year over year; refrigerators: +4%; iPhone 17: +37%; notebooks: +1% year over year and +32% week over week.

These are search-interest comparisons, not unit sales, product-level conversion rates or affiliate intent.

### Reported Black Friday sales (different measurement)

Folha's 28 Nov report, citing Confi/Neotrust, states that Friday 27 Nov generated more than R$5.4 billion in online sales (+3% year over year) and 10.5 million orders (+10.5%). Average order value fell 5.5%, from R$549.83 to R$519.79. Department observations for that Friday:
- Home appliances: R$794.1 million (+6.1%).
- Telephony: R$451.8 million (+4.7%).
- Fashion/accessories: R$418.8 million (+2.4%).
- Beauty/perfumery: R$293.2 million (+21.2%).
- Sports/leisure: +11.5%; health: +10.4%; air/ventilation: +7.2%.
- Electronics: -18.4%; IT/computing: -13.9%; games: -1.2%.

**Important interpretation:** high console search growth (+337%/+303%) coexisted with a reported -1.2% in games sales for the Friday measurement. Search interest and realized sales are different signals and must not be merged into one score or treated as interchangeable.

### Sources and provenance

- Folha, 26 Nov 2026, 19:12: [Google search trends for consoles, cooling, 3D printers and electric mobility](https://www1.folha.uol.com.br/mercado/2026/11/gta-6-faz-buscas-por-consoles-dispararem-na-semana-da-black-friday-veja-os-mais-procurados.shtml). Retrieved 2026-11-29. Source reports Google Brazil search comparisons and periods.
- Folha C-Level, 28 Nov 2026, 16:33: [Black Friday online sales and category results](https://c-level.folha.uol.com.br/negocios/2026/11/black-friday-movimenta-r-54-bi-em-compras-online-alta-de-3-em-relacao-a-2025.shtml). Retrieved 2026-11-29. Source cites Confi/Neotrust; sales and order metrics are market-level.

**Use boundary:** Candidate categories may inform human-curated TAG1 research only after attaching source, geography, exact comparison window, capture time, reviewer and expiry. Do not derive TAG2 from search or sales reports. TAG2 requires an independent social signal source; Metricool post and SmartLink analytics returned no rows for 2026-11-23 through 2026-11-29 in this run. Do not infer affiliate approval, SKU availability, commission, conversion, payment or INT.1/INT.2 from these reports.

## Supplemental manual snapshot — Brazil Cyber Monday, 2026-11-30

**Captured:** 2026-11-30 (Brazil). **Status:** public/manual editorial research only; not ingested into TAG1/TAG2, catalog, campaign attribution or INT.1/INT.2.

### Market signal (Cyber Monday)
Folha/C-Level, citing Confi/Neotrust, reports a forecast of **R$ 1.8 billion** in Brazilian online sales for Cyber Monday (30 Nov), **+14% nominally versus 2025**. The report says more than half of companies offer Pix payment advantages and one-third offer discounts above 10% at checkout; these are survey observations, not verified product-level discounts or live inventory.

Other reported November figures in the same article:
- E-commerce sales from 1–27 Nov: R$ 49 billion (+14% year-over-year), with 167.8 million orders (+32.7%).
- 11.11: R$ 3.8 billion (+44.6%).
- Black Friday Friday: R$ 5.4 billion (+3%); 10.5 million orders (+10.5%).
- Average ticket for the Thursday+Friday combined period: -5.5% to R$ 519.79.

### Candidate editorial implications
- Prioritize manual research of **electronics/computing and other Cyber Monday-relevant categories**, but do not infer live stock, price, affiliate commission or partner authorization.
- Favor value comparisons and Pix discount claims only when the individual retailer/product page confirms the final price and payment terms.
- Avoid urgency claims or “discount verified” messaging without SKU-level current evidence.

### Source and provenance
- Folha/C-Level, 29 Nov 2026, 23:00: [Cyber Monday forecast and November e-commerce figures](https://c-level.folha.uol.com.br/negocios/2026/11/cyber-monday-a-xepa-da-black-friday-deve-girar-r-18-bi-em-vendas-online-diz-pesquisa.shtml). Retrieved 2026-11-30. Forecast and reported aggregate results attributed to Confi/Neotrust; article discusses payment/discount survey data.

**Gate:** this is aggregate market information and cannot authenticate INT.1/INT.2, affiliate approval, product availability, price, commission, conversion, sale or payment. Keep it manually reviewed, date- and region-scoped, and expire the signal after the event.


## Supplemental manual snapshot — consumer protection (Brazil, 2026-11-30)

**Captured:** 2026-11-30 (BRT). **Status:** public/manual editorial signal only; not ingested into TAG1/TAG2, INT.1/INT.2, catalog, attribution, or financial records.

### Official sources
- Senacon/MJSP, 18 Nov 2026: preventive notifications to major marketplaces and retail organizations asked for evidence of consumer safeguards around fraud, misleading advertising, offer fulfillment, delivery/cancellations, product mismatch, customer support and refunds. The notice also highlights price integrity, affiliate/influencer disclosure, and interface practices such as reset countdowns or unsubstantiated scarcity.
- Senacon/MJSP, 25 Nov 2026: the “Black Friday nas compras on-line” guide recommends comparing the final price including shipping, fees and interest; checking store reputation and official URLs; scrutinizing extreme discounts; confirming the payment recipient; checking delivery and return/refund terms; and keeping purchase records. The guide also explains the seven-day right of withdrawal for applicable online purchases.

### Editorial/product implications (manual review only)
- Display total price, shipping, fees, installment/interest terms and delivery estimates only when current and provider-confirmed; otherwise label them unavailable.
- Clearly identify affiliate/sponsored content.
- Do not use countdowns, “last units,” “discount verified,” or scarcity claims without current evidence.
- Add a reputation/official-store check and retain source, capture date, reviewer and expiry.

### Provenance and promotion gate
This is a government consumer-protection guideline, not demand or trend data. It may inform editorial quality and offer-comparison UX, but must not become TAG1/TAG2 score, INT.1/INT.2 evidence, affiliate approval, availability, conversion, sale, commission or payment. Manual snapshot expires for campaign use on 2026-12-07 unless reviewed again.

### Sources
- Senacon/MJSP, 18 Nov 2026: [preventive notifications for Black Friday](https://www.gov.br/mj/pt-br/assuntos/noticias/senacon-notifica-plataformas-e-varejistas-para-prevenir-problemas-durante-a-black-friday).
- Senacon/MJSP, 25 Nov 2026: [online shopping safety guide](https://www.gov.br/mj/pt-br/assuntos/noticias/senacon-lanca-cartilha-com-orientacoes-para-compras-seguras-na-black-friday).
