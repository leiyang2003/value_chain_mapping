# Memory

## Research Metadata

- bucket_id: `memory_hbm_dram`
- priority: Green
- research_status: reviewed
- quality_score: 8.0 / 10
- last_updated: 2026-06-30
- research_context: AI data center infrastructure only
- linked_taxonomy_node: `Compute / IT Equipment / Silicon > Memory`
- parent_node: `compute_it_equipment_silicon`

## Scope Lock

- Taxonomy description: High-bandwidth memory and DRAM required by AI accelerator systems.
- In scope: HBM, server DRAM for AI servers, accelerator memory attach, advanced packaging constraints where they affect AI data center accelerator supply.
- Out of scope: consumer memory, mobile memory, generic DRAM cycle unless used as proxy.
- Denominator note: Current node combines HBM and DRAM. HBM should become its own child node because it is the key AI-specific memory bottleneck.

## Executive Takeaway

HBM is the most important memory subsegment for AI data centers because it is directly attached to accelerators and has remained supply-constrained. SK hynix reported record 2025 results driven by AI memory including HBM and said it had secured full customer demand for its entire DRAM and NAND production for the following year. This node stays Green, but the taxonomy should split `hbm` from generic DRAM before company-level modeling.

## AI Data Center Relevance Check

- Evidence explicitly tied to AI data centers: yes
- Broad market data labeled as proxy: yes
- Growth drivers AI workload specific: yes
- Company exposure tied to AI data center demand: yes
- Non-AI evidence excluded/caveated: yes

## Market Size / Spend Pool

- Direct evidence: memory vendors disclose strong AI memory demand, but generally do not disclose AI data center-only HBM revenue.
- Proxy evidence: HBM market share and revenue estimates are useful but must be caveated as AI accelerator memory, not total data center memory.
- Confidence: high for growth and bottleneck importance; medium for exact spend pool.

## Demand Drivers

- More HBM stacks per accelerator generation.
- Higher bandwidth requirements for training and inference.
- Hyperscaler accelerator procurement.
- Server DRAM growth in AI nodes.
- Advanced packaging capacity tied to HBM integration.

## Bottlenecks / Constraints

- HBM wafer allocation and yield.
- Advanced packaging capacity.
- Qualification cycles with NVIDIA, AMD, and custom accelerator customers.
- Long capacity expansion timelines.

## Value Chain Subsegments

| Subsegment | AI data center relevance | Growth / constraint note | Evidence quality |
|---|---|---|---|
| HBM | Core memory attached to AI accelerators | Primary bottleneck and margin pool | High |
| Server DRAM | Supports AI servers and CPU-side memory | Important but less AI-specific | Medium |
| Advanced packaging | Integrates HBM with accelerators | Can constrain supply | Medium |

## Company Exposure

| Company | Ticker | Region | Role | AI data center exposure evidence | Confidence |
|---|---|---|---|---|---|
| SK hynix | 000660.KS | South Korea | HBM leader | AI memory and HBM cited as core growth driver | High |
| Micron | MU | US | HBM and DRAM supplier | HBM ramp tied to AI accelerator demand | Medium |
| Samsung Electronics | 005930.KS | South Korea | HBM/DRAM supplier | HBM qualification and capacity expansion relevant | Medium |

## Economics

- Pricing power: high in HBM while supply is tight.
- Margin clues: HBM is higher value-added than commodity DRAM.
- Customer concentration: high due to accelerator qualification and hyperscaler demand.
- Cyclicality: still exposed to memory supply cycles if capacity overshoots.

## Risks and Counterarguments

- HBM supply catches up faster than expected.
- Accelerator architectures reduce memory intensity.
- Customer qualification issues delay revenue.
- Commodity DRAM weakness obscures AI memory strength.

## Source Log

| Source | Publisher | Date | URL | Evidence type | Reliability | AI data center specificity |
|---|---|---|---|---|---|---|
| Q3 2025 financial results | SK hynix | 2025-10 | https://news.skhynix.com/sk-hynix-announces-3q25-financial-results/ | Company results | High | High |
| FY2025 financial results | SK hynix / PRNewswire | 2026-01 | https://www.prnewswire.com/news-releases/sk-hynix-announces-fy25-financial-results-posts-record-high-results-and-delivers-highest-shareholder-returns-302672384.html | Company results | High | High |
| HBM share and demand context | Tom's Hardware | 2026-06 | https://www.tomshardware.com/tech-industry/sk-hynix-passes-samsung-as-south-koreas-most-valuable-company-on-hbm-demand | Market context | Medium | High |

## Quality Checklist

- Covers full taxonomy description: yes
- Covers all included items or explains exclusions: yes
- Avoids name-only interpretation: yes
- Maintains AI data center context throughout: yes
- Uses direct evidence where available: yes
- Labels broad market data as proxy: yes
- Includes company exposure: yes
- Includes bottlenecks and risks: yes
- Reviewer notes: Split HBM into its own child node before detailed valuation work.
