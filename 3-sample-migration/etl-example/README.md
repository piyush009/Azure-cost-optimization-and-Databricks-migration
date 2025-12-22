# ETL Pipeline Migration Example

This example demonstrates migrating a Databricks ETL pipeline to Azure Data Factory.

## Original: Databricks Notebook

The original Databricks notebook (`databricks_etl.py`) performs:
1. Read data from source (CSV/Parquet)
2. Transform data using Spark
3. Write to Delta Lake

## Azure Equivalent: ADF Pipeline

The Azure equivalent (`adf_etl_pipeline.json`) uses:
1. ADF Copy Activity for data movement
2. Data Flow for transformations
3. Azure Storage (ADLS Gen2) for data lake

## Migration Steps

1. **Analyze Databricks notebook**:
   - Identify data sources and sinks
   - Document transformations
   - Note dependencies

2. **Design ADF pipeline**:
   - Create linked services
   - Design data flow
   - Configure activities

3. **Test and validate**:
   - Run parallel execution
   - Compare results
   - Validate data quality

## Files

- `databricks_etl.py` - Original Databricks notebook
- `adf_etl_pipeline.json` - ADF pipeline definition
- `migration_guide.md` - Detailed migration steps

