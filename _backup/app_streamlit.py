from __future__ import annotations

import json
from html import escape
from pathlib import Path
from urllib.parse import quote
from typing import Any

import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

try:
    import plotly.express as px
except ModuleNotFoundError:
    px = None


ROOT = Path(__file__).resolve().parent
RUNS = ROOT / "runs"
OUTPUTS = ROOT / "outputs"
DOCS = ROOT / "docs"

PRIORITY_ORDER = {"Green": 0, "Yellow": 1, "Pink": 2}
PRIORITY_STYLES = {
    "Green": {"label": "Green - very important", "class": "priority-green"},
    "Yellow": {"label": "Yellow - important", "class": "priority-yellow"},
    "Pink": {"label": "Pink - okish", "class": "priority-pink"},
}
RESEARCH_PRIORITY = {
    "compute_it_equipment_silicon": {
        "priority": "Green",
        "note": "Largest spend pool and the main driver of AI facility CapEx.",
    },
    "gpus_accelerators": {
        "priority": "Green",
        "note": "Biggest single sub-node inside compute; directly drives accelerator cluster economics.",
    },
    "memory_hbm_dram": {
        "priority": "Green",
        "note": "HBM is supply-constrained, high value-density, and tightly attached to accelerator growth.",
    },
    "networking_interconnects": {
        "priority": "Green",
        "note": "Scale-out AI clusters require high-value switches, fabrics, optics, and interconnects.",
    },
    "power_electrical_infrastructure": {
        "priority": "Green",
        "note": "One of the most important deployment bottlenecks; power availability gates AI data center growth.",
    },
    "transformers_high_voltage_equipment": {
        "priority": "Green",
        "note": "Power transformers and high-voltage equipment have long lead times and can gate AI campus energization.",
    },
    "switchgear_substations": {
        "priority": "Green",
        "note": "Switchgear and substation integration are project-critical bottlenecks for AI data center interconnection and campus power distribution.",
    },
    "grid_interconnection": {
        "priority": "Green",
        "note": "Strategic bottleneck that determines project timing, location advantage, and feasible capacity.",
    },
    "onsite_generation_hybrids": {
        "priority": "Green",
        "note": "Behind-the-meter power becomes more important as hyperscalers try to bypass grid queues.",
    },
    "cooling_thermal_management": {
        "priority": "Green",
        "note": "Fast-growing bottleneck as rack densities move toward liquid cooling requirements.",
    },
    "rack_server_level_cooling": {
        "priority": "Green",
        "note": "Direct-to-chip, manifolds, rear-door cooling, and immersion become design constraints for AI racks.",
    },
    "pumps_piping_fluids": {
        "priority": "Green",
        "note": "Attractive less-obvious alpha node across coolants, quick disconnects, pumps, piping, and specialty components.",
    },
    "servers_racks_systems_integration": {
        "priority": "Yellow",
        "note": "Large spend pool, but integration and assembly economics may have thinner margin capture.",
    },
    "custom_asics_tpus": {
        "priority": "Yellow",
        "note": "Strategically important, but public exposure is harder to isolate because much design is hyperscaler-led.",
    },
    "storage_ssd_nvme": {
        "priority": "Yellow",
        "note": "Necessary and sizable, but less obviously the binding constraint than GPUs, HBM, power, cooling, and networking.",
    },
    "power_distribution": {
        "priority": "Yellow",
        "note": "PDUs, busways, and cabling matter, but sit below substations and high-voltage equipment in bottleneck severity.",
    },
    "backup_redundancy": {
        "priority": "Yellow",
        "note": "UPS, generators, and BESS are important, though the growth signal is less AI-specific.",
    },
    "facility_level_cooling": {
        "priority": "Yellow",
        "note": "Chillers, CDUs, heat exchangers, and heat rejection matter; CDUs may deserve Green when split out.",
    },
    "thermal_materials_controls": {
        "priority": "Yellow",
        "note": "Good niche area around TIMs and monitoring, but likely smaller and more fragmented.",
    },
    "land_permitting": {
        "priority": "Yellow",
        "note": "Critical to deployment, but harder to convert into clean product or listed-company exposure.",
    },
    "civil_structural": {
        "priority": "Yellow",
        "note": "Large enough to track, but slower-growth and more local/project-based.",
    },
    "professional_services": {
        "priority": "Yellow",
        "note": "Important for execution and commissioning, but strongest only where scarce specialist expertise exists.",
    },
    "facility_construction_site_development": {
        "priority": "Pink",
        "note": "Necessary broad bucket, but less differentiated unless power access or specialized AI build capability is isolated.",
    },
    "general_mechanical_systems": {
        "priority": "Pink",
        "note": "Required infrastructure, but less AI-specific than liquid cooling and electrical systems.",
    },
    "other_site_infrastructure": {
        "priority": "Pink",
        "note": "Useful completeness bucket, but usually not a primary launch research target.",
    },
    "orchestration_management": {
        "priority": "Pink",
        "note": "Operationally important, but this CapEx taxonomy is not the best frame for software.",
    },
    "security_compliance": {
        "priority": "Pink",
        "note": "Required, but not a large or fast-growing AI-specific bottleneck.",
    },
    "miscellaneous_lifecycle_items": {
        "priority": "Pink",
        "note": "Testing, warranties, and spares are useful for completeness but low priority for launch research.",
    },
    "software_services_other": {
        "priority": "Pink",
        "note": "Smaller CapEx share; better researched separately as lifecycle software and services.",
    },
}


