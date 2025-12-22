# Databricks to Azure Migration

This repository contains the migration plan, tools, and resources for moving from Databricks to Azure native services (Azure ML, Azure Data Factory, Azure Synapse Analytics) with a focus on cost optimization.

## Project Structure

```
databricks-migration/
├── 1-cost-analysis/           # Cost analysis tools and scripts
│   ├── databricks_cost_analyzer.py
│   ├── azure_cost_estimator.py
│   └── cost_comparison.py
├── 2-poc-setup/               # PoC environment setup
│   └── infra/
│       ├── terraform/         # Terraform infrastructure code
│       ├── azure_ml_workspace.md
│       ├── data_factory.md
│       ├── event_hubs.md
│       └── networking.md
├── 3-sample-migration/        # Sample workload migration examples
│   ├── etl-example/
│   └── ml-training-example/
├── 4-performance/             # Performance benchmarking tools
├── 5-security/               # Security and compliance guides
├── 6-monitoring/             # Monitoring dashboards and alerts
│   ├── dashboards/
│   ├── alerts/
│   └── log_queries/
└── 7-docs/                   # Documentation
    └── migration_plan.md
```

## Features

- **Cost Analysis Tools**: Analyze Databricks costs and compare with Azure equivalents
- **Terraform Infrastructure**: Complete IaC for Azure ML, ADF, Event Hubs, and networking
- **Migration Examples**: Sample ETL and ML training workloads
- **Monitoring Setup**: Dashboards and alerts for cost and performance tracking
- **Comprehensive Documentation**: Step-by-step migration guides

## Getting Started

### Prerequisites

- Azure Subscription with appropriate permissions
- Azure CLI installed and configured
- Python 3.8+ 
- Terraform v1.0+ (for infrastructure deployment)

### Quick Start

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd Azure-cost-optimization-and-Databricks-migration
   ```

2. **Set up Python environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Analyze Databricks costs**:
   ```bash
   cd 1-cost-analysis
   python databricks_cost_analyzer.py --export-usage
   python databricks_cost_analyzer.py --analyze
   ```

4. **Estimate Azure costs**:
   ```bash
   python azure_cost_estimator.py --create-sample
   python azure_cost_estimator.py --workload-config workload_config_sample.json
   ```

5. **Deploy infrastructure**:
   ```bash
   cd 2-poc-setup/infra/terraform
   cp terraform.tfvars.example terraform.tfvars
   # Edit terraform.tfvars with your values
   terraform init
   terraform plan
   terraform apply
   ```

## Cost Analysis Workflow

1. **Export Databricks usage data** (or use sample templates)
2. **Analyze current costs** using `databricks_cost_analyzer.py`
3. **Estimate Azure costs** using `azure_cost_estimator.py`
4. **Compare costs** using `cost_comparison.py` to see potential savings

## Migration Phases

See [migration_plan.md](7-docs/migration_plan.md) for detailed phase-by-phase guidance:

1. **Assessment & Planning** (Weeks 1-2)
2. **Proof of Concept** (Weeks 3-6)
3. **Pilot Migration** (Weeks 7-10)
4. **Full Migration** (Weeks 11-16)
5. **Optimization & Handover** (Weeks 17-20)
6. **Monitoring & Review** (Ongoing)

## Cost Optimization Strategies

- **Auto-scaling**: Scale compute resources based on demand
- **Low-priority VMs**: Use spot/low-priority instances for training (60-80% savings)
- **Right-sizing**: Match resource sizes to actual workload needs
- **Scheduled shutdowns**: Automatically stop resources during off-hours
- **Basic SKUs**: Use Basic tier for PoC, upgrade only when needed

## Estimated PoC Costs

| Service | Monthly Cost (PoC) |
|---------|-------------------|
| Azure ML Workspace | $43-67 |
| Azure Data Factory | $25 |
| Event Hubs | $30 |
| Networking | $37 |
| **Total** | **$135-159/month** |

*Actual costs may vary based on usage patterns*

## Sample Migrations

- **ETL Pipeline**: See `3-sample-migration/etl-example/` for Databricks to ADF migration
- **ML Training**: See `3-sample-migration/ml-training-example/` for Databricks to Azure ML migration

## Monitoring

Set up monitoring dashboards and alerts:
```bash
cd 6-monitoring
python setup_monitoring.py --deploy --subscription-id <your-sub-id> --resource-group <your-rg>
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on contributing to this project.

## License

MIT

## Support

For questions or issues, please open an issue in the repository.
