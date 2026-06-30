# GPUs / Accelerators

## Research Metadata

- bucket_id: `gpus_accelerators`
- priority: Green
- research_status: reviewed
- quality_score: 8.5 / 10
- last_updated: 2026-06-30
- source_taxonomy_file: `docs/ai_data_center_spending.json`
- research_context: AI data center infrastructure only
- linked_taxonomy_node: `Compute / IT Equipment / Silicon > GPUs / Accelerators`
- parent_node: `compute_it_equipment_silicon`

## Scope Lock

- Taxonomy description: Dominant compute sub-bucket, including NVIDIA H100/B200/GB200-class accelerator clusters and comparable AI accelerators.
- In scope: AI GPUs, AI accelerators, accelerator modules/systems, data center GPU platforms, hyperscaler and AI cloud cluster procurement, performance-per-watt constraints.
- Out of scope: gaming GPUs, consumer graphics, generic semiconductor demand not tied to AI data center deployment.
- Denominator note: This is a sub-node within compute / IT equipment. Do not add accelerator share directly to facility CapEx without normalizing denominator.

## Executive Takeaway

GPUs / accelerators remain the single most important AI data center spending node. NVIDIA's fiscal 2026 Data Center revenue reached $194B in its annual review and its Q4 FY2026 Data Center revenue was $62.3B, up 75% year over year, confirming that accelerator-led AI infrastructure is still the dominant CapEx pool. The node deserves Green status because it is large, still growing quickly, and pulls through HBM, networking, power, rack design, and liquid cooling spend.

## AI Data Center Relevance Check

- Evidence explicitly tied to AI data centers: yes
- Broad market data labeled as proxy: yes
- Growth drivers AI workload / hyperscaler specific: yes
- Company exposure tied to AI data center demand: yes
- Non-AI evidence excluded or caveated: yes

## Market Size / Spend Pool

- Direct evidence: NVIDIA Data Center revenue is the strongest public proxy for AI accelerator demand, but includes networking and related systems, not only GPUs.
- Macro context: McKinsey estimates AI-specific data center infrastructure CapEx of about $5.2T through 2030, with technology developers/designers as the largest allocation.
- Spend interpretation: Accelerators are likely the largest subcomponent inside the compute / IT bucket; the exact split depends on whether full rack systems, networking, and support components are included.
- Confidence: high for importance and growth; medium for exact AI accelerator-only market size.

## Demand Drivers

- Scaling training clusters and inference capacity.
- Hyperscaler and AI cloud buildouts.
- Model size and multimodal workloads.
- Higher performance-per-watt requirements at constrained data center sites.
- Refresh cycles from H100/H200 to B-series/GB-series and future architectures.

## Bottlenecks / Constraints

- Advanced packaging and HBM availability.
- GPU allocation and hyperscaler concentration.
- Power density and liquid cooling readiness.
- Networking fabric bottlenecks for scale-out clusters.
- Export controls and regional supply restrictions.

## Value Chain Subsegments

| Subsegment | AI data center relevance | Growth / constraint note | Evidence quality |
|---|---|---|---|
| AI GPUs / accelerators | Core compute engine for training/inference clusters | Largest pull-through driver | High |
| Accelerator modules / boards | Converts silicon into deployable systems | Packaging and thermal constraints | Medium |
| Rack-scale accelerator systems | Bundles compute, networking, power, cooling | Increasingly sold as integrated platforms | High |
| Custom accelerators | Compete with GPUs in hyperscaler-specific workloads | Important but less broadly visible | Medium |

## Company Exposure

| Company | Ticker | Region | Role | AI data center exposure evidence | Confidence |
|---|---|---|---|---|---|
| NVIDIA | NVDA | US | Dominant AI accelerator and systems vendor | Data Center revenue growth and AI factory positioning | High |
| AMD | AMD | US | MI-series AI accelerator challenger | Data center GPU ramp, but lower visibility than NVIDIA | Medium |
| Broadcom | AVGO | US | Custom AI accelerators and networking silicon | AI semiconductor revenue includes custom accelerators and networking | Medium |
| Marvell | MRVL | US | Custom silicon / connectivity | AI custom silicon exposure, needs source-specific follow-up | Medium |

## Economics

- Pricing power: high while accelerator supply, HBM, and platform integration remain constrained.
- Margin clues: NVIDIA gross margins remain structurally high, though future competition and customer ASICs may pressure margins.
- Customer concentration: high, with hyperscalers and major AI labs dominating demand.
- Refresh cycle: fast relative to traditional servers because performance-per-watt gains matter.

## Risks and Counterarguments

- Hyperscaler custom ASICs reduce GPU share in some workloads.
- Supply eventually catches up, pressuring pricing.
- Inference optimization reduces compute intensity per task.
- Power and interconnection bottlenecks delay deployments.
- Export controls limit addressable geography.

## Source Log

| Source | Publisher | Date | URL | Evidence type | Reliability | AI data center specificity |
|---|---|---|---|---|---|---|
| NVIDIA Q4 FY2026 results | NVIDIA | 2026-02-25 | https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-fourth-quarter-and-fiscal-2026 | Company revenue | High | High |
| NVIDIA FY2026 annual review | NVIDIA | 2026 | https://s201.q4cdn.com/141608511/files/doc_financials/2026/ar/2026-Annual-Report-Web.pdf | Company annual report | High | High |
| The cost of compute | McKinsey | 2025 | https://www.mckinsey.com/industries/technology-media-and-telecommunications/our-insights/the-cost-of-compute-a-7-trillion-dollar-race-to-scale-data-centers | Macro CapEx | High | High |

## Quality Checklist

- Covers full taxonomy description: yes
- Covers all included items or explains exclusions: yes
- Avoids name-only interpretation: yes
- Maintains AI data center context throughout: yes
- Uses direct evidence where available: yes
- Labels broad market data as proxy: yes
- Includes company exposure: yes
- Includes bottlenecks and risks: yes
- Reviewer notes: Good launch-quality baseline. Exact accelerator-only market sizing needs deeper triangulation.
