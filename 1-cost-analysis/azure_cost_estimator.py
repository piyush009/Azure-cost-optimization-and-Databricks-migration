#!/usr/bin/env python3
"""
Azure Cost Estimator

Estimates costs for Azure native services equivalent to Databricks workloads.
"""

import json
import argparse
from datetime import datetime
from typing import Dict, List, Optional
from dataclasses import dataclass, asdict


@dataclass
class AzureMLCost:
    """Azure ML cost breakdown"""
    workspace_cost: float = 0.0  # Basic tier is free
    compute_instance_cost: float = 0.0
    compute_cluster_cost: float = 0.0
    storage_cost: float = 0.0
    total_cost: float = 0.0


@dataclass
class ADFCost:
    """Azure Data Factory cost breakdown"""
    ir_runtime_cost: float = 0.0
    activity_runs_cost: float = 0.0
    diu_hours_cost: float = 0.0
    total_cost: float = 0.0


class AzureCostEstimator:
    """Estimates Azure service costs"""
    
    # Azure ML Pricing (example - update with actual pricing)
    ML_PRICING = {
        "compute_instance": {
            "Standard_DS2_v2": 0.136,  # per hour
            "Standard_DS3_v2": 0.272,
            "Standard_DS4_v2": 0.544
        },
        "compute_cluster": {
            "Standard_DS3_v2": 0.272,  # per hour
            "Standard_DS4_v2": 0.544,
            "Standard_D4_v3": 0.24  # Low priority
        },
        "storage": {
            "Standard_LRS": 0.018  # per GB/month
        }
    }
    
    # ADF Pricing
    ADF_PRICING = {
        "ir_runtime": 0.25,  # per hour
        "activity_runs": 0.001,  # per 1000 runs
        "diu_hours": 0.25  # per DIU-hour
    }
    
    # Event Hubs Pricing
    EVENT_HUBS_PRICING = {
        "standard_tu": 0.041,  # per hour (1 TU)
        "ingress": 0.01,  # per GB
        "egress": 0.01  # per GB
    }
    
    def estimate_ml_workspace_cost(self, config: Dict) -> AzureMLCost:
        """Estimate Azure ML workspace costs"""
        cost = AzureMLCost()
        
        # Workspace (Basic tier is free)
        cost.workspace_cost = 0.0
        
        # Compute instance
        instance_size = config.get("compute_instance_size", "Standard_DS3_v2")
        instance_hours = config.get("compute_instance_hours", 0)
        instance_price = self.ML_PRICING["compute_instance"].get(
            instance_size, 0.272
        )
        cost.compute_instance_cost = instance_hours * instance_price
        
        # Compute cluster
        cluster_size = config.get("compute_cluster_size", "Standard_D4_v3")
        cluster_node_hours = config.get("compute_cluster_node_hours", 0)
        cluster_price = self.ML_PRICING["compute_cluster"].get(
            cluster_size, 0.24
        )
        cost.compute_cluster_cost = cluster_node_hours * cluster_price
        
        # Storage
        storage_gb = config.get("storage_gb", 0)
        storage_price = self.ML_PRICING["storage"]["Standard_LRS"]
        cost.storage_cost = storage_gb * storage_price
        
        cost.total_cost = (
            cost.workspace_cost +
            cost.compute_instance_cost +
            cost.compute_cluster_cost +
            cost.storage_cost
        )
        
        return cost
    
    def estimate_adf_cost(self, config: Dict) -> ADFCost:
        """Estimate Azure Data Factory costs"""
        cost = ADFCost()
        
        # Integration Runtime
        ir_hours = config.get("ir_runtime_hours", 0)
        cost.ir_runtime_cost = ir_hours * self.ADF_PRICING["ir_runtime"]
        
        # Activity runs
        activity_runs = config.get("activity_runs", 0)
        cost.activity_runs_cost = activity_runs * self.ADF_PRICING["activity_runs"]
        
        # DIU hours
        diu_hours = config.get("diu_hours", 0)
        cost.diu_hours_cost = diu_hours * self.ADF_PRICING["diu_hours"]
        
        cost.total_cost = (
            cost.ir_runtime_cost +
            cost.activity_runs_cost +
            cost.diu_hours_cost
        )
        
        return cost
    
    def estimate_event_hubs_cost(self, config: Dict) -> Dict:
        """Estimate Event Hubs costs"""
        throughput_units = config.get("throughput_units", 1)
        hours = config.get("hours", 730)  # Monthly
        ingress_gb = config.get("ingress_gb", 0)
        egress_gb = config.get("egress_gb", 0)
        
        namespace_cost = throughput_units * self.EVENT_HUBS_PRICING["standard_tu"] * hours
        ingress_cost = ingress_gb * self.EVENT_HUBS_PRICING["ingress"]
        egress_cost = egress_gb * self.EVENT_HUBS_PRICING["egress"]
        
        return {
            "namespace_cost": round(namespace_cost, 2),
            "ingress_cost": round(ingress_cost, 2),
            "egress_cost": round(egress_cost, 2),
            "total_cost": round(namespace_cost + ingress_cost + egress_cost, 2)
        }
    
    def estimate_total_cost(self, workload_config: Dict) -> Dict:
        """Estimate total Azure costs for a workload"""
        ml_config = workload_config.get("azure_ml", {})
        adf_config = workload_config.get("azure_data_factory", {})
        event_hubs_config = workload_config.get("event_hubs", {})
        
        ml_cost = self.estimate_ml_workspace_cost(ml_config)
        adf_cost = self.estimate_adf_cost(adf_config)
        event_hubs_cost = self.estimate_event_hubs_cost(event_hubs_config)
        
        total_cost = (
            ml_cost.total_cost +
            adf_cost.total_cost +
            event_hubs_cost["total_cost"]
        )
        
        return {
            "azure_ml": asdict(ml_cost),
            "azure_data_factory": asdict(adf_cost),
            "event_hubs": event_hubs_cost,
            "total_monthly_cost": round(total_cost, 2),
            "estimated_at": datetime.now().isoformat()
        }


