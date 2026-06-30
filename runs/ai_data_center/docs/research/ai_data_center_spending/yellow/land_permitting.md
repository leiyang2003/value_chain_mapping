# Land Acquisition & Permitting

## Research Metadata

- bucket_id: `land_permitting`
- priority: Yellow
- research_status: reviewed
- quality_score: 7.5 / 10
- last_updated: 2026-06-30
- source_taxonomy_file: `docs/ai_data_center_spending.json`
- research_context: AI data center infrastructure only
- linked_taxonomy_node: `Facility / Construction / Site Development > Land Acquisition & Permitting`
- parent_node: `facility_construction_site_development`

## Scope Lock

This research covers the full taxonomy node definition under the context of AI data center infrastructure only.

- Taxonomy description: Site selection, land acquisition, zoning, environmental approvals, and permitting.
- Explicitly in scope for AI data centers: AI data center site selection, land acquisition, zoning, environmental permits, water/power access, community approvals, and speed-to-power constraints.
- Explicitly out of scope: Generic real estate development not tied to AI data center infrastructure.
- Denominator / spend-scope notes: Use this note for node-specific qualitative coverage. Market sizing is handled separately in `market_sizing/`.
- Research interpretation: The node must be evaluated by how it enables AI data center buildout, not by broad end-market demand.

## Executive Takeaway

Land & Permitting is Yellow because it can block projects even when capital and hardware are available. The key AI data center context is speed-to-power: land value increasingly depends on power access, grid queue position, community support, water availability, and permitting feasibility.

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

Power-ready land; zoning; environmental approval; water rights; community support; utility queue position.

## Company Exposure

Digital Realty; Equinix; QTS/Blackstone; Vantage; Compass; CyrusOne; land developers and local utilities.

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
| North America Data Center Trends H2 2025 | CBRE | 2026 | https://www.cbre.com/insights/books/north-america-data-center-trends-h2-2025 | Market/company context | High | High |
| 2026 data center outlook | JLL | 2026 | https://www.jll.com/en-us/insights/market-outlook/data-center-outlook | Market/company context | High | High |
| Global Data Center Trends 2025 | CBRE | 2025 | https://www.cbre.com/insights/reports/global-data-center-trends-2025 | Market/company context | High | High |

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
- Final quality score: 7.5 / 10
- Reviewer notes: Reviewed baseline. Use separate market sizing workflow for low/base/high estimates and company revenue translation.

## Open Questions

- What portion of this node's broad market is directly attributable to AI data center buildout?
- Which companies disclose enough AI data center-specific evidence to support market share estimates?
