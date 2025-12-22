#!/usr/bin/env python3
"""
Databricks Cost Analyzer

Analyzes Databricks usage patterns and costs to establish a baseline
for migration cost comparison.
"""

import json
import argparse
import csv
from datetime import datetime, timedelta
from typing import Dict, List, Optional
from dataclasses import dataclass, asdict


@dataclass
class ClusterUsage:
    """Represents cluster usage metrics"""
    cluster_id: str
    cluster_name: str
    node_type: str
    num_workers: int
    hours_running: float
    dbu_hours: float
    cost_usd: float


@dataclass
class JobUsage:
    """Represents job execution metrics"""
    job_id: str
    job_name: str
    runs_count: int
    total_runtime_hours: float
    dbu_hours: float
    cost_usd: float


@dataclass
class StorageUsage:
    """Represents storage usage metrics"""
    storage_type: str  # DBFS, Delta, etc.
    size_gb: float
    cost_usd: float


class DatabricksCostAnalyzer:
    """Analyzes Databricks costs and usage patterns"""
    
    # Databricks pricing (example - update with actual pricing)
    DBU_PRICES = {
        "standard": 0.15,  # per DBU-hour
        "premium": 0.20,
        "enterprise": 0.25
    }
    
    def __init__(self, tier: str = "standard"):
        self.tier = tier
        self.dbu_price = self.DBU_PRICES.get(tier, 0.15)
        self.cluster_usage: List[ClusterUsage] = []
        self.job_usage: List[JobUsage] = []
        self.storage_usage: List[StorageUsage] = []
    
    def analyze_cluster_usage(self, usage_data: List[Dict]) -> List[ClusterUsage]:
        """Analyze cluster usage from usage data"""
        clusters = []
        for entry in usage_data:
            cluster = ClusterUsage(
                cluster_id=entry.get("cluster_id", ""),
                cluster_name=entry.get("cluster_name", "Unknown"),
                node_type=entry.get("node_type", ""),
                num_workers=entry.get("num_workers", 0),
                hours_running=entry.get("hours_running", 0.0),
                dbu_hours=entry.get("dbu_hours", 0.0),
                cost_usd=entry.get("dbu_hours", 0.0) * self.dbu_price
            )
            clusters.append(cluster)
        self.cluster_usage = clusters
        return clusters
    
    def analyze_job_usage(self, job_data: List[Dict]) -> List[JobUsage]:
        """Analyze job execution usage"""
        jobs = []
        for entry in job_data:
            job = JobUsage(
                job_id=entry.get("job_id", ""),
                job_name=entry.get("job_name", "Unknown"),
                runs_count=entry.get("runs_count", 0),
                total_runtime_hours=entry.get("total_runtime_hours", 0.0),
                dbu_hours=entry.get("dbu_hours", 0.0),
                cost_usd=entry.get("dbu_hours", 0.0) * self.dbu_price
            )
            jobs.append(job)
        self.job_usage = jobs
        return jobs
    
    def calculate_total_cost(self) -> Dict:
        """Calculate total costs across all usage types"""
        cluster_cost = sum(c.cost_usd for c in self.cluster_usage)
        job_cost = sum(j.cost_usd for j in self.job_usage)
        storage_cost = sum(s.cost_usd for s in self.storage_usage)
        
        total_cost = cluster_cost + job_cost + storage_cost
        
        return {
            "cluster_cost_usd": round(cluster_cost, 2),
            "job_cost_usd": round(job_cost, 2),
            "storage_cost_usd": round(storage_cost, 2),
            "total_cost_usd": round(total_cost, 2),
            "dbu_price": self.dbu_price,
            "tier": self.tier
        }
    
    def generate_report(self, output_file: Optional[str] = None) -> str:
        """Generate a cost analysis report"""
        total_costs = self.calculate_total_cost()
        
        report = f"""
# Databricks Cost Analysis Report
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## Summary
- **Total Monthly Cost**: ${total_costs['total_cost_usd']:,.2f}
- **Cluster Cost**: ${total_costs['cluster_cost_usd']:,.2f}
- **Job Cost**: ${total_costs['job_cost_usd']:,.2f}
- **Storage Cost**: ${total_costs['storage_cost_usd']:,.2f}
- **DBU Price**: ${total_costs['dbu_price']}/DBU-hour
- **Tier**: {total_costs['tier']}

## Cluster Usage
"""
        for cluster in self.cluster_usage:
            report += f"""
- **{cluster.cluster_name}** ({cluster.cluster_id})
  - Node Type: {cluster.node_type}
  - Workers: {cluster.num_workers}
  - Hours Running: {cluster.hours_running:.2f}
  - DBU Hours: {cluster.dbu_hours:.2f}
  - Cost: ${cluster.cost_usd:,.2f}
"""
        
        report += "\n## Job Usage\n"
        for job in self.job_usage:
            report += f"""
- **{job.job_name}** ({job.job_id})
  - Runs: {job.runs_count}
  - Runtime Hours: {job.total_runtime_hours:.2f}
  - DBU Hours: {job.dbu_hours:.2f}
  - Cost: ${job.cost_usd:,.2f}
"""
        
        if output_file:
            with open(output_file, 'w') as f:
                f.write(report)
        
        return report
    
    def export_to_json(self, output_file: str):
        """Export analysis results to JSON"""
        data = {
            "metadata": {
                "generated_at": datetime.now().isoformat(),
                "tier": self.tier,
                "dbu_price": self.dbu_price
            },
            "clusters": [asdict(c) for c in self.cluster_usage],
            "jobs": [asdict(j) for j in self.job_usage],
            "storage": [asdict(s) for s in self.storage_usage],
            "totals": self.calculate_total_cost()
        }
        
        with open(output_file, 'w') as f:
            json.dump(data, f, indent=2)


