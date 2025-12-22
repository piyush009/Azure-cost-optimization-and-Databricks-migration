# Monitoring and Alerting

This directory contains monitoring dashboards, alert configurations, and logging setups for the Azure migration.

## Contents

- `dashboards/` - Azure Monitor dashboards (JSON)
- `alerts/` - Alert rule definitions
- `log_queries/` - KQL queries for log analysis
- `setup_monitoring.py` - Script to deploy monitoring resources
- `cost_alerts/` - Cost monitoring and budget alerts

## Monitoring Areas

### 1. Infrastructure Monitoring
- Compute resource utilization
- Network performance
- Storage metrics
- Service health

### 2. Application Monitoring
- Pipeline execution status
- Job success/failure rates
- Execution duration
- Error tracking

### 3. Cost Monitoring
- Daily/weekly/monthly costs
- Budget alerts
- Cost anomalies
- Resource utilization vs cost

### 4. Performance Monitoring
- Query performance
- Data processing throughput
- ML training metrics
- End-to-end latency

## Usage

1. Deploy monitoring resources:
   ```bash
   python setup_monitoring.py --deploy
   ```

2. Import dashboards:
   ```bash
   az monitor dashboard import --name "Migration Dashboard" --input-path dashboards/migration_dashboard.json
   ```

3. Create alerts:
   ```bash
   az monitor metrics alert create --config alerts/cost_alert.json
   ```

## Dashboards

- **Migration Overview**: High-level migration status
- **Cost Dashboard**: Cost tracking and trends
- **Performance Dashboard**: Performance metrics comparison
- **Security Dashboard**: Security events and compliance status

## Alert Types

- Cost threshold alerts
- Performance degradation alerts
- Error rate alerts
- Resource utilization alerts
- Security incident alerts

