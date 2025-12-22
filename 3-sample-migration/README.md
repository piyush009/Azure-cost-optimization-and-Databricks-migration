# Sample Migration Workloads

This directory contains sample workloads demonstrating how to migrate from Databricks to Azure native services.

## Contents

- `notebooks/` - Sample Databricks notebooks and their Azure ML equivalents
- `pipelines/` - ADF pipeline examples
- `etl-example/` - ETL workload migration example
- `ml-training-example/` - ML training job migration example
- `batch-processing-example/` - Batch processing migration example

## Migration Examples

### 1. ETL Pipeline
- **Databricks**: Notebook-based ETL with Spark
- **Azure**: ADF pipeline with Azure Databricks or Synapse Spark

### 2. ML Training
- **Databricks**: MLflow-based training
- **Azure**: Azure ML with MLflow integration

### 3. Batch Processing
- **Databricks**: Scheduled notebook jobs
- **Azure**: ADF pipelines with Azure ML compute

## Usage

Each example includes:
- Original Databricks implementation
- Azure equivalent implementation
- Migration guide
- Performance comparison

## Prerequisites

- Azure ML Workspace
- Azure Data Factory
- Sample datasets (provided in examples)

