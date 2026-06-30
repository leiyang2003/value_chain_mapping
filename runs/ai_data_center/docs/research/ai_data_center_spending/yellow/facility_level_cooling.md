# Facility-Level Systems

## Research Metadata

- bucket_id: `facility_level_cooling`
- priority: Yellow
- research_status: reviewed
- quality_score: 7.5 / 10
- last_updated: 2026-06-30
- research_context: AI data center infrastructure only
- linked_taxonomy_node: `Cooling / Thermal Management > Facility-Level Systems`
- parent_node: `cooling_thermal_management`
- covers_user_target: CDUs / facility liquid-cooling systems

## Scope Lock

- Taxonomy description: Chillers, CRAC/CRAH units, CDUs, heat exchangers, dry coolers, and cooling towers.
- In scope: CDUs, chillers, heat exchangers, dry coolers, cooling towers, facility heat rejection for high-density AI data centers.
- Out of scope: general commercial HVAC and non-data-center building systems.
- Denominator note: CDUs are more AI-specific than legacy facility cooling and may deserve a standalone Green child node.

## Executive Takeaway

Facility-level cooling is Yellow overall but CDUs are Green-candidate. AI data centers need a facility-side thermal chain that can accept heat from rack-level liquid loops and reject it efficiently. CDUs sit at the critical interface between facility water systems and rack/server liquid cooling, while chillers, heat exchangers, dry coolers, and cooling towers determine site-level heat rejection capacity.

## AI Data Center Relevance Check

- Evidence explicitly tied to AI data centers: yes for CDUs/liquid cooling; mixed for legacy facility systems
- Broad market data labeled as proxy: yes
- Growth drivers rack-density specific: yes
- Company exposure tied to AI data center demand: yes
- Non-AI evidence excluded/caveated: yes

## Market Size / Spend Pool

- Liquid-cooling market reports provide proxy growth estimates.
- Facility equipment vendors disclose AI data center thermal demand qualitatively more often than node-specific revenue.
- Confidence: medium for CDUs; medium-low for full facility cooling market split.

## Demand Drivers

- Direct-to-chip adoption.
- Rack densities beyond air cooling.
- PUE and water-use constraints.
- Retrofitting existing facilities for AI loads.
- Need for reliable heat rejection at campus scale.

## Bottlenecks / Constraints

- CDU manufacturing and qualification.
- Chiller and heat exchanger lead times.
- Site water constraints.
- Integration between server OEM designs and facility loops.
- Commissioning expertise.

## Value Chain Subsegments

| Subsegment | AI data center relevance | Growth / constraint note | Evidence quality |
|---|---|---|---|
| CDUs | Bridge facility loops and rack liquid cooling | Most AI-specific subsegment | High |
| Heat exchangers | Move heat between loops | Critical for reliability | Medium |
| Chillers | Heat rejection where free cooling insufficient | Site-specific demand | Medium |
| Dry coolers / cooling towers | Campus-scale heat rejection | Water and climate constraints | Medium |
| CRAC/CRAH | Hybrid or legacy role | Less AI-specific | Low-Medium |

## Company Exposure

| Company | Ticker | Region | Role | AI data center exposure evidence | Confidence |
|---|---|---|---|---|---|
| Vertiv | VRT | US | CDUs, thermal systems | Strong AI thermal exposure | High |
| Schneider Electric | SU.PA | Europe | Data center cooling infrastructure | Broad data center exposure | Medium |
| Johnson Controls | JCI | US/Ireland | Chillers/building systems | Data center cooling exposure; AI share unclear | Medium |
| Trane Technologies | TT | US/Ireland | Chillers and thermal systems | Data center exposure; AI-specific share unclear | Medium |
| Modine | MOD | US | Data center cooling equipment | Higher data center thermal exposure | Medium |

## Economics

- Pricing power: strongest in CDUs and engineered liquid-cooling systems.
- Margin clues: higher when systems are validated for hyperscale AI deployments.
- Customer concentration: hyperscalers, colocation operators, OEM integrators.
- Replacement cycle: tied to AI retrofit and new-build phases.

## Risks and Counterarguments

- Legacy cooling components may remain commoditized.
- Direct-to-chip architectures could shift value away from some facility-level equipment.
- Water constraints may force alternative heat rejection approaches.
- Retrofit complexity can slow deployment.

## Source Log

| Source | Publisher | Date | URL | Evidence type | Reliability | AI data center specificity |
|---|---|---|---|---|---|---|
| Data center liquid cooling market | MarketsandMarkets | 2025 | https://www.marketsandmarkets.com/Market-Reports/data-center-liquid-cooling-market-84374345.html | Market proxy | Medium | High |
| 2025 annual report | Vertiv | 2026 | https://investors.vertiv.com/financial-information/annual-reports | Company exposure | High | High |
| Ecolab acquisition of CoolIT | Ecolab | 2026 | https://www.ecolab.com/news/2026/02/ecolab-to-acquire-coolit-systems | Transaction / liquid cooling | High | High |

## Quality Checklist

- Covers full taxonomy description: yes
- Covers CDUs and facility systems: yes
- Avoids name-only interpretation: yes
- Maintains AI data center context: yes
- Labels broad market data as proxy: yes
- Includes company exposure: yes
- Includes bottlenecks and risks: yes
- Reviewer notes: Reviewed. Recommend splitting CDUs into a standalone Green node.
