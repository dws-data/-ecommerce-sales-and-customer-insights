# Findings & Recommendations
### Olist Brazilian E-Commerce: Analysis of 2016–2018 Data

---

## Executive Summary

This report presents findings and recommendations from an analysis of orders placed on the Olist Brazilian e-commerce marketplace between 2016 and 2018.

**Key Findings**
- The platform processed **95,000 orders** from **92,000 customers**, generating **R$13.05M in total revenue** across the observation period
- The business grew rapidly through 2017, peaking in November 2017, before plateauing at ~6,000–6,900 orders/month through 2018
- Revenue is heavily concentrated: São Paulo (SP), Rio de Janeiro (RJ) and Minas Gerais (MG) account for 63.5% of total revenue, with São Paulo (SP) alone contributing 38.4%
- Late delivery is strongly associated with poor reviews: 37.78% of 1-star reviews involved a late delivery, vs. just 3.0% of 5-star reviews (~12x difference)
- Repeat purchasing is rare: only 2.98% of customers placed more than one order

Full analysis and recommendations are detailed in the sections below.

---

## Regional Performance

**Revenue Concentration**

Revenue is heavily concentrated in Brazil's south-east. São Paulo (SP), Rio de Janeiro (RJ) and Minas Gerais (MG) together account for **63.5% of total revenue**, with São Paulo alone contributing **38.4%** (R$5.0M). The drop-off after the top three states is steep, reflecting Brazil's broader population and economic concentration in this region.

**Delivery Speed**

Delivery times vary sharply by state. Remote northern states are the slowest: Roraima (RR) averages **~29 days**, compared to São Paulo's **~9 days**. The gap is partly structural: northern states have weaker transport infrastructure and are geographically further from the main distribution hubs in the south-east.

**Speed vs. Prediction Accuracy**

Raw delivery speed alone doesn't tell the full story. The slowest states also tend to carry the most generous delivery estimates: Roraima (RR), despite taking ~29 days, typically arrives **~17 days ahead** of its estimated date. By contrast, Alagoas (AL) takes ~24 days to deliver but only arrives **~8 days early**, and Maranhão (MA) similarly arrives just **~9 days early**, the tightest buffers of the slow states. Both are also among the lowest-reviewed states on the platform (AL: 3.75, MA: 3.78), suggesting that when the buffer is thin, there is little room to recover if anything goes wrong, and customer satisfaction suffers as a result.

**Recommendation**

The remote northern states (Roraima (RR), Amapá (AP) and Amazonas (AM)) account for only **0.32% of total revenue combined** (R$41,800). Higher-priority targets are Bahia (BA, ~19 days), Pernambuco (PE, ~18 days), Ceará (CE, ~21 days) and Goiás (GO, ~15.5 days), mid-volume states that together represent **R$1.23M in revenue (~9.4%)**, where improving delivery reliability would have a meaningfully larger business impact.

**Note on business impact**

The primary mechanism is reputational: Q9 showed that late delivery is strongly associated with 1-star reviews (37.78% of 1-star reviews involved a late order, vs. 3.0% of 5-star). Better delivery reliability in these states should lift review scores, strengthening the platform's reputation and attracting more first-time buyers. This is an **acquisition lever**, not a retention one. As the Customer Insights section shows, repeat purchasing is rare even in São Paulo (where delivery averages ~9 days), suggesting that once delivery is reliable, customer retention requires a different approach entirely.

---

## Customer Insights

**Repeat Purchasing**

Repeat purchasing is rare across the platform: only **2,742 of 92,079 customers (2.98%)** placed more than one delivered order. This is not a regional anomaly: Q7 showed the rate is consistent across states, with even São Paulo (the fastest-delivery state, ~9 days) at just 3.07%. The repeat-purchase rate does tend to be slightly lower in slower-delivery states (Ceará: 1.61%, Maranhão: 1.73%), but even the highest-performing states barely exceed 3%. This confirms that low retention is a **platform-wide, structural pattern** rather than a delivery problem; improving logistics will not materially move the repeat-purchase needle.

**Customer Segmentation**

The RFM (Recency, Frequency, Monetary) segmentation model applied in Phase 3b provides a more actionable view of the customer base than order counts alone. Customers are grouped into six segments:

| Segment | Share | Description |
|---|---|---|
| Occasional | 32% | Low frequency, moderate recency; bought once, haven't returned |
| At Risk | 24% | Previously active customers who have gone quiet |
| New | 16% | Recent first-time buyers, not yet retained |
| Loyal | 15% | Regular buyers with consistent spend |
| Lost | 7% | Inactive for an extended period, unlikely to return |
| Champion | 7% | Highest frequency and spend; the most valuable customers |

Champions and Loyal customers together account for only **22% of the customer base** but represent a disproportionate share of revenue; these are the customers most worth protecting. The At Risk segment (23%) is the highest-priority re-engagement opportunity: they have demonstrated willingness to buy more than once but have since disengaged.

**Recommendation**

Customer strategy should follow a two-track approach. The first track is **acquisition**: improved delivery reliability in mid-volume states (as outlined in the Regional section) will lift review scores and marketplace reputation, drawing in more first-time buyers. The second track is **retention**: use the RFM segmentation to run targeted campaigns, with loyalty incentives for Champions and Loyal customers to maintain their engagement, and re-engagement campaigns for the At Risk segment (23% of the base) before they move into Lost. Attempting broad retention campaigns across all 92,000 customers is unlikely to be cost-effective given the structural one-time-purchase pattern; precision targeting of the segments most likely to respond is the more defensible approach.