def value_chain_path(topic: str) -> Path:
    run_output = RUNS / topic / "outputs" / "value_chain.json"
    if run_output.exists():
        return run_output
    run_root = RUNS / topic / "value_chain.json"
    if run_root.exists():
        return run_root
    return OUTPUTS / topic / "value_chain.json"


def available_topics() -> list[str]:
    topics = set()
    if RUNS.exists():
        for path in RUNS.iterdir():
            if (path / "outputs" / "value_chain.json").exists() or (path / "value_chain.json").exists():
                topics.add(path.name)
    if OUTPUTS.exists():
        for path in OUTPUTS.iterdir():
            if (path / "value_chain.json").exists():
                topics.add(path.name)
    return sorted(topics)


def load_value_chain(topic: str) -> dict[str, Any]:
    with value_chain_path(topic).open("r", encoding="utf-8") as handle:
        return json.load(handle)


def topic_label(topic: str) -> str:
    try:
        data = load_value_chain(topic)
    except (FileNotFoundError, json.JSONDecodeError, KeyError):
        return topic.replace("_", " ").title()
    return data.get("topic", {}).get("topic") or topic.replace("_", " ").title()


def load_spending_breakdown(topic: str) -> dict[str, Any] | None:
    candidates = [
        RUNS / topic / "docs" / "ai_data_center_spending.json",
        DOCS / "ai_data_center_spending.json",
    ]
    path = next((candidate for candidate in candidates if candidate.exists()), None)
    if path is None:
        return None
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def load_research_index(topic: str) -> dict[str, dict[str, Any]]:
    candidates = [
        RUNS / topic / "docs" / "research" / "ai_data_center_spending" / "research_index.json",
        DOCS / "research" / "ai_data_center_spending" / "research_index.json",
    ]
    path = next((candidate for candidate in candidates if candidate.exists()), None)
    if path is None:
        return {}
    with path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    return {item["bucket_id"]: item for item in data.get("research_items", [])}


def load_market_sizing(topic: str) -> list[dict[str, Any]]:
    candidates = [
        RUNS
        / topic
        / "docs"
        / "research"
        / "ai_data_center_spending"
        / "market_sizing"
        / "market_sizing_summary.json",
        DOCS / "research" / "ai_data_center_spending" / "market_sizing" / "market_sizing_summary.json",
    ]
    path = next((candidate for candidate in candidates if candidate.exists()), None)
    if path is None:
        return []
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def load_company_node_revenue(topic: str) -> list[dict[str, Any]]:
    candidates = [
        RUNS
        / topic
        / "docs"
        / "research"
        / "ai_data_center_spending"
        / "market_sizing"
        / "company_node_revenue.json",
        DOCS / "research" / "ai_data_center_spending" / "market_sizing" / "company_node_revenue.json",
    ]
    path = next((candidate for candidate in candidates if candidate.exists()), None)
    if path is None:
        return []
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def flatten_tree(node: dict[str, Any], depth: int = 0) -> list[dict[str, Any]]:
    rows = [{k: v for k, v in node.items() if k != "children"} | {"depth": depth}]
    for child in node.get("children", []):
        rows.extend(flatten_tree(child, depth + 1))
    return rows


def pct_range_text(value: dict[str, Any] | None) -> str:
    if not value:
        return ""
    low = value.get("low")
    high = value.get("high")
    qualifier = value.get("qualifier")
    if low is None and high is None:
        return ""
    if low == high or high is None:
        text = f"{low}%"
    else:
        text = f"{low}-{high}%"
    if qualifier:
        text = f"{text} {qualifier}"
    return text


def compact_usd(value: int | float | None) -> str:
    if value is None:
        return ""
    abs_value = abs(value)
    if abs_value >= 1_000_000_000_000:
        return f"${value / 1_000_000_000_000:.1f}T"
    if abs_value >= 1_000_000_000:
        return f"${value / 1_000_000_000:.1f}B"
    if abs_value >= 1_000_000:
        return f"${value / 1_000_000:.0f}M"
    return f"${value:,.0f}"


def usd_range_text(value: dict[str, Any] | None) -> str:
    if not value:
        return ""
    low = value.get("low")
    high = value.get("high")
    qualifier = value.get("qualifier")
    if low is None and high is None:
        return ""
    if low == high or high is None:
        text = compact_usd(low)
    else:
        text = f"{compact_usd(low)}-{compact_usd(high)}"
    if qualifier:
        text = f"{text} {qualifier}"
    return text


