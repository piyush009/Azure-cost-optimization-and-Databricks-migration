# Cost Analysis

This directory contains tools and scripts for analyzing Databricks costs and comparing them with Azure native services.

## Contents

- `databricks_cost_analyzer.py` - Script to analyze Databricks usage and costs
- `azure_cost_estimator.py` - Script to estimate Azure service costs
- `cost_comparison.py` - Compare Databricks vs Azure costs
- `baseline_report_template.md` - Template for cost baseline reports

## Usage

1. Export Databricks usage data:
   ```bash
   python databricks_cost_analyzer.py --export-usage
   ```

2. Analyze current costs:
   ```bash
   python databricks_cost_analyzer.py --analyze
   ```

3. Estimate Azure costs:
   ```bash
   python azure_cost_estimator.py --workload-config workload.json
   ```

4. Generate comparison report:
   ```bash
   python cost_comparison.py --databricks-costs db_costs.json --azure-estimate azure_costs.json
   ```

## Prerequisites

- Python 3.8+
- Databricks CLI (for usage export)
- Azure CLI (for pricing queries)

## Output

- Cost baseline reports
- Usage pattern analysis
- Migration cost projections
- ROI calculations

