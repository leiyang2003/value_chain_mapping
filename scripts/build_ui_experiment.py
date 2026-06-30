#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]


def read_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def compact_report(markdown: str, max_chars: int = 18000) -> str:
    text = markdown.strip()
    if len(text) <= max_chars:
        return text
    return text[:max_chars].rstrip() + "\n\n[Report truncated in UI prototype.]"


def flatten_taxonomy(nodes: list[dict[str, Any]], path: str = "", depth: int = 0) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for node in nodes:
        current_path = f"{path} > {node['name']}" if path else node["name"]
        rows.append(
            {
                "bucket_id": node["bucket_id"],
                "name": node["name"],
                "path": current_path,
                "depth": depth,
                "parent_bucket_id": node.get("parent_bucket_id"),
                "description": node.get("description", ""),
                "included_items": node.get("included_items", []),
                "has_children": bool(node.get("children")),
            }
        )
        rows.extend(flatten_taxonomy(node.get("children", []) or [], current_path, depth + 1))
    return rows


def build_payload(topic: str, base_dir: Path) -> dict[str, Any]:
    run_dir = base_dir / "runs" / topic
    research_root = run_dir / "docs" / "research" / "ai_data_center_spending"
    taxonomy = read_json(run_dir / "docs" / "ai_data_center_spending.json")
    market_rows = read_json(research_root / "market_sizing" / "market_sizing_summary.json")
    company_rows = read_json(research_root / "market_sizing" / "company_node_revenue.json")
    research_index_raw = read_json(research_root / "research_index.json")
    research_items = research_index_raw.get("research_items", [])

    market_by_bucket = {row["bucket_id"]: row for row in market_rows}
    research_by_bucket = {row["bucket_id"]: row for row in research_items}
    companies_by_bucket: dict[str, list[dict[str, Any]]] = {}
    for row in company_rows:
        companies_by_bucket.setdefault(row["bucket_id"], []).append(row)
    for rows in companies_by_bucket.values():
        rows.sort(key=lambda row: row.get("company_node_revenue_base_usd") or 0, reverse=True)

    taxonomy_rows = []
    for row in flatten_taxonomy(taxonomy["capex_taxonomy"]["segments"]):
        bucket_id = row["bucket_id"]
        market = market_by_bucket.get(bucket_id, {})
        research = research_by_bucket.get(bucket_id, {})
        top_companies = companies_by_bucket.get(bucket_id, [])[:5]
        taxonomy_rows.append(
            {
                **row,
                "priority": research.get("priority") or market.get("priority") or "",
                "research_status": research.get("status", ""),
                "quality_score": research.get("quality_score"),
                "research_target": research.get("research_target", ""),
                "research_file": research.get("research_file", ""),
                "market_size_low_usd": market.get("market_size_low_usd"),
                "market_size_base_usd": market.get("market_size_base_usd"),
                "market_size_high_usd": market.get("market_size_high_usd"),
                "sizing_status": market.get("sizing_status", ""),
                "confidence": market.get("confidence", ""),
                "evidence_type": market.get("evidence_type", ""),
                "source_count": market.get("source_count"),
                "denominator": market.get("denominator", ""),
                "attribution": market.get("ai_data_center_attribution_method", ""),
                "top_companies": top_companies,
                "company_count": len(companies_by_bucket.get(bucket_id, [])),
            }
        )

    reports = {}
    for item in research_items:
        report_file = item.get("research_file")
        if not report_file:
            continue
        report_path = run_dir / report_file
        if report_path.exists():
            reports[item["bucket_id"]] = compact_report(report_path.read_text(encoding="utf-8"))

    return {
        "topic": "AI Data Center",
        "generated_from": str(run_dir),
        "summary": {
            "node_count": len(taxonomy_rows),
            "sized_node_count": len(market_rows),
            "company_row_count": len(company_rows),
            "report_count": len(reports),
        },
        "taxonomy": taxonomy,
        "taxonomy_rows": taxonomy_rows,
        "market_rows": market_rows,
        "company_rows": company_rows,
        "reports": reports,
    }