---

## Operational Performance

**Delivery Performance**

Delivery speed and its relationship to review scores are covered in detail in the Regional Performance section. The headline finding is that late delivery is strongly associated with poor reviews: the late-delivery rate rises from 3.0% among 5-star reviews to 37.78% among 1-star reviews, a ~12x difference.

**Seller Quality**

Q10 identified a small cluster of consistently poor-performing sellers. Of the 1,350 sellers with at least 10 reviews, the worst offender has an 89.47% complaint rate (17 of 19 reviews are 1-star). Several others sit in the 55–80% range; this is a pattern of persistent underperformance, not isolated incidents. These sellers are identifiable and actionable: the platform has enough review data to flag them.

**Category Complaint Rates**

Complaint rates (% of reviews that are 1-star) vary meaningfully by product category. The platform average review score is **4.04**. The standout finding is `office_furniture`: a 21.04% complaint rate across 1,687 reviews, with an average review score of 3.62 (0.42 below the platform average, and the lowest of any category with a large enough sample to be reliable). `fashion_male_clothing` has a higher complaint rate (25.95%, avg score 3.70) but only 131 reviews, making it harder to draw firm conclusions. `fixed_telephony` (19.08%, 262 reviews, avg score 3.90) and `audio` (16.62%, 361 reviews, avg score 3.83) are also elevated with reasonable sample sizes, and both sit meaningfully below the platform average.

**Caveat**

Reviews are tied to orders, not individual items. In a multi-seller order, every seller in that order is attributed the same review score, regardless of which seller's item caused the complaint. Seller and category complaint rates should be treated as signals worth investigating, not definitive fault attribution.

**Recommendation**

Two actions follow from this analysis. First, introduce a seller quality threshold: any seller with a complaint rate above a defined threshold (e.g. 30%) past a minimum review count should trigger a review process, with persistent offenders removed from the platform. Second, `office_furniture` warrants a dedicated investigation: with 1,687 reviews and a 21% complaint rate, the volume rules out noise. The root cause is not known from this analysis alone, but a qualitative review of complaint text could identify recurring themes such as product quality issues, misleading listings, or delivery damage. Sentiment analysis on review comment text (see Phase 3c) would be a natural next step to surface these patterns systematically.

---

## Strategic Recommendations

This section directly answers the three overarching strategic questions from the project brief.

**Q11 — Which regions should receive more commercial investment?**

The highest-revenue states (SP, RJ, MG) already account for 63.5% of platform revenue and, based on their delivery times, appear well-served by existing logistics; incremental investment here faces diminishing returns. At the other extreme, the remote northern states (RR, AP, AM) contribute just 0.32% of revenue combined, and their slow delivery times are largely structural, making meaningful improvement costly relative to the revenue at stake.

The strongest case for commercial investment is the mid-tier states: Bahia (BA), Pernambuco (PE), Ceará (CE) and Goiás (GO). Together they represent R$1.23M in revenue (~9.4% of the platform total), with delivery times ranging from ~15.5 days (GO) to ~21 days (CE). Crucially, their delivery buffers are reasonable at 12-13 days ahead of estimate, meaning the estimates are not dangerously tight and improvement is achievable without the structural constraints of the deep north. Faster, more reliable delivery in these states should lift review scores, strengthen the platform's regional reputation, and attract more first-time buyers, growing a revenue base that already justifies the investment.

**Q12 — Which customer groups should be targeted for retention campaigns?**

The RFM segmentation identifies three groups worth targeting, in priority order. First, the **At Risk segment (23% of customers)**: these customers have previously used the platform but have since gone quiet, making them the highest-priority re-engagement opportunity. Second, **Champions and Loyal customers (21% combined)**: these are the platform's most valuable customers and the priority for retention; targeted loyalty incentives should focus here to protect this revenue before these customers disengage. Third, the **New segment (15%)**: recent first-time buyers who haven't yet formed a habit — timely follow-up campaigns (e.g. personalised recommendations shortly after their first order) may improve early-stage retention before they drift into Occasional or At Risk.

Broad campaigns targeting all 92,000 customers are unlikely to be cost-effective. The structural one-time-purchase pattern means most customers will not respond regardless of incentive; precision targeting of the three segments above is the more defensible approach.

**Q13 — Which operational areas require the most urgent improvement?**

The operational analysis in this project was scoped to delivery performance and complaint rates; other operational dimensions (cancellation rates, seller response times, payment failures) were not covered and may surface additional priorities if examined.

Within the scope of this analysis, three areas stand out in priority order.

**1. Seller quality (most urgent).** A small cluster of sellers with persistently high complaint rates is identifiable from existing review data and actionable immediately, with no external dependencies. Introducing a complaint rate threshold and a review process for sellers who breach it requires only a policy decision and can be implemented without changes to logistics or infrastructure.

**2. Delivery reliability in mid-tier states.** The late-delivery rate is the strongest operational signal in the data: 37.78% of 1-star reviews involved a late order vs. 3.0% of 5-star reviews. Improving on-time delivery in BA, PE, CE and GO would lift review scores, strengthen regional reputation, and support customer acquisition in markets that already generate meaningful revenue. This is a longer-term intervention requiring logistics coordination.

**3. Office furniture complaint investigation.** With a 21% complaint rate across 1,687 reviews and an average score of 3.62 against a platform average of 4.04, the volume and consistency of complaints in this category warrants a dedicated investigation. Sentiment analysis of review comment text (Phase 3c) is the recommended next step to identify whether the root cause lies in product quality, listing accuracy, or delivery handling.

---