def create_sample_config() -> Dict:
    """Create a sample workload configuration"""
    return {
        "azure_ml": {
            "compute_instance_size": "Standard_DS3_v2",
            "compute_instance_hours": 70,  # Monthly
            "compute_cluster_size": "Standard_D4_v3",
            "compute_cluster_node_hours": 200,  # Monthly
            "storage_gb": 100
        },
        "azure_data_factory": {
            "ir_runtime_hours": 50,
            "activity_runs": 10000,
            "diu_hours": 10
        },
        "event_hubs": {
            "throughput_units": 1,
            "hours": 730,
            "ingress_gb": 10,
            "egress_gb": 20
        }
    }


def main():
    parser = argparse.ArgumentParser(description="Estimate Azure service costs")
    parser.add_argument("--workload-config", help="Path to workload configuration JSON")
    parser.add_argument("--output", help="Output file for cost estimate")
    parser.add_argument("--create-sample", action="store_true",
                       help="Create sample workload configuration")
    
    args = parser.parse_args()
    
    estimator = AzureCostEstimator()
    
    if args.create_sample:
        sample_config = create_sample_config()
        with open("workload_config_sample.json", 'w') as f:
            json.dump(sample_config, f, indent=2)
        print("Sample workload configuration created: workload_config_sample.json")
        return
    
    if args.workload_config:
        with open(args.workload_config, 'r') as f:
            workload_config = json.load(f)
    else:
        workload_config = create_sample_config()
        print("Using sample configuration. Use --workload-config to specify custom config.")
    
    cost_estimate = estimator.estimate_total_cost(workload_config)
    
    # Format output
    output = f"""
# Azure Cost Estimate
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## Summary
- **Total Monthly Cost**: ${cost_estimate['total_monthly_cost']:,.2f}

## Azure ML Costs
- Workspace: ${cost_estimate['azure_ml']['workspace_cost']:,.2f}
- Compute Instance: ${cost_estimate['azure_ml']['compute_instance_cost']:,.2f}
- Compute Cluster: ${cost_estimate['azure_ml']['compute_cluster_cost']:,.2f}
- Storage: ${cost_estimate['azure_ml']['storage_cost']:,.2f}
- **Subtotal**: ${cost_estimate['azure_ml']['total_cost']:,.2f}

## Azure Data Factory Costs
- IR Runtime: ${cost_estimate['azure_data_factory']['ir_runtime_cost']:,.2f}
- Activity Runs: ${cost_estimate['azure_data_factory']['activity_runs_cost']:,.2f}
- DIU Hours: ${cost_estimate['azure_data_factory']['diu_hours_cost']:,.2f}
- **Subtotal**: ${cost_estimate['azure_data_factory']['total_cost']:,.2f}

## Event Hubs Costs
- Namespace: ${cost_estimate['event_hubs']['namespace_cost']:,.2f}
- Ingress: ${cost_estimate['event_hubs']['ingress_cost']:,.2f}
- Egress: ${cost_estimate['event_hubs']['egress_cost']:,.2f}
- **Subtotal**: ${cost_estimate['event_hubs']['total_cost']:,.2f}
"""
    
    print(output)
    
    if args.output:
        with open(args.output, 'w') as f:
            json.dump(cost_estimate, f, indent=2)
        print(f"\nCost estimate exported to {args.output}")


if __name__ == "__main__":
    main()