def priority_for_node(node: dict[str, Any]) -> dict[str, str]:
    return RESEARCH_PRIORITY.get(
        node.get("bucket_id", ""),
        {
            "priority": "Pink",
            "note": "Not yet prioritized; treat as a lower-priority completeness node until research says otherwise.",
        },
    )


def add_priority_to_tree(
    node: dict[str, Any],
    research_index: dict[str, dict[str, Any]],
    sizing_index: dict[str, dict[str, Any]] | None = None,
) -> dict[str, Any]:
    priority = priority_for_node(node)
    research = research_index.get(node.get("bucket_id", ""), {})
    sizing = (sizing_index or {}).get(node.get("bucket_id", ""), {})
    enriched = node | {
        "research_priority": priority["priority"],
        "critical_note": priority["note"],
        "research_status": research.get("status", ""),
        "research_file": research.get("research_file", ""),
        "research_target": research.get("research_target", ""),
        "market_sizing": sizing,
    }
    if "children" in node:
        enriched["children"] = [
            add_priority_to_tree(child, research_index, sizing_index) for child in node.get("children", [])
        ]
    return enriched


def flatten_spending_taxonomy(
    nodes: list[dict[str, Any]],
    research_index: dict[str, dict[str, Any]],
    path: str = "",
) -> list[dict[str, Any]]:
    rows = []
    for node in nodes:
        priority = priority_for_node(node)
        research = research_index.get(node["bucket_id"], {})
        current_path = f"{path} > {node['name']}" if path else node["name"]
        pct_text = (
            pct_range_text(node.get("share_of_total_capex_pct_range"))
            or pct_range_text(node.get("share_of_facility_non_it_cost_pct_range"))
            or pct_range_text(node.get("share_of_facility_cost_pct_range"))
            or pct_range_text(node.get("share_of_parent_pct_range"))
        )
        rows.append(
            {
                "priority": priority["priority"],
                "node": node["name"],
                "bucket_id": node["bucket_id"],
                "path": current_path,
                "share_or_range": pct_text,
                "critical_note": priority["note"],
                "research_status": research.get("status", ""),
                "research_target": research.get("research_target", ""),
                "research_file": research.get("research_file", ""),
                "quality_score": research.get("quality_score"),
            }
        )
        rows.extend(flatten_spending_taxonomy(node.get("children", []), research_index, current_path))
    return rows


def spending_tree_html(node: dict[str, Any], open_depth: int = 1, depth: int = 0) -> str:
    children = node.get("children", [])
    summary_bits = []
    for key in (
        "share_of_total_capex_pct_range",
        "share_of_facility_non_it_cost_pct_range",
        "share_of_facility_cost_pct_range",
        "share_of_parent_pct_range",
    ):
        text = pct_range_text(node.get(key))
        if text:
            summary_bits.append(text)
    capex_text = usd_range_text(node.get("capex_usd_range"))
    if capex_text:
        summary_bits.append(capex_text)

    summary_meta = f"<span class='meta'>{escape(' | '.join(summary_bits))}</span>" if summary_bits else ""
    name = escape(node.get("name", "Unnamed"))
    description = escape(node.get("description", ""))
    included = node.get("included_items", []) or []
    priority = node.get("research_priority")
    priority_style = PRIORITY_STYLES.get(priority or "")
    priority_badge = ""
    if priority_style:
        priority_badge = (
            f"<span class='priority {priority_style['class']}'>"
            f"{escape(priority_style['label'])}"
            "</span>"
        )
    critical_note = escape(node.get("critical_note", ""))
    critical_html = f"<p class='critical-note'>{critical_note}</p>" if critical_note else ""
    research_status = escape(node.get("research_status", ""))
    research_file = escape(node.get("research_file", ""))
    research_target = escape(node.get("research_target", ""))
    research_badge = f"<span class='research-status'>research: {research_status}</span>" if research_status else ""
    sizing = node.get("market_sizing", {}) or {}
    sizing_badges = ""
    if sizing.get("market_size_base_usd") is not None:
        low = compact_usd(sizing.get("market_size_low_usd"))
        base = compact_usd(sizing.get("market_size_base_usd"))
        high = compact_usd(sizing.get("market_size_high_usd"))
        confidence = escape(str(sizing.get("confidence", "")))
        status = escape(str(sizing.get("sizing_status", "")))
        sizing_badges = (
            f"<span class='market-size'>Base TAM: {escape(base)}</span>"
            f"<span class='market-range'>{escape(low)}-{escape(high)}</span>"
        )
        if confidence:
            sizing_badges += f"<span class='market-meta'>confidence: {confidence}</span>"
        if status:
            sizing_badges += f"<span class='market-meta'>sizing: {status}</span>"
    bucket_id = str(node.get("bucket_id", ""))
    actions_html = ""
    research_html = ""
    if research_file:
        research_html = (
            "<p class='research-link'>"
            f"Research target: {research_target}<br>"
            f"File: <code>{research_file}</code>"
            "</p>"
        )

    if children:
        open_attr = " open" if depth < open_depth else ""
        child_html = "".join(spending_tree_html(child, open_depth=open_depth, depth=depth + 1) for child in children)
        included_html = ""
        if included:
            included_html = "<div class='included'>" + "".join(
                f"<span>{escape(str(item))}</span>" for item in included[:12]
            )
            if len(included) > 12:
                included_html += f"<span>+{len(included) - 12} more</span>"
            included_html += "</div>"
        return (
            f"<details{open_attr}>"
            f"<summary><span class='node-name'>{name}</span>{priority_badge}{research_badge}{sizing_badges}{summary_meta}</summary>"
            f"<div class='node-body'><p>{description}</p>{critical_html}{actions_html}{research_html}{included_html}{child_html}</div>"
            f"</details>"
        )

    return (
        "<div class='leaf'>"
        f"<div><span class='node-name'>{name}</span>{priority_badge}{research_badge}{sizing_badges}{summary_meta}</div>"
        f"<p>{description}</p>{critical_html}{actions_html}{research_html}"
        "</div>"
    )


