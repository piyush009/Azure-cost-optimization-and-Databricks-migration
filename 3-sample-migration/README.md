# Sample Migration Workloads

This directory contains sample workloads demonstrating how to migrate from Databricks to Azure native services.

## Contents

- `notebooks/` - Sample Databricks notebooks and their Azure ML equivalents
- `pipelines/` - ADF pipeline examples
- `etl-example/` - ETL workload migration example
- `ml-training-example/` - ML training job migration example
- `batch-processing-example/` - Batch processing migration example
- `kafka-eventhub-migration/` - Kafka to Azure Event Hubs migration using MirrorMaker 2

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

### 4. Kafka to Event Hubs Migration
- **Source**: On-premises Kafka cluster (CDC data from SQL Server)
- **Target**: Azure Event Hubs (Kafka-compatible endpoint)
- **Tool**: Kafka MirrorMaker 2 (MM2)
- **Use Case**: Stream CDC events from SQL Server to Azure for analytics/ML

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