def build_html(payload: dict[str, Any]) -> str:
    data_json = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Value Chain Investigation Prototype</title>
  <style>
    :root {{
      --bg: #fafafa;
      --panel: #ffffff;
      --ink: #111113;
      --muted: #5f6269;
      --faint: #8f9299;
      --line: #e5e5e8;
      --line-strong: #d6d6dc;
      --chip: #f4f4f5;
      --green: #177245;
      --green-bg: #e7f6ed;
      --yellow: #8a5a00;
      --yellow-bg: #fff4d6;
      --pink: #a02663;
      --pink-bg: #ffe8f2;
      --blue: #0b5cad;
      --blue-bg: #e8f2ff;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      background: var(--bg);
      color: var(--ink);
      font-family: "Plus Jakarta Sans", Aptos, "Segoe UI", ui-sans-serif, system-ui, -apple-system, sans-serif;
      letter-spacing: 0;
    }}
    button, input, select {{
      font: inherit;
    }}
    .topbar {{
      position: sticky;
      top: 0;
      z-index: 10;
      display: grid;
      grid-template-columns: 260px 1fr 260px;
      align-items: center;
      min-height: 68px;
      padding: 0 50px;
      border-bottom: 1px solid var(--line);
      background: rgba(250, 250, 250, 0.96);
      backdrop-filter: blur(12px);
    }}
    .brand {{
      display: flex;
      align-items: center;
      gap: 10px;
      color: var(--ink);
      text-decoration: none;
      font-weight: 800;
      font-size: 13px;
    }}
    .logo {{
      width: 30px;
      height: 30px;
      border-radius: 9px;
      display: grid;
      place-items: center;
      background: #111113;
      color: #fff;
      font-size: 12px;
      font-weight: 900;
    }}
    .nav {{
      justify-self: center;
      display: flex;
      gap: 28px;
    }}
    .nav button {{
      border: 0;
      background: transparent;
      padding: 10px 2px;
      color: #686970;
      font-size: 13px;
      font-weight: 800;
      cursor: pointer;
    }}
    .nav button.active {{
      color: var(--ink);
    }}
    .status-pill {{
      justify-self: end;
      border: 1px solid var(--line);
      background: #fff;
      border-radius: 999px;
      padding: 8px 13px;
      color: #555860;
      font-size: 12px;
      font-weight: 800;
      box-shadow: 0 1px 1px rgba(17, 17, 19, 0.03);
    }}
    .page {{
      max-width: 1180px;
      margin: 0 auto;
      padding: 38px 30px 60px;
    }}
    .breadcrumb {{
      display: flex;
      gap: 10px;
      align-items: center;
      color: #4e5057;
      font-size: 14px;
      margin-bottom: 14px;
    }}
    .eyebrow {{
      color: #575960;
      font-size: 13px;
      font-weight: 900;
      letter-spacing: 0.12em;
      text-transform: uppercase;
      margin: 0 0 14px;
    }}
    h1 {{
      max-width: 720px;
      margin: 0;
      font-size: clamp(38px, 6vw, 58px);
      line-height: 0.98;
      letter-spacing: 0;
      font-weight: 950;
    }}
    .lede {{
      margin: 18px 0 26px;
      max-width: 650px;
      color: #4f5259;
      font-size: 16px;
      line-height: 1.55;
    }}
    .workspace {{
      border: 1px solid var(--line-strong);
      background: var(--panel);
      border-radius: 24px;
      padding: 18px;
      box-shadow: 0 1px 2px rgba(17, 17, 19, 0.03);
    }}
    .workspace-head {{
      padding: 6px 0 22px;
    }}
    .section-label {{
      margin: 0 0 4px;
      color: #5e6068;
      font-size: 11px;
      font-weight: 900;
      letter-spacing: 0.14em;
      text-transform: uppercase;
    }}
    h2 {{
      margin: 0;
      font-size: 28px;
      line-height: 1.1;
      font-weight: 950;
    }}
    .subcopy {{
      margin: 8px 0 0;
      max-width: 760px;
      color: #585b63;
      font-size: 13px;
      line-height: 1.5;
    }}
    .filters {{
      border: 1px solid var(--line);
      border-radius: 20px;
      padding: 14px;
      display: grid;
      grid-template-columns: minmax(220px, 1fr) 150px 150px 150px;
      gap: 12px;
      margin-bottom: 16px;
    }}
    label {{
      display: block;
      color: #545760;
      font-size: 12px;
      font-weight: 850;
      margin-bottom: 7px;
    }}
    input, select {{
      width: 100%;
      min-height: 46px;
      border: 1px solid var(--line);
      background: #fff;
      border-radius: 14px;
      padding: 0 13px;
      color: var(--ink);
      outline: none;
    }}
    input:focus, select:focus {{
      border-color: #9b9da5;
      box-shadow: 0 0 0 3px rgba(17, 17, 19, 0.06);
    }}
    .stat-grid {{
      display: grid;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      gap: 10px;
      margin-bottom: 16px;
    }}
    .stat {{
      border: 1px solid var(--line);
      border-radius: 16px;
      padding: 13px;
      min-height: 88px;
      background: #fff;
    }}
    .stat strong {{
      display: block;
      font-size: 22px;
      margin-bottom: 6px;
    }}
    .stat span {{
      display: block;
      color: #60636b;
      font-size: 12px;
      line-height: 1.35;
      font-weight: 750;
    }}
    .table-wrap {{
      border: 1px solid var(--line);
      border-radius: 18px;
      overflow: auto;
      background: #fff;
    }}
    table {{
      border-collapse: collapse;
      width: 100%;
      min-width: 1060px;
    }}
    th {{
      position: sticky;
      top: 0;
      z-index: 1;
      text-align: left;
      background: #fbfbfc;
      border-bottom: 1px solid var(--line);
      padding: 12px 12px;
      font-size: 11px;
      color: #5c5f67;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      white-space: nowrap;
    }}
    td {{
      border-bottom: 1px solid #eeeeef;
      padding: 13px 12px;
      vertical-align: top;
      font-size: 13px;
    }}
    tr:hover td {{
      background: #fcfcfd;
    }}
    .node-title {{
      font-weight: 900;
      font-size: 14px;
    }}
    .node-desc {{
      margin-top: 4px;
      color: #686b73;
      line-height: 1.4;
      max-width: 420px;
    }}
    .chip {{
      display: inline-flex;
      align-items: center;
      min-height: 24px;
      border-radius: 999px;
      padding: 3px 9px;
      border: 1px solid var(--line);
      background: var(--chip);
      font-size: 12px;
      font-weight: 850;
      white-space: nowrap;
    }}
    .green {{ color: var(--green); background: var(--green-bg); border-color: #b9e5c9; }}
    .yellow {{ color: var(--yellow); background: var(--yellow-bg); border-color: #f0d486; }}
    .pink {{ color: var(--pink); background: var(--pink-bg); border-color: #f3bdd5; }}
    .blue {{ color: var(--blue); background: var(--blue-bg); border-color: #bad7ff; }}
    .mono {{
      font-variant-numeric: tabular-nums;
      white-space: nowrap;
    }}
    .companies {{
      display: flex;
      flex-direction: column;
      gap: 5px;
      min-width: 170px;
    }}
    .company-line {{
      display: flex;
      justify-content: space-between;
      gap: 10px;
      color: #25272d;
      font-variant-numeric: tabular-nums;
    }}
    .row-actions {{
      display: flex;
      gap: 8px;
      white-space: nowrap;
    }}
    .action-btn {{
      border: 1px solid var(--line-strong);
      background: #fff;
      color: #111113;
      border-radius: 10px;
      padding: 7px 9px;
      font-size: 12px;
      font-weight: 900;
      cursor: pointer;
    }}
    .action-btn:hover {{
      background: #f5f5f6;
    }}
    .detail {{
      display: grid;
      grid-template-columns: minmax(0, 1fr) 360px;
      gap: 18px;
      margin-top: 18px;
    }}
    .panel {{
      border: 1px solid var(--line);
      border-radius: 18px;
      background: #fff;
      padding: 16px;
    }}
    .panel h3 {{
      margin: 0 0 10px;
      font-size: 20px;
      line-height: 1.15;
    }}
    .bar-list {{
      display: flex;
      flex-direction: column;
      gap: 9px;
    }}
    .bar-row {{
      display: grid;
      grid-template-columns: 145px 1fr 82px;
      gap: 10px;
      align-items: center;
      font-size: 12px;
      font-weight: 800;
    }}
    .bar-track {{
      height: 10px;
      border-radius: 999px;
      background: #efeff1;
      overflow: hidden;
    }}
    .bar-fill {{
      height: 100%;
      border-radius: 999px;
      background: #111113;
    }}
    .copy-block {{
      color: #4f5259;
      line-height: 1.55;
      font-size: 13px;
    }}
    .hidden {{ display: none !important; }}
    .report-reader {{
      white-space: pre-wrap;
      max-height: 520px;
      overflow: auto;
      padding: 14px;
      border: 1px solid var(--line);
      border-radius: 14px;
      background: #fbfbfc;
      color: #22242a;
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
      font-size: 12px;
      line-height: 1.5;
    }}
    @media (max-width: 900px) {{
      .topbar {{
        grid-template-columns: 1fr;
        gap: 12px;
        padding: 16px 22px;
      }}
      .nav, .status-pill {{
        justify-self: start;
      }}
      .page {{
        padding: 28px 18px 46px;
      }}
      .filters, .stat-grid, .detail {{
        grid-template-columns: 1fr;
      }}
      h1 {{
        font-size: 42px;
      }}
    }}
  </style>
</head>
<body>
  <header class="topbar">
    <a class="brand" href="#" aria-label="Hub"><span class="logo">VC</span><span>← Hub</span></a>
    <nav class="nav" aria-label="Views">
      <button class="active" data-view="investigate">Investigate</button>
      <button data-view="overview">Overview</button>
      <button data-view="compare">Compare</button>
      <button data-view="reports">Reports</button>
    </nav>
    <div class="status-pill" id="statusPill">Ready</div>
  </header>

  <main class="page">
    <div class="breadcrumb"><span>Hub</span><span>/</span><span>AI Data Center</span><span>/</span><strong id="crumbView">Investigate</strong></div>
    <p class="eyebrow">Value Chain Workspace</p>
    <h1 id="heroTitle">Investigate AI data center value-chain exposure.</h1>
    <p class="lede" id="heroCopy">Filter taxonomy nodes by priority, confidence, and research status while keeping TAM, sizing range, and public-company exposure in view.</p>

    <section class="workspace">
      <div class="workspace-head">
        <p class="section-label" id="workspaceLabel">Taxonomy Market Table</p>
        <h2 id="workspaceTitle">Node-level TAM, research, and company exposure</h2>
        <p class="subcopy" id="workspaceCopy">This prototype keeps the existing Streamlit UI intact and explores a denser investigation workspace inspired by the reference dashboard.</p>
      </div>

      <div id="investigateView">
        <div class="filters">
          <div>
            <label for="searchInput">Search</label>
            <input id="searchInput" type="search" placeholder="node / company / report">
          </div>
          <div>
            <label for="priorityFilter">Priority</label>
            <select id="priorityFilter">
              <option value="all">All</option>
              <option value="Green">Green</option>
              <option value="Yellow">Yellow</option>
              <option value="Pink">Pink</option>
            </select>
          </div>
          <div>
            <label for="confidenceFilter">Confidence</label>
            <select id="confidenceFilter">
              <option value="all">All</option>
              <option value="medium">Medium</option>
              <option value="low">Low</option>
              <option value="none">No sizing</option>
            </select>
          </div>
          <div>
            <label for="sortFilter">Sort</label>
            <select id="sortFilter">
              <option value="priority">priority ↑</option>
              <option value="tam_desc">base TAM ↓</option>
              <option value="company_desc">company count ↓</option>
              <option value="path">taxonomy path ↑</option>
            </select>
          </div>
        </div>

        <div class="stat-grid" id="statGrid"></div>
        <div class="table-wrap">
          <table>
            <thead>
              <tr>
                <th>Node</th>
                <th>Priority</th>
                <th>Base TAM</th>
                <th>Range</th>
                <th>Confidence</th>
                <th>Top Companies</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody id="taxonomyBody"></tbody>
          </table>
        </div>

        <div class="detail" id="detailPanel"></div>
      </div>

      <div id="overviewView" class="hidden"></div>
      <div id="compareView" class="hidden"></div>
      <div id="reportsView" class="hidden"></div>
    </section>
  </main>

  <script>
    const DATA = {data_json};
    const priorityRank = {{ Green: 0, Yellow: 1, Pink: 2, "": 3 }};
    let activeView = "investigate";
    let selectedBucket = null;

    const $ = (id) => document.getElementById(id);
    const money = (value) => {{
      if (value == null || Number.isNaN(Number(value))) return "—";
      const abs = Math.abs(Number(value));
      if (abs >= 1e12) return "$" + (value / 1e12).toFixed(1) + "T";
      if (abs >= 1e9) return "$" + (value / 1e9).toFixed(1) + "B";
      if (abs >= 1e6) return "$" + (value / 1e6).toFixed(0) + "M";
      return "$" + Number(value).toLocaleString();
    }};
    const pct = (value) => value == null ? "—" : Number(value).toFixed(1) + "%";
    const esc = (value) => String(value ?? "").replace(/[&<>"']/g, (ch) => ({{"&":"&amp;","<":"&lt;",">":"&gt;","\\"":"&quot;","'":"&#39;"}}[ch]));
    const chipClass = (value) => {{
      if (value === "Green") return "chip green";
      if (value === "Yellow") return "chip yellow";
      if (value === "Pink") return "chip pink";
      if (value) return "chip blue";
      return "chip";
    }};

    function filteredRows() {{
      const q = $("searchInput").value.trim().toLowerCase();
      const priority = $("priorityFilter").value;
      const confidence = $("confidenceFilter").value;
      const sort = $("sortFilter").value;
      let rows = DATA.taxonomy_rows.filter((row) => row.market_size_base_usd != null || row.research_file || row.company_count);
      if (q) {{
        rows = rows.filter((row) => {{
          const companyText = (row.top_companies || []).map((c) => c.company + " " + c.ticker).join(" ");
          return [row.name, row.path, row.description, row.research_target, companyText].join(" ").toLowerCase().includes(q);
        }});
      }}
      if (priority !== "all") rows = rows.filter((row) => row.priority === priority);
      if (confidence === "none") rows = rows.filter((row) => !row.confidence);
      if (confidence !== "all" && confidence !== "none") rows = rows.filter((row) => row.confidence === confidence);
      rows.sort((a, b) => {{
        if (sort === "tam_desc") return (b.market_size_base_usd || 0) - (a.market_size_base_usd || 0);
        if (sort === "company_desc") return (b.company_count || 0) - (a.company_count || 0);
        if (sort === "path") return a.path.localeCompare(b.path);
        return (priorityRank[a.priority] ?? 9) - (priorityRank[b.priority] ?? 9) || a.path.localeCompare(b.path);
      }});
      return rows;
    }}

    function renderStats(rows) {{
      const sized = rows.filter((row) => row.market_size_base_usd != null);
      const green = rows.filter((row) => row.priority === "Green").length;
      const reviewed = rows.filter((row) => row.research_status === "reviewed").length;
      const topTam = sized.reduce((max, row) => Math.max(max, row.market_size_base_usd || 0), 0);
      $("statGrid").innerHTML = [
        ["Visible nodes", rows.length, "Filtered taxonomy rows with sizing, reports, or company exposure"],
        ["Sized nodes", sized.length, "Nodes with low/base/high TAM estimates"],
        ["Green nodes", green, "Launch-priority research targets"],
        ["Largest base TAM", money(topTam), "Highest visible node TAM, not additive"]
      ].map(([label, value, copy]) => `<div class="stat"><strong>${{esc(value)}}</strong><span>${{esc(label)}} · ${{esc(copy)}}</span></div>`).join("");
    }}

    function renderTable() {{
      const rows = filteredRows();
      renderStats(rows);
      if (!selectedBucket || !rows.some((row) => row.bucket_id === selectedBucket)) {{
        selectedBucket = rows[0]?.bucket_id || null;
      }}
      $("taxonomyBody").innerHTML = rows.map((row) => {{
        const topCompanies = (row.top_companies || []).slice(0, 3).map((company) => `
          <div class="company-line"><span>${{esc(company.company)}} ${{company.ticker ? "(" + esc(company.ticker) + ")" : ""}}</span><span>${{pct(company.market_share_base_pct)}}</span></div>
        `).join("") || "—";
        return `
          <tr>
            <td>
              <div class="node-title">${{"&nbsp;".repeat(row.depth * 4)}}${{esc(row.name)}}</div>
              <div class="node-desc">${{esc(row.description || row.research_target || row.path)}}</div>
            </td>
            <td><span class="${{chipClass(row.priority)}}">${{esc(row.priority || "Unranked")}}</span></td>
            <td class="mono">${{money(row.market_size_base_usd)}}</td>
            <td class="mono">${{row.market_size_low_usd == null ? "—" : money(row.market_size_low_usd) + "–" + money(row.market_size_high_usd)}}</td>
            <td><span class="${{chipClass(row.confidence)}}">${{esc(row.confidence || "no sizing")}}</span></td>
            <td><div class="companies">${{topCompanies}}</div></td>
            <td>
              <div class="row-actions">
                <button class="action-btn" onclick="selectNode('${{esc(row.bucket_id)}}')">Details</button>
                <button class="action-btn" onclick="openReport('${{esc(row.bucket_id)}}')" ${{DATA.reports[row.bucket_id] ? "" : "disabled"}}>Report</button>
              </div>
            </td>
          </tr>
        `;
      }}).join("");
      renderDetail();
    }}

    function selectNode(bucketId) {{
      selectedBucket = bucketId;
      activeView = "investigate";
      setView("investigate", false);
      renderDetail();
      $("detailPanel").scrollIntoView({{ behavior: "smooth", block: "nearest" }});
    }}

    function selectedRow() {{
      return DATA.taxonomy_rows.find((row) => row.bucket_id === selectedBucket) || DATA.taxonomy_rows[0];
    }}

    function renderDetail() {{
      const row = selectedRow();
      if (!row) {{
        $("detailPanel").innerHTML = "";
        return;
      }}
      const companies = DATA.company_rows.filter((company) => company.bucket_id === row.bucket_id).sort((a, b) => (b.company_node_revenue_base_usd || 0) - (a.company_node_revenue_base_usd || 0)).slice(0, 8);
      const maxRevenue = Math.max(...companies.map((company) => company.company_node_revenue_base_usd || 0), 1);
      $("detailPanel").innerHTML = `
        <section class="panel">
          <p class="section-label">Selected Node</p>
          <h3>${{esc(row.name)}}</h3>
          <p class="copy-block">${{esc(row.description || row.research_target || "")}}</p>
          <div class="stat-grid" style="grid-template-columns: repeat(3, minmax(0, 1fr)); margin-top: 14px;">
            <div class="stat"><strong>${{money(row.market_size_base_usd)}}</strong><span>Base TAM · status ${{esc(row.sizing_status || "n/a")}}</span></div>
            <div class="stat"><strong>${{row.market_size_low_usd == null ? "—" : money(row.market_size_low_usd) + "–" + money(row.market_size_high_usd)}}</strong><span>Low-high range</span></div>
            <div class="stat"><strong>${{esc(row.company_count || 0)}}</strong><span>Company revenue/share rows</span></div>
          </div>
          <div class="copy-block">
            <p><strong>Denominator:</strong> ${{esc(row.denominator || "No sizing denominator available.")}}</p>
            <p><strong>Attribution:</strong> ${{esc(row.attribution || "No attribution note available.")}}</p>
          </div>
        </section>
        <aside class="panel">
          <p class="section-label">Top Company Revenue And Share</p>
          <h3>Base-case exposure</h3>
          <div class="bar-list">
            ${{companies.map((company) => `
              <div class="bar-row">
                <span>${{esc(company.company)}} ${{company.ticker ? "(" + esc(company.ticker) + ")" : ""}}</span>
                <span class="bar-track"><span class="bar-fill" style="width:${{Math.max(3, ((company.company_node_revenue_base_usd || 0) / maxRevenue) * 100)}}%"></span></span>
                <span class="mono">${{money(company.company_node_revenue_base_usd)}} · ${{pct(company.market_share_base_pct)}}</span>
              </div>
            `).join("") || "<p class='copy-block'>No company rows for this node.</p>"}}
          </div>
        </aside>
      `;
    }}

    function openReport(bucketId) {{
      selectedBucket = bucketId;
      setView("reports", false);
      renderReports(bucketId);
      window.scrollTo({{ top: 0, behavior: "smooth" }});
    }}

    function renderOverview() {{
      const rows = DATA.taxonomy_rows.filter((row) => row.market_size_base_usd != null).sort((a, b) => (b.market_size_base_usd || 0) - (a.market_size_base_usd || 0)).slice(0, 12);
      const maxTam = Math.max(...rows.map((row) => row.market_size_base_usd || 0), 1);
      $("overviewView").innerHTML = `
        <div class="stat-grid">
          <div class="stat"><strong>${{DATA.summary.node_count}}</strong><span>Total taxonomy nodes</span></div>
          <div class="stat"><strong>${{DATA.summary.sized_node_count}}</strong><span>Nodes with market sizing</span></div>
          <div class="stat"><strong>${{DATA.summary.company_row_count}}</strong><span>Company-node share rows</span></div>
          <div class="stat"><strong>${{DATA.summary.report_count}}</strong><span>Research reports linked</span></div>
        </div>
        <div class="panel">
          <p class="section-label">Largest Base TAM Nodes</p>
          <h3>Do not sum parent and child nodes directly</h3>
          <div class="bar-list" style="margin-top:14px;">
            ${{rows.map((row) => `
              <div class="bar-row" style="grid-template-columns: 260px 1fr 90px;">
                <span>${{esc(row.name)}}</span>
                <span class="bar-track"><span class="bar-fill" style="width:${{Math.max(4, ((row.market_size_base_usd || 0) / maxTam) * 100)}}%"></span></span>
                <span class="mono">${{money(row.market_size_base_usd)}}</span>
              </div>
            `).join("")}}
          </div>
        </div>
      `;
    }}

    function renderCompare() {{
      const companies = [...DATA.company_rows].sort((a, b) => (b.company_node_revenue_base_usd || 0) - (a.company_node_revenue_base_usd || 0)).slice(0, 40);
      $("compareView").innerHTML = `
        <div class="table-wrap">
          <table>
            <thead><tr><th>Company</th><th>Node</th><th>Share</th><th>Revenue Range</th><th>Confidence</th><th>Status</th></tr></thead>
            <tbody>
              ${{companies.map((company) => `
                <tr>
                  <td><div class="node-title">${{esc(company.company)}} ${{company.ticker ? "(" + esc(company.ticker) + ")" : ""}}</div><div class="node-desc">${{esc(company.role || "")}}</div></td>
                  <td>${{esc(company.node_name)}}</td>
                  <td class="mono">${{pct(company.market_share_base_pct)}}</td>
                  <td class="mono">${{money(company.company_node_revenue_low_usd)}}–${{money(company.company_node_revenue_high_usd)}}</td>
                  <td><span class="${{chipClass(company.company_confidence)}}">${{esc(company.company_confidence || "n/a")}}</span></td>
                  <td><span class="chip">${{esc(company.share_status || "n/a")}}</span></td>
                </tr>
              `).join("")}}
            </tbody>
          </table>
        </div>
      `;
    }}

    function renderReports(bucketId = selectedBucket) {{
      const rows = DATA.taxonomy_rows.filter((row) => DATA.reports[row.bucket_id]);
      const current = rows.find((row) => row.bucket_id === bucketId) || rows[0];
      selectedBucket = current?.bucket_id || selectedBucket;
      $("reportsView").innerHTML = `
        <div class="filters" style="grid-template-columns: minmax(220px, 1fr) 160px 160px 1fr;">
          <div>
            <label for="reportSelect">Research report</label>
            <select id="reportSelect" onchange="openReport(this.value)">
              ${{rows.map((row) => `<option value="${{esc(row.bucket_id)}}" ${{row.bucket_id === selectedBucket ? "selected" : ""}}>${{esc(row.path)}}</option>`).join("")}}
            </select>
          </div>
          <div><label>Status</label><div class="chip blue">${{esc(current?.research_status || "n/a")}}</div></div>
          <div><label>Quality</label><div class="chip">${{esc(current?.quality_score ?? "n/a")}}</div></div>
        </div>
        <div class="panel">
          <p class="section-label">Research Report</p>
          <h3>${{esc(current?.research_target || current?.name || "Report")}}</h3>
          <div class="report-reader">${{esc(DATA.reports[selectedBucket] || "No report text available.")}}</div>
        </div>
      `;
    }}

    function setView(view, updateNav = true) {{
      activeView = view;
      ["investigate", "overview", "compare", "reports"].forEach((name) => {{
        $(name + "View").classList.toggle("hidden", name !== view);
      }});
      document.querySelectorAll(".nav button").forEach((button) => {{
        button.classList.toggle("active", button.dataset.view === view);
      }});
      const copy = {{
        investigate: ["Investigate", "Investigate AI data center value-chain exposure.", "Filter taxonomy nodes by priority, confidence, and research status while keeping TAM, sizing range, and public-company exposure in view.", "Taxonomy Market Table", "Node-level TAM, research, and company exposure"],
        overview: ["Overview", "Map the sized opportunity without double-counting.", "Use this view for coverage, sizing breadth, and the largest node-level TAM pools.", "Sizing Coverage", "Market sizing coverage and largest TAM nodes"],
        compare: ["Compare", "Compare company exposure across value-chain nodes.", "Rank company-node rows by base-case revenue and inspect share attribution quality.", "Company Exposure Table", "Top company revenue and share rows"],
        reports: ["Reports", "Read the research behind each node.", "Open reviewed node notes without leaving the investigation workspace.", "Research Reader", "Node-linked research reports"]
      }};
      const selected = copy[view];
      $("crumbView").textContent = selected[0];
      $("heroTitle").textContent = selected[1];
      $("heroCopy").textContent = selected[2];
      $("workspaceLabel").textContent = selected[3];
      $("workspaceTitle").textContent = selected[4];
      if (view === "overview") renderOverview();
      if (view === "compare") renderCompare();
      if (view === "reports") renderReports();
    }}

    function init() {{
      $("statusPill").textContent = `Ready · ${{DATA.summary.sized_node_count}} sized nodes`;
      ["searchInput", "priorityFilter", "confidenceFilter", "sortFilter"].forEach((id) => $(id).addEventListener("input", renderTable));
      document.querySelectorAll(".nav button").forEach((button) => button.addEventListener("click", () => setView(button.dataset.view)));
      renderTable();
    }}
    init();
  </script>
</body>
</html>
"""


def main() -> None:
    parser = argparse.ArgumentParser(description="Build the static experimental value-chain UI.")
    parser.add_argument("--topic", default="ai_data_center")
    parser.add_argument("--base-dir", type=Path, default=ROOT)
    parser.add_argument("--output-dir", type=Path, default=ROOT / "runs" / "ai_data_center" / "ui_experiment")
    args = parser.parse_args()

    payload = build_payload(args.topic, args.base_dir)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    output = args.output_dir / "index.html"
    output.write_text(build_html(payload), encoding="utf-8")
    print(output)


if __name__ == "__main__":
    main()