def render_spending_tree(
    root: dict[str, Any],
    segments: list[dict[str, Any]],
    research_index: dict[str, dict[str, Any]],
    sizing_index: dict[str, dict[str, Any]] | None = None,
) -> None:
    root_node = add_priority_to_tree(root | {"children": segments}, research_index, sizing_index)
    html = f"""
    <style>
      :root {{
        color-scheme: light;
      }}
      body {{
        margin: 0;
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
        color: #17202a;
        background: transparent;
      }}
      .tree {{
        border: 1px solid #dde4eb;
        border-radius: 8px;
        padding: 14px 16px;
        background: #ffffff;
      }}
      details {{
        margin: 8px 0 8px 18px;
      }}
      .tree > details {{
        margin-left: 0;
      }}
      summary {{
        cursor: pointer;
        min-height: 30px;
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        gap: 10px;
        line-height: 1.35;
      }}
      .node-name {{
        flex: 0 0 auto;
        font-weight: 700;
      }}
      .meta {{
        color: #52616f;
        font-size: 12px;
        background: #eef3f7;
        border: 1px solid #dce5ec;
        border-radius: 999px;
        padding: 2px 8px;
        white-space: nowrap;
      }}
      .priority {{
        border-radius: 999px;
        font-size: 12px;
        font-weight: 700;
        padding: 2px 8px;
        white-space: nowrap;
      }}
      .priority-green {{
        background: #dff5e7;
        border: 1px solid #8fd3a6;
        color: #166534;
      }}
      .priority-yellow {{
        background: #fff3bf;
        border: 1px solid #f0c94a;
        color: #854d0e;
      }}
      .priority-pink {{
        background: #ffe4ef;
        border: 1px solid #f4a3c1;
        color: #9d174d;
      }}
      .research-status {{
        color: #334155;
        font-size: 12px;
        background: #f8fafc;
        border: 1px solid #cbd5e1;
        border-radius: 999px;
        padding: 2px 8px;
        white-space: nowrap;
      }}
      .market-size {{
        color: #075985;
        font-size: 12px;
        font-weight: 700;
        background: #e0f2fe;
        border: 1px solid #7dd3fc;
        border-radius: 999px;
        padding: 2px 8px;
        white-space: nowrap;
      }}
      .market-range,
      .market-meta {{
        color: #334155;
        font-size: 12px;
        background: #eef3f7;
        border: 1px solid #dce5ec;
        border-radius: 999px;
        padding: 2px 8px;
        white-space: nowrap;
      }}
      .actions {{
        display: flex;
        flex-wrap: wrap;
        gap: 8px;
        margin: 8px 0;
      }}
      .action {{
        color: #0f172a;
        font-size: 13px;
        font-weight: 700;
        text-decoration: none;
        background: #ffffff;
        border: 1px solid #b8c7d6;
        border-radius: 6px;
        padding: 5px 9px;
      }}
      .action:hover {{
        background: #f1f5f9;
        border-color: #8fa2b5;
      }}
      .node-body {{
        border-left: 1px solid #d6dee6;
        margin-left: 7px;
        padding-left: 14px;
      }}
      p {{
        margin: 4px 0 8px;
        color: #40505f;
        font-size: 13px;
        line-height: 1.45;
      }}
      .critical-note {{
        color: #243443;
        font-weight: 600;
      }}
      .research-link {{
        color: #334155;
        background: #f8fafc;
        border: 1px solid #e2e8f0;
        border-radius: 6px;
        padding: 7px 9px;
      }}
      code {{
        font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
        font-size: 12px;
      }}
      .included {{
        display: flex;
        flex-wrap: wrap;
        gap: 6px;
        margin: 6px 0 10px;
      }}
      .included span {{
        font-size: 12px;
        color: #334155;
        background: #f7f9fb;
        border: 1px solid #e4ebf1;
        border-radius: 999px;
        padding: 2px 8px;
      }}
      .leaf {{
        margin: 8px 0 8px 20px;
        border-left: 1px solid #d6dee6;
        padding: 2px 0 2px 14px;
      }}
    </style>
    <div class="tree">{spending_tree_html(root_node, open_depth=2)}</div>
    """
    components.html(html, height=760, scrolling=True)


