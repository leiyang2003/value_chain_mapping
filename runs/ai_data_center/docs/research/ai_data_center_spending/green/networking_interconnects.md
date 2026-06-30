# Networking & Interconnects

## Research Metadata

- bucket_id: `networking_interconnects`
- priority: Green
- research_status: reviewed
- quality_score: 8.5 / 10
- last_updated: 2026-06-30
- research_context: AI data center infrastructure only
- linked_taxonomy_node: `Compute / IT Equipment / Silicon > Networking & Interconnects`
- parent_node: `compute_it_equipment_silicon`
- covers_user_target: Networking: switches, optics, interconnects

## Scope Lock

- Taxonomy description: Switches, fabrics, cables, optics, photonics, DPUs, and SmartNICs used to connect accelerator clusters.
- In scope: AI cluster switches, InfiniBand/Ethernet fabrics, copper DAC/AEC, optical transceivers, 800G/1.6T optics, co-packaged optics, silicon photonics, DPUs, SmartNICs.
- Out of scope: campus networking, office enterprise networking, generic telecom unless tied to AI data center fabric demand.
- Denominator note: Often 10-20% within IT/compute bucket; do not treat as a share of total CapEx unless normalized.

## Executive Takeaway

Networking & Interconnects is Green because large AI clusters are only useful if accelerators can communicate at extremely high bandwidth and low latency. The node benefits from scale-out cluster growth, 800G/1.6T optics, Ethernet vs. InfiniBand competition, and increasing power constraints in interconnect. It is also one of the clearest second-order beneficiaries after GPUs and HBM.

## AI Data Center Relevance Check

- Evidence explicitly tied to AI data centers: yes
- Broad market data labeled as proxy: yes
- Growth drivers cluster-specific: yes
- Company exposure tied to AI data center demand: yes
- Non-AI evidence excluded/caveated: yes

## Market Size / Spend Pool

- Data center switch, AI networking, and optical transceiver market estimates are useful but often broader than AI data centers.
- Company disclosures from NVIDIA, Broadcom, Arista, and optical suppliers provide directional evidence.
- Confidence: high for importance and growth; medium for exact AI-only spend.

## Demand Drivers

- Larger GPU clusters.
- East-west traffic inside AI training and inference clusters.
- Migration to 800G and 1.6T optics.
- Ethernet AI fabric adoption alongside InfiniBand.
- Power reduction via silicon photonics and co-packaged optics.

## Bottlenecks / Constraints

- Optical transceiver supply and qualification.
- Power consumption of high-speed networking.
- Ethernet vs. InfiniBand architecture choices.
- Software stack and congestion management.
- Customer concentration among hyperscalers.

## Value Chain Subsegments

| Subsegment | AI data center relevance | Growth / constraint note | Evidence quality |
|---|---|---|---|
| Switches / fabrics | Core cluster scale-out layer | High demand from AI clusters | High |
| Copper DAC/AEC | Short-reach connectivity | Power/cost advantage at short reach | Medium |
| Optical transceivers | Needed for high-speed cluster links | 800G/1.6T growth | High |
| CPO / silicon photonics | Reduces power and improves bandwidth density | Emerging, timing uncertain | Medium |
| DPUs / SmartNICs | Offload, security, management | Strategic but less visible | Medium |

## Company Exposure

| Company | Ticker | Region | Role | AI data center exposure evidence | Confidence |
|---|---|---|---|---|---|
| NVIDIA | NVDA | US | InfiniBand/Ethernet networking plus GPUs | Data Center includes networking; AI cluster fabric exposure | High |
| Broadcom | AVGO | US | Ethernet switch ASICs, custom silicon, optics adjacency | AI semiconductor revenue includes networking | High |
| Arista Networks | ANET | US | Cloud/AI data center Ethernet switching | AI networking demand in cloud titans | High |
| Cisco | CSCO | US | Ethernet, optics, data center networking | AI data center exposure, but broader enterprise mix | Medium |
| Coherent / Lumentum / Marvell | COHR/LITE/MRVL | US | Optics, photonics, DSPs/connectivity | AI data center optics exposure | Medium |

## Economics

- Pricing power: strongest in advanced switch silicon, AI fabrics, 800G/1.6T optics, and qualified designs.
- Margin clues: merchant silicon and proprietary networking stacks can capture high value; some optics components are cyclical.
- Customer concentration: hyperscalers and large AI labs.
- Refresh cycle: tied to accelerator generations and bandwidth requirements.

## Risks and Counterarguments

- Hyperscalers dual-source or internalize designs.
- Ethernet commoditization pressures margins.
- Optical supply catches up and pricing normalizes.
- Alternative cluster architectures reduce networking intensity.

## Source Log

| Source | Publisher | Date | URL | Evidence type | Reliability | AI data center specificity |
|---|---|---|---|---|---|---|
| NVIDIA FY2026 annual review | NVIDIA | 2026 | https://s201.q4cdn.com/141608511/files/doc_financials/2026/ar/2026-Annual-Report-Web.pdf | Company exposure | High | High |
| AI networking commentary | Dell'Oro Group | 2025-2026 | https://www.delloro.com/ | Market proxy | Medium | High |
| Arista annual reports | Arista Networks | 2026 | https://investors.arista.com/financial-information/annual-reports | Company exposure | High | High |
| Broadcom annual reports | Broadcom | 2025 | https://investors.broadcom.com/financial-information/annual-reports | Company exposure | High | High |

## Quality Checklist

- Covers full taxonomy description: yes
- Covers switches, optics, interconnects, DPUs/SmartNICs: yes
- Avoids name-only interpretation: yes
- Maintains AI data center context: yes
- Labels broad market data as proxy: yes
- Includes company exposure: yes
- Includes bottlenecks and risks: yes
- Reviewer notes: Strong launch note. Next pass should quantify AI networking share by vendor.