def load_sample_data() -> tuple:
    """Load sample usage data for demonstration"""
    # Sample cluster usage data
    cluster_data = [
        {
            "cluster_id": "cluster-001",
            "cluster_name": "Production Cluster",
            "node_type": "Standard_DS3_v2",
            "num_workers": 4,
            "hours_running": 720.0,  # 30 days * 24 hours
            "dbu_hours": 2880.0  # 4 workers * 720 hours
        },
        {
            "cluster_id": "cluster-002",
            "cluster_name": "Development Cluster",
            "node_type": "Standard_DS2_v2",
            "num_workers": 2,
            "hours_running": 240.0,  # 10 days * 24 hours
            "dbu_hours": 480.0
        }
    ]
    
    # Sample job data
    job_data = [
        {
            "job_id": "job-001",
            "job_name": "Daily ETL Pipeline",
            "runs_count": 30,
            "total_runtime_hours": 60.0,
            "dbu_hours": 120.0
        },
        {
            "job_id": "job-002",
            "job_name": "ML Training Job",
            "runs_count": 4,
            "total_runtime_hours": 32.0,
            "dbu_hours": 128.0
        }
    ]
    
    return cluster_data, job_data


def main():
    parser = argparse.ArgumentParser(description="Analyze Databricks costs")
    parser.add_argument("--tier", choices=["standard", "premium", "enterprise"],
                       default="standard", help="Databricks tier")
    parser.add_argument("--cluster-data", help="Path to cluster usage JSON file")
    parser.add_argument("--job-data", help="Path to job usage JSON file")
    parser.add_argument("--analyze", action="store_true", help="Run analysis")
    parser.add_argument("--export-usage", action="store_true",
                       help="Export sample usage data template")
    parser.add_argument("--output", help="Output file for report")
    parser.add_argument("--json-output", help="Output JSON file")
    
    args = parser.parse_args()
    
    analyzer = DatabricksCostAnalyzer(tier=args.tier)
    
    if args.export_usage:
        cluster_data, job_data = load_sample_data()
        with open("cluster_usage_template.json", 'w') as f:
            json.dump(cluster_data, f, indent=2)
        with open("job_usage_template.json", 'w') as f:
            json.dump(job_data, f, indent=2)
        print("Sample usage data templates exported:")
        print("  - cluster_usage_template.json")
        print("  - job_usage_template.json")
        return
    
    if args.analyze:
        # Load data from files or use sample data
        if args.cluster_data:
            with open(args.cluster_data, 'r') as f:
                cluster_data = json.load(f)
        else:
            cluster_data, _ = load_sample_data()
        
        if args.job_data:
            with open(args.job_data, 'r') as f:
                job_data = json.load(f)
        else:
            _, job_data = load_sample_data()
        
        analyzer.analyze_cluster_usage(cluster_data)
        analyzer.analyze_job_usage(job_data)
        
        # Generate report
        report = analyzer.generate_report(args.output)
        print(report)
        
        if args.json_output:
            analyzer.export_to_json(args.json_output)
            print(f"\nResults exported to {args.json_output}")


if __name__ == "__main__":
    main()