def macro_spending_df(spending: dict[str, Any]) -> pd.DataFrame:
    rows = []
    for segment in spending["views"]["macro_investment_allocation_through_2030"]["segments"]:
        rows.append(
            {
                "segment": segment["name"],
                "share_pct": segment["share_pct"],
                "amount_usd": segment["amount_usd"],
                "description": segment["description"],
            }
        )
    return pd.DataFrame(rows)


def facility_capex_df(spending: dict[str, Any]) -> pd.DataFrame:
    rows = []
    for bucket in spending["views"]["representative_100mw_ai_facility_capex"]["major_buckets"]:
        capex_range = bucket.get("capex_usd_range", {})
        share_range = bucket.get("share_of_total_capex_pct_range", {})
        rows.append(
            {
                "bucket": bucket["name"],
                "capex_low_usd": capex_range.get("low"),
                "capex_high_usd": capex_range.get("high"),
                "share_low_pct": share_range.get("low"),
                "share_high_pct": share_range.get("high"),
                "notes": " ".join(bucket.get("notes", [])),
            }
        )
    return pd.DataFrame(rows)


def render_value_chain_tree(data: dict[str, Any]) -> None:
    st.subheader("Taxonomy Tree")
    tree_rows = flatten_tree(data["tree"])
    for row in tree_rows:
        indent = "&nbsp;" * 4 * row["depth"]
        st.markdown(f"{indent}- **{row['name']}**", unsafe_allow_html=True)


def render_default_taxonomy_tree(
    data: dict[str, Any],
    spending: dict[str, Any] | None,
    research_index: dict[str, dict[str, Any]],
    sizing_index: dict[str, dict[str, Any]],
) -> None:
    if spending is None:
        render_value_chain_tree(data)
        return
    st.subheader(spending["topic"])
    st.caption(spending.get("scope_note", ""))
    taxonomy = spending["capex_taxonomy"]
    node_rows = [
        row
        for row in flatten_spending_nodes(taxonomy["segments"])
        if row["bucket_id"] in sizing_index or research_index.get(row["bucket_id"], {}).get("research_file")
    ]
    if node_rows:
        selected_node = st.selectbox(
            "Open node",
            node_rows,
            format_func=lambda row: row["path"],
            key="default_node_action",
        )
        col1, col2, _ = st.columns([1, 1, 4])
        with col1:
            detail_disabled = selected_node["bucket_id"] not in sizing_index
            if st.button("Details", disabled=detail_disabled, use_container_width=True):
                set_query_params(node=selected_node["bucket_id"])
        with col2:
            report_disabled = not research_index.get(selected_node["bucket_id"], {}).get("research_file")
            if st.button("Research report", disabled=report_disabled, use_container_width=True):
                set_query_params(report=selected_node["bucket_id"])
    render_spending_tree(taxonomy["root"], taxonomy["segments"], research_index, sizing_index)


def get_query_value(name: str) -> str:
    try:
        value = st.query_params.get(name, "")
    except AttributeError:
        values = st.experimental_get_query_params().get(name, [""])
        value = values[0] if values else ""
    if isinstance(value, list):
        return str(value[0]) if value else ""
    return str(value or "")


def set_query_params(**params: str) -> None:
    clean_params = {key: value for key, value in params.items() if value}
    try:
        st.query_params.clear()
        for key, value in clean_params.items():
            st.query_params[key] = value
    except AttributeError:
        st.experimental_set_query_params(**clean_params)
    rerun = getattr(st, "rerun", None) or getattr(st, "experimental_rerun", None)
    if rerun is not None:
        rerun()


def find_taxonomy_node(nodes: list[dict[str, Any]], bucket_id: str) -> dict[str, Any] | None:
    for node in nodes:
        if node.get("bucket_id") == bucket_id:
            return node
        found = find_taxonomy_node(node.get("children", []) or [], bucket_id)
        if found is not None:
            return found
    return None


def flatten_spending_nodes(nodes: list[dict[str, Any]], path: str = "") -> list[dict[str, str]]:
    rows = []
    for node in nodes:
        current_path = f"{path} > {node['name']}" if path else node["name"]
        rows.append({"bucket_id": node["bucket_id"], "name": node["name"], "path": current_path})
        rows.extend(flatten_spending_nodes(node.get("children", []) or [], current_path))
    return rows


def resolve_report_path(topic: str, relative_path: str) -> Path | None:
    if not relative_path:
        return None
    rel = Path(relative_path)
    candidates = []
    if rel.parts and rel.parts[0] == "docs":
        candidates.append(RUNS / topic / rel)
        candidates.append(ROOT / rel)
    else:
        candidates.append(RUNS / topic / "docs" / rel)
        candidates.append(DOCS / rel)
    return next((candidate for candidate in candidates if candidate.exists()), None)


