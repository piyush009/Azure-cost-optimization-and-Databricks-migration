"""
Azure ML Training Script

This script demonstrates ML training in Azure ML, equivalent to Databricks ML training.
"""

import os
import argparse
import mlflow
from azureml.core import Workspace, Experiment, Run
from azureml.core.datastore import Datastore
from azureml.data.datapath import DataPath
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
import joblib


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--data-path', type=str, help='Path to training data')
    parser.add_argument('--n-estimators', type=int, default=100, help='Number of estimators')
    parser.add_argument('--max-depth', type=int, default=10, help='Max depth')
    args = parser.parse_args()
    
    # Get the run context
    run = Run.get_context()
    ws = run.experiment.workspace
    
    # Start MLflow run
    mlflow.set_tracking_uri(ws.get_mlflow_tracking_uri())
    mlflow.start_run()
    
    # Load data
    datastore = Datastore.get(ws, 'workspaceblobstore')
    data_path = DataPath(datastore, args.data_path)
    df = pd.read_csv(data_path.to_pandas_dataframe())
    
    # Prepare data
    X = df.drop('target', axis=1)
    y = df['target']
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Train model
    model = RandomForestRegressor(
        n_estimators=args.n_estimators,
        max_depth=args.max_depth,
        random_state=42
    )
    model.fit(X_train, y_train)
    
    # Evaluate
    y_pred = model.predict(X_test)
    mse = mean_squared_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    
    # Log metrics
    mlflow.log_metric("mse", mse)
    mlflow.log_metric("r2_score", r2)
    mlflow.log_param("n_estimators", args.n_estimators)
    mlflow.log_param("max_depth", args.max_depth)
    
    # Log model
    mlflow.sklearn.log_model(model, "model")
    
    # Save model
    os.makedirs('outputs', exist_ok=True)
    joblib.dump(model, 'outputs/model.pkl')
    
    # Register model
    run.register_model(
        model_path='outputs/model.pkl',
        model_name='sales-prediction-model',
        tags={'framework': 'sklearn', 'type': 'regression'}
    )
    
    mlflow.end_run()
    print(f"Training completed. MSE: {mse:.4f}, R2: {r2:.4f}")


if __name__ == "__main__":
    main()

