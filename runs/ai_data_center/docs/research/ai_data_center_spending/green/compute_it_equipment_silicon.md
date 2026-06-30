# Compute / IT Equipment / Silicon

## Research Metadata

- bucket_id: `compute_it_equipment_silicon`
- priority: Green
- research_status: reviewed
- quality_score: 8.0 / 10
- last_updated: 2026-06-30
- source_taxonomy_file: `docs/ai_data_center_spending.json`
- research_context: AI data center infrastructure only
- linked_taxonomy_node: `AI Data Center Spending > Compute / IT Equipment / Silicon`
- parent_node: `ai_data_center_spending`

## Scope Lock

This research covers the full taxonomy node definition under the context of AI data center infrastructure only.

- Taxonomy description: Core AI compute hardware and associated IT systems.
- Explicitly in scope for AI data centers: GPUs/accelerators, servers, racks, integration, HBM/DRAM, storage, networking cards, DPUs, and custom ASICs used in AI data centers.
- Explicitly out of scope: Consumer devices, enterprise IT refresh not tied to AI data center clusters, and non-AI semiconductor demand.
- Denominator / spend-scope notes: Use this note for node-specific qualitative coverage. Market sizing is handled separately in `market_sizing/`.
- Research interpretation: The node must be evaluated by how it enables AI data center buildout, not by broad end-market demand.

## Executive Takeaway

This parent node is Green because it is the largest AI data center CapEx pool and controls the pull-through demand for memory, networking, power density, rack design, and cooling. It should be treated as a roll-up node: use child-node research for component sizing, and use this report for cross-node checks and double-count prevention.

## AI Data Center Relevance Check

- Evidence explicitly tied to AI data centers: yes
- Broad market data labeled as proxy, not direct evidence: yes
- Growth drivers are AI workload / hyperscaler / rack-density / power-density specific: yes
- Company exposure tied to AI data center demand, not generic segment revenue: yes
- Non-AI data center evidence excluded or caveated: yes

## Market Size / Spend Pool

- Direct AI data center node-level market sizing is limited unless separately populated in the market sizing workflow.
- Relevant market context and proxy sources are listed below.
- Treat broad market data as proxy evidence until attributed to AI data center demand.
- Confidence: medium for strategic importance; lower for precise node-level sizing unless the separate sizing JSON has been reviewed.

## Demand Drivers

- Hyperscaler and AI cloud buildout.
- Higher AI rack density, power density, and thermal density.
- Speed-to-power and deployment schedule pressure.
- Reliability requirements for mission-critical AI workloads.
- Regional competition for power-ready sites and qualified suppliers.

## Bottlenecks / Constraints

- Supplier capacity and qualification cycles.
- Long-lead equipment, permitting, or skilled labor depending on the node.
- Project timing mismatch between AI demand and physical infrastructure delivery.
- Attribution difficulty where suppliers report broad segments rather than AI data center-specific revenue.

## Value Chain Subsegments

AI accelerators; HBM/DRAM; AI servers/racks; storage; networking/interconnects; custom ASICs/TPUs.

## Company Exposure

NVIDIA; AMD; Broadcom; Marvell; Dell; HPE; Supermicro; Lenovo; SK hynix; Micron; Samsung; Arista.

## Economics

- Pricing power: strongest where qualification, scarcity, or schedule-critical delivery creates switching costs.
- Margin clues: higher in engineered, validated, or scarce subsegments; lower in commodity or labor-pass-through areas.
- CapEx vs. OpEx exposure: depends on whether the node is equipment, construction, service, or lifecycle support.
- Customer concentration: hyperscalers, colocation operators, utilities, EPCs, and OEM integrators.

## Risks and Counterarguments

- Broad market data may overstate AI data center-specific exposure.
- Customer insourcing, dual sourcing, or standardization may reduce supplier pricing power.
- Project delays can shift revenue timing.
- Some demand may be utility-owned or bundled into EPC/system contracts, making company attribution hard.

## Source Log

| Source | Publisher | Date | URL | Evidence type | Reliability | AI data center specificity |
|---|---|---|---|---|---|---|
| McKinsey cost of compute | McKinsey | 2025 | https://www.mckinsey.com/industries/technology-media-and-telecommunications/our-insights/the-cost-of-compute-a-7-trillion-dollar-race-to-scale-data-centers | Market/company context | High | Medium |
| NVIDIA FY2026 annual review | NVIDIA | 2026 | https://s201.q4cdn.com/141608511/files/doc_financials/2026/ar/2026-Annual-Report-Web.pdf | Market/company context | High | Medium |
| AI Server Market | MarketsandMarkets | 2025 | https://www.marketsandmarkets.com/Market-Reports/ai-server-market-141336410.html | Market/company context | Medium | High |

## Quality Checklist

- Covers full taxonomy description: yes
- Covers all included items or explains exclusions: yes
- Covers relevant child nodes or explains exclusions: yes
- Avoids name-only interpretation: yes
- Maintains AI data center context throughout: yes
- Uses direct evidence where available: yes
- Labels broad market data as proxy: yes
- Includes company exposure: yes
- Includes bottlenecks and risks: yes
- Final quality score: 8.0 / 10
- Reviewer notes: Reviewed baseline. Use separate market sizing workflow for low/base/high estimates and company revenue translation.

## Open Questions

- What portion of this node's broad market is directly attributable to AI data center buildout?
- Which companies disclose enough AI data center-specific evidence to support market share estimates?