def render_report_view(topic: str, bucket_id: str, research_index: dict[str, dict[str, Any]]) -> None:
    research = research_index.get(bucket_id, {})
    report_path = resolve_report_path(topic, research.get("research_file", ""))
    st.markdown("[Back to Taxonomy Tree](./)")
    st.subheader(research.get("research_target") or bucket_id)
    if report_path is None:
        st.info("No research report file found for this node.")
        return
    st.caption(str(report_path.relative_to(ROOT)) if report_path.is_relative_to(ROOT) else str(report_path))
    st.markdown(report_path.read_text(encoding="utf-8"))


def render_node_detail(
    topic: str,
    bucket_id: str,
    spending: dict[str, Any] | None,
    research_index: dict[str, dict[str, Any]],
    sizing_index: dict[str, dict[str, Any]],
    company_rows: list[dict[str, Any]],
) -> None:
    if spending is None:
        st.info("No spending taxonomy found.")
        return
    node = find_taxonomy_node(spending["capex_taxonomy"]["segments"], bucket_id)
    sizing = sizing_index.get(bucket_id, {})
    research = research_index.get(bucket_id, {})
    node_name = (node or {}).get("name") or sizing.get("node_name") or bucket_id

    st.markdown("[Back to Taxonomy Tree](./)")
    st.subheader(node_name)
    if node and node.get("description"):
        st.caption(node["description"])

    if research.get("research_file"):
        st.markdown(
            f'<a href="?report={quote(bucket_id)}" target="_self" '
            'style="display:inline-block;padding:0.4rem 0.65rem;border:1px solid #b8c7d6;'
            'border-radius:6px;text-decoration:none;font-weight:700;color:inherit;">'
            "Open research report</a>",
            unsafe_allow_html=True,
        )

    if sizing:
        low = sizing.get("market_size_low_usd")
        base = sizing.get("market_size_base_usd")
        high = sizing.get("market_size_high_usd")
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Market size base", compact_usd(base))
        col2.metric("Low", compact_usd(low))
        col3.metric("High", compact_usd(high))
        col4.metric("Confidence", str(sizing.get("confidence", "")))

        sizing_df = pd.DataFrame(
            [
                {"scenario": "Low", "market_size_usd": low},
                {"scenario": "Base", "market_size_usd": base},
                {"scenario": "High", "market_size_usd": high},
            ]
        )
        if px is not None:
            fig = px.bar(
                sizing_df,
                x="scenario",
                y="market_size_usd",
                text=sizing_df["market_size_usd"].map(compact_usd),
                title="Market Sizing Range",
            )
            fig.update_layout(yaxis_tickprefix="$", yaxis_tickformat=",.0f")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.bar_chart(sizing_df.set_index("scenario")["market_size_usd"])

        with st.expander("Denominator and attribution method", expanded=True):
            st.markdown(f"**Denominator:** {sizing.get('denominator', '')}")
            st.markdown(f"**AI data center attribution:** {sizing.get('ai_data_center_attribution_method', '')}")
            st.markdown(
                f"**Evidence:** {sizing.get('evidence_type', '')}; source count {sizing.get('source_count', '')}; status {sizing.get('sizing_status', '')}"
            )
    else:
        st.info("No market sizing record found for this node.")

    matching_companies = [row for row in company_rows if row.get("bucket_id") == bucket_id]
    st.markdown("### Top Company Revenue And Share")
    if not matching_companies:
        st.info("No company revenue/share rows found for this node.")
        return

    company_df = pd.DataFrame(matching_companies)
    company_df = company_df.sort_values("company_node_revenue_base_usd", ascending=False)
    top_df = company_df.head(15).copy()
    if px is not None:
        fig = px.bar(
            top_df.sort_values("company_node_revenue_base_usd"),
            x="company_node_revenue_base_usd",
            y="company",
            orientation="h",
            color="company_confidence",
            text=top_df.sort_values("company_node_revenue_base_usd")["market_share_base_pct"].map(
                lambda value: f"{value:.1f}%" if pd.notna(value) else ""
            ),
            title="Top Company Node Revenue, Base Case",
        )
        fig.update_layout(xaxis_tickprefix="$", xaxis_tickformat=",.0f", yaxis_title="")
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.bar_chart(top_df.set_index("company")["company_node_revenue_base_usd"])

    display_df = company_df[
        [
            "company",
            "ticker",
            "role",
            "market_share_low_pct",
            "market_share_base_pct",
            "market_share_high_pct",
            "company_node_revenue_low_usd",
            "company_node_revenue_base_usd",
            "company_node_revenue_high_usd",
            "company_confidence",
            "share_status",
            "share_evidence_type",
            "share_source_count",
        ]
    ].copy()
    st.dataframe(display_df, use_container_width=True, hide_index=True)


