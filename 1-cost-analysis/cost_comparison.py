#!/usr/bin/env python3
"""
Cost Comparison Tool

Compares Databricks costs with Azure native services costs
and calculates potential savings.
"""

import json
import argparse
from datetime import datetime
from typing import Dict


class CostComparison:
    """Compares costs between Databricks and Azure"""
    
    def __init__(self, databricks_costs: Dict, azure_costs: Dict):
        self.databricks_costs = databricks_costs
        self.azure_costs = azure_costs
    
    def calculate_savings(self) -> Dict:
        """Calculate cost savings and ROI"""
        db_total = self.databricks_costs.get("total_cost_usd", 0)
        azure_total = self.azure_costs.get("total_monthly_cost", 0)
        
        savings_absolute = db_total - azure_total
        savings_percentage = (savings_absolute / db_total * 100) if db_total > 0 else 0
        
        annual_savings = savings_absolute * 12
        
        return {
            "databricks_monthly": round(db_total, 2),
            "azure_monthly": round(azure_total, 2),
            "monthly_savings": round(savings_absolute, 2),
            "savings_percentage": round(savings_percentage, 2),
            "annual_savings": round(annual_savings, 2),
            "roi_percentage": round(savings_percentage, 2)
        }
    
    def generate_report(self, output_file: str = None) -> str:
        """Generate comparison report"""
        savings = self.calculate_savings()
        
        report = f"""
# Cost Comparison Report: Databricks vs Azure
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## Executive Summary

| Metric | Value |
|--------|-------|
| **Databricks Monthly Cost** | ${savings['databricks_monthly']:,.2f} |
| **Azure Monthly Cost** | ${savings['azure_monthly']:,.2f} |
| **Monthly Savings** | ${savings['monthly_savings']:,.2f} |
| **Savings Percentage** | {savings['savings_percentage']:.1f}% |
| **Annual Savings** | ${savings['annual_savings']:,.2f} |

## Cost Breakdown

### Databricks Costs
- Cluster Cost: ${self.databricks_costs.get('cluster_cost_usd', 0):,.2f}
- Job Cost: ${self.databricks_costs.get('job_cost_usd', 0):,.2f}
- Storage Cost: ${self.databricks_costs.get('storage_cost_usd', 0):,.2f}
- **Total**: ${savings['databricks_monthly']:,.2f}

### Azure Costs
- Azure ML: ${self.azure_costs.get('azure_ml', {}).get('total_cost', 0):,.2f}
- Azure Data Factory: ${self.azure_costs.get('azure_data_factory', {}).get('total_cost', 0):,.2f}
- Event Hubs: ${self.azure_costs.get('event_hubs', {}).get('total_cost', 0):,.2f}
- **Total**: ${savings['azure_monthly']:,.2f}

## Recommendations

"""
        
        if savings['savings_percentage'] > 20:
            report += f"""
✅ **Strong Cost Savings Potential**: {savings['savings_percentage']:.1f}% monthly savings
   - Annual savings of ${savings['annual_savings']:,.2f}
   - Migration recommended for cost optimization
"""
        elif savings['savings_percentage'] > 0:
            report += f"""
⚠️ **Moderate Cost Savings**: {savings['savings_percentage']:.1f}% monthly savings
   - Consider other factors (performance, features) in decision
   - Annual savings of ${savings['annual_savings']:,.2f}
"""
        else:
            report += f"""
❌ **No Cost Savings**: Azure costs are higher by ${abs(savings['monthly_savings']):,.2f}/month
   - Review workload configuration
   - Consider performance and feature benefits
   - May need to optimize Azure resource sizing
"""
        
        report += "\n## Next Steps\n"
        report += "1. Review detailed cost breakdowns\n"
        report += "2. Validate workload assumptions\n"
        report += "3. Consider performance implications\n"
        report += "4. Plan migration timeline\n"
        
        if output_file:
            with open(output_file, 'w') as f:
                f.write(report)
        
        return report


def main():
    parser = argparse.ArgumentParser(description="Compare Databricks and Azure costs")
    parser.add_argument("--databricks-costs", required=True,
                       help="Path to Databricks costs JSON file")
    parser.add_argument("--azure-estimate", required=True,
                       help="Path to Azure cost estimate JSON file")
    parser.add_argument("--output", help="Output file for comparison report")
    
    args = parser.parse_args()
    
    # Load cost data
    with open(args.databricks_costs, 'r') as f:
        databricks_costs = json.load(f)
    
    with open(args.azure_estimate, 'r') as f:
        azure_costs = json.load(f)
    
    # Handle different JSON structures
    if "totals" in databricks_costs:
        databricks_costs = databricks_costs["totals"]
    
    # Create comparison
    comparison = CostComparison(databricks_costs, azure_costs)
    
    # Generate report
    report = comparison.generate_report(args.output)
    print(report)
    
    if args.output:
        print(f"\nComparison report saved to {args.output}")


if __name__ == "__main__":
    main()

