# Value Chain Mapping

Semi-automated, source-backed value chain mapping pipeline for investment research and future stock trading idea generation.

The first demo topic is `AI Data Center`.

## Quick Start

Run the full MVP pipeline:

```bash
python3 scripts/run_pipeline.py --topic "AI Data Center" --year 2026 --download-seed-sources --auto-web-search
```

Run a focused 2-3 bucket sample:

```bash
python3 scripts/run_pipeline.py \
  --topic "AI Data Center" \
  --year 2026 \
  --download-seed-sources \
  --auto-web-search \
  --focus-buckets "GPUs and accelerators,Memory,Electrical infrastructure"
```

Run the current LLM-first workflow from a ChatGPT-style markdown research note:

```bash
python3 scripts/run_pipeline.py \
  --topic "AI Data Center" \
  --year 2026 \
  --llm-research-file /path/to/chatgpt_research.md \
  --download-seed-sources \
  --auto-web-search \
  --search-query-limit 8 \
  --results-per-query 2 \
  --focus-buckets "GPUs and accelerators,Memory,Electrical infrastructure"
```

When `--llm-research-file` is provided, the importer writes LLM-cited source metadata and bucket-specific market-size evidence into `runs/<topic_slug>/manual_sources/`. For imported buckets, prior same-bucket market-size rows are removed so the calculation uses the LLM research note as the primary starting point. This replacement also applies when `scripts/11_import_llm_research.py --append` is used; append mode only keeps older LLM source metadata. The cited sources are preserved for later verification; confidence remains low until references are independently checked or corroborated.

Or run each step manually:

```bash
python3 scripts/00_create_topic_brief.py --topic "AI Data Center" --year 2026
python3 scripts/01_build_source_plan.py --topic ai_data_center
python3 scripts/02_collect_sources.py --topic ai_data_center
python3 scripts/03_extract_evidence.py --topic ai_data_center
python3 scripts/04_classify_evidence.py --topic ai_data_center
python3 scripts/04_build_taxonomy.py --topic ai_data_center
python3 scripts/05_map_companies.py --topic ai_data_center
python3 scripts/06_estimate_market_size.py --topic ai_data_center
python3 scripts/07_estimate_company_revenue.py --topic ai_data_center
python3 scripts/08_reconcile_validate.py --topic ai_data_center
python3 scripts/09_export_outputs.py --topic ai_data_center
```

To auto-discover public web sources from the source plan:

```bash
python3 scripts/02_collect_sources.py --topic ai_data_center --auto-web-search
```

To download trusted seed source pages from the source plan:

```bash
python3 scripts/02_collect_sources.py --topic ai_data_center --download-seed-sources
```

To also download discovered public URLs:

```bash
python3 scripts/02_collect_sources.py --topic ai_data_center --auto-web-search --download-discovered
```

Build and preview the dashboard-style UI:

```bash
python3 scripts/build_ui_experiment.py
cd runs/ai_data_center/ui_experiment
python3 -m http.server 8602 --bind 127.0.0.1
```

Then open `http://127.0.0.1:8602`.

For Vercel, deploy the repository root. `vercel.json` rewrites `/` to the generated static dashboard at `runs/ai_data_center/ui_experiment/index.html`, and the root `index.html` is a fallback redirect.

The previous Streamlit UI has been archived at `_backup/app_streamlit.py`.

## Outputs

Each research topic is isolated under `runs/<topic_slug>/`. Exported files are written to:

```text
runs/ai_data_center/outputs/
  value_chain.json
  company_exposure.csv
  bucket_summary.csv
  evidence.csv
  evidence_context.csv
  run_summary.md
  summary.md
```

Intermediate files are written to:

```text
runs/ai_data_center/topic/
runs/ai_data_center/processed/
runs/ai_data_center/raw/
```

## Manual Data Inputs

The first version is intentionally conservative. It does not invent market sizes or company revenue when source-backed evidence is missing.

Optional manual inputs can be placed in:

```text
runs/ai_data_center/manual_sources/ai_data_center_sources.csv
runs/ai_data_center/manual_sources/ai_data_center_evidence.csv
runs/ai_data_center/manual_sources/ai_data_center_market_size.csv
runs/ai_data_center/manual_sources/ai_data_center_company_revenue.csv
```

The pipeline will use these files when present.

ChatGPT-style research notes can be imported with:

```bash
python3 scripts/11_import_llm_research.py \
  --topic "AI Data Center" \
  --input /path/to/chatgpt_research.md
```

## Evidence Extraction

`scripts/03_extract_evidence.py` runs source-specific extractors before the generic regex fallback.

Current source-specific extractors:

- `SIAExtractor`: global semiconductor sales, forecasts, and growth metrics.
- `IEAExtractor`: data center electricity demand, power capacity, and AI energy demand metrics.
- `UptimeExtractor`: operator survey metrics for PUE, rack density, power outages, workload location, and AI adoption.

Source-specific metrics are deliberately not all treated as market size. For example, Uptime survey percentages are evidence for operating context, while SIA global semiconductor sales are broad semiconductor reference points rather than direct AI data center bucket market sizes.

`scripts/04_classify_evidence.py` applies the metric ontology and adds:

- `metric_class`
- `usable_for`
- `not_usable_for`
- `bucket_relevance`
- `calculation_weight`
- `scope_reviewed`
- `calculation_eligible`
- `classification_notes`

Downstream calculation scripts only use evidence that is classified as eligible for the relevant calculation. Direct market-size calculation requires exact `bucket_id`, `scope_reviewed=true`, `calculation_eligible=true`, and `needs_review=false`.

## Tests

```bash
pytest -q
```

## Current Limits

- Source collection is metadata-first unless `--download` is used with manual URLs.
- Public web search is supported with `--auto-web-search`; by default, only reliability tier 1-3 sources are kept.
- Trusted seed source pages can be downloaded with `--download-seed-sources`; they still require evidence extraction and validation.
- PDF extraction uses `pypdf` only if installed; otherwise PDF evidence extraction is skipped.
- Market size and company revenue estimates remain `unavailable` until evidence or manual reviewed estimates are provided.
- The Streamlit UI reads exported files from `runs/<topic_slug>/outputs/`, with legacy `outputs/` as a fallback.
- Plotly is optional for richer charts; if it is unavailable, the UI falls back to Streamlit native charts.