def requested_view_mode() -> str:
    try:
        requested = st.query_params.get("view", "tree")
    except AttributeError:
        requested = st.experimental_get_query_params().get("view", ["tree"])
    if isinstance(requested, list):
        requested = requested[0] if requested else "tree"
    return "Full View" if str(requested).lower() in {"full", "full_view", "full view"} else "Taxonomy Tree"


st.set_page_config(page_title="Value Chain Mapping", layout="wide")

topics = available_topics()
if not topics:
    st.info("No exported topics found. Run scripts/09_export_outputs.py first.")
    st.stop()

view_mode = requested_view_mode()
topic = st.selectbox("Research Topic", topics, format_func=topic_label)
data = load_value_chain(topic)
brief = data["topic"]
spending = load_spending_breakdown(topic)
research_index = load_research_index(topic)
market_sizing = load_market_sizing(topic)
sizing_index = {row["bucket_id"]: row for row in market_sizing}
company_node_revenue = load_company_node_revenue(topic)

report_bucket_id = get_query_value("report")
node_bucket_id = get_query_value("node")
if report_bucket_id:
    render_report_view(topic, report_bucket_id, research_index)
    st.stop()
if node_bucket_id:
    render_node_detail(topic, node_bucket_id, spending, research_index, sizing_index, company_node_revenue)
    st.stop()

if view_mode == "Taxonomy Tree":
    render_default_taxonomy_tree(data, spending, research_index, sizing_index)
    st.stop()

st.title("Value Chain Mapping")
st.sidebar.caption(f"Target year: {brief.get('target_year')}")
st.sidebar.caption(f"Currency: {brief.get('currency')}")

tab_names = ["Tree", "Spending Breakdown", "Buckets", "Companies", "Evidence", "Warnings"]
tabs = st.tabs(tab_names)

with tabs[0]:
    st.subheader(brief["topic"])
    render_value_chain_tree(data)

with tabs[1]:
    if spending is None:
        st.info("No spending breakdown file found at docs/ai_data_center_spending.json.")
    else:
        st.subheader(spending["topic"])
        st.caption(spending.get("scope_note", ""))

        macro_view = spending["views"]["macro_investment_allocation_through_2030"]
        facility_view = spending["views"]["representative_100mw_ai_facility_capex"]

        col1, col2, col3 = st.columns(3)
        col1.metric("Macro AI infra investment", "$5.2T", "through around 2030")
        total_range = facility_view["total_capex_usd_range"]
        col2.metric("Representative 100MW facility", usd_range_text(total_range))
        mw_range = facility_view["cost_per_mw_usd_range"]
        col3.metric("AI-optimized cost per MW", usd_range_text(mw_range))

        view_tab, facility_tab, priority_tab, taxonomy_tab, raw_tab = st.tabs(
            ["Macro Allocation", "100MW Facility", "Research Priority", "Taxonomy Tree", "Raw JSON"]
        )

        with view_tab:
            macro_df = macro_spending_df(spending)
            st.dataframe(macro_df, use_container_width=True, hide_index=True)
            if px is not None:
                fig = px.treemap(
                    macro_df,
                    path=["segment"],
                    values="amount_usd",
                    color="share_pct",
                    color_continuous_scale="Tealgrn",
                    title=f"Macro Allocation: {macro_view['denominator']}",
                )
                fig.update_traces(texttemplate="<b>%{label}</b><br>%{value:$,.0f}<br>%{color:.0f}%")
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.bar_chart(macro_df.set_index("segment")["amount_usd"])

        with facility_tab:
            facility_df = facility_capex_df(spending)
            st.dataframe(facility_df, use_container_width=True, hide_index=True)
            if px is not None:
                range_df = facility_df.melt(
                    id_vars=["bucket"],
                    value_vars=["capex_low_usd", "capex_high_usd"],
                    var_name="bound",
                    value_name="capex_usd",
                )
                fig = px.bar(
                    range_df,
                    x="bucket",
                    y="capex_usd",
                    color="bound",
                    barmode="group",
                    title="Representative 100MW AI Facility CapEx Range",
                )
                fig.update_layout(yaxis_tickprefix="$", yaxis_tickformat=",.0f")
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.bar_chart(facility_df.set_index("bucket")[["capex_low_usd", "capex_high_usd"]])

            with st.expander("Denominator notes", expanded=True):
                for note in facility_view.get("sub_bucket_denominator_notes", []):
                    st.markdown(f"- {note}")

        with priority_tab:
            priority_rows = flatten_spending_taxonomy(spending["capex_taxonomy"]["segments"], research_index)
            priority_df = pd.DataFrame(priority_rows)
            priority_df["priority_rank"] = priority_df["priority"].map(PRIORITY_ORDER)
            priority_df = priority_df.sort_values(["priority_rank", "path"]).drop(columns=["priority_rank"])

            green_count = int((priority_df["priority"] == "Green").sum())
            yellow_count = int((priority_df["priority"] == "Yellow").sum())
            pink_count = int((priority_df["priority"] == "Pink").sum())
            col1, col2, col3 = st.columns(3)
            col1.metric("Green", green_count, "very important")
            col2.metric("Yellow", yellow_count, "important")
            col3.metric("Pink", pink_count, "okish")

            selected_priorities = st.multiselect(
                "Priority",
                ["Green", "Yellow", "Pink"],
                default=["Green", "Yellow", "Pink"],
            )
            filtered_priority_df = priority_df[priority_df["priority"].isin(selected_priorities)]
            st.dataframe(
                filtered_priority_df,
                use_container_width=True,
                hide_index=True,
                column_order=[
                    "priority",
                    "node",
                    "research_status",
                    "research_target",
                    "share_or_range",
                    "critical_note",
                    "research_file",
                    "path",
                    "bucket_id",
                ],
            )

            st.markdown("**Green launch research shortlist**")
            for row in priority_df[priority_df["priority"] == "Green"].itertuples(index=False):
                status = f" `{row.research_status}`" if row.research_status else ""
                file_text = f" - `{row.research_file}`" if row.research_file else ""
                st.markdown(f"- **{row.node}**{status}: {row.critical_note}{file_text}")

        with taxonomy_tab:
            taxonomy = spending["capex_taxonomy"]
            render_spending_tree(taxonomy["root"], taxonomy["segments"], research_index, sizing_index)

        with raw_tab:
            st.json(spending, expanded=False)

