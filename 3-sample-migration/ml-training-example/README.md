# ML Training Job Migration Example

This example demonstrates migrating a Databricks ML training job to Azure ML.

## Original: Databricks ML Training

The original Databricks notebook uses:
- MLflow for experiment tracking
- Spark MLlib for distributed training
- Delta Lake for feature storage

## Azure Equivalent: Azure ML

The Azure equivalent uses:
- Azure ML SDK with MLflow integration
- Azure ML Compute for training
- Azure ML Datastores for data access

## Migration Steps

1. **Convert notebook to Azure ML script**
2. **Set up Azure ML workspace and compute**
3. **Configure MLflow tracking**
4. **Create training job**
5. **Register model**

## Files

- `databricks_ml_training.py` - Original Databricks notebook
- `azure_ml_training.py` - Azure ML training script
- `azure_ml_job.yml` - Azure ML job definition