with tabs[2]:
    bucket_df = pd.DataFrame(
        [
            {
                "bucket_path": row.get("bucket_path"),
                "market_size_usd": (row.get("market_size") or {}).get("market_size_usd"),
                "confidence": (row.get("market_size") or {}).get("confidence"),
                "company_count": len(row.get("companies", [])),
                "data_gaps": "; ".join((row.get("market_size") or {}).get("data_gaps", []) or []),
            }
            for row in data.get("taxonomy", [])
        ]
    )
    st.dataframe(bucket_df, use_container_width=True)
    chart_df = bucket_df.dropna(subset=["market_size_usd"])
    if not chart_df.empty:
        if px is not None:
            fig = px.treemap(chart_df, path=["bucket_path"], values="market_size_usd", title="Bucket Market Size")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.caption("Install plotly for treemap visualization. Showing native bar chart instead.")
            st.bar_chart(chart_df.set_index("bucket_path")["market_size_usd"])

with tabs[3]:
    company_df = pd.DataFrame(data.get("company_revenue_estimates", []))
    if company_df.empty:
        st.info("No company mappings available yet.")
    else:
        st.dataframe(company_df, use_container_width=True)
        ranked = company_df.dropna(subset=["company_domain_revenue_usd"])
        if not ranked.empty:
            ranked = ranked.sort_values("company_domain_revenue_usd", ascending=False).head(25)
            if px is not None:
                fig = px.bar(
                    ranked,
                    x="company",
                    y="company_domain_revenue_usd",
                    color="region",
                    title="Company Domain Revenue Exposure",
                )
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.caption("Install plotly for grouped company visualization. Showing native bar chart instead.")
                st.bar_chart(ranked.set_index("company")["company_domain_revenue_usd"])

with tabs[4]:
    evidence_df = pd.DataFrame(data.get("evidence", []))
    if evidence_df.empty:
        st.info("No evidence extracted yet.")
    else:
        col1, col2, col3 = st.columns(3)
        metric_classes = sorted(value for value in evidence_df.get("metric_class", pd.Series(dtype=str)).dropna().unique() if value)
        extraction_methods = sorted(value for value in evidence_df.get("extraction_method", pd.Series(dtype=str)).dropna().unique() if value)
        with col1:
            selected_metric_classes = st.multiselect("Metric class", metric_classes, default=metric_classes)
        with col2:
            selected_methods = st.multiselect("Extractor", extraction_methods, default=extraction_methods)
        with col3:
            min_weight = st.slider("Min calculation weight", 0.0, 1.0, 0.0, 0.1)

        filtered = evidence_df.copy()
        if selected_metric_classes and "metric_class" in filtered:
            filtered = filtered[filtered["metric_class"].isin(selected_metric_classes)]
        if selected_methods and "extraction_method" in filtered:
            filtered = filtered[filtered["extraction_method"].isin(selected_methods)]
        if "calculation_weight" in filtered:
            filtered = filtered[pd.to_numeric(filtered["calculation_weight"], errors="coerce").fillna(0) >= min_weight]

        if "metric_class" in evidence_df:
            st.dataframe(
                evidence_df["metric_class"].value_counts().rename_axis("metric_class").reset_index(name="count"),
                use_container_width=True,
            )
        st.dataframe(filtered, use_container_width=True)

with tabs[5]:
    warnings_df = pd.DataFrame(data.get("warnings", []))
    if warnings_df.empty:
        st.success("No validation warnings.")
    else:
        st.dataframe(warnings_df, use_container_width=True)
