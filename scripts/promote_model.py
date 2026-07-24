# promote model

import os
import mlflow

def promote_model():
    import dagshub
    mlflow.set_tracking_uri('https://dagshub.com/Nobel-hub/MLOps-Capstone.mlflow')
    dagshub.init(repo_owner='Nobel-hub', repo_name='MLOps-Capstone', mlflow=True)

    client = mlflow.MlflowClient()

    model_name = "my_model"
    # Get the latest version in staging
    staging_versions = client.search_model_versions(f"name='{model_name}'")
    staging_versions = [v for v in staging_versions if v.current_stage == "Staging"]
    latest_version_staging = max(staging_versions, key=lambda v: int(v.version)).version

    # Archive the current production model
    prod_versions = client.search_model_versions(f"name='{model_name}'")
    prod_versions = [v for v in prod_versions if v.current_stage == "Production"]
    for version in prod_versions:
        client.transition_model_version_stage(
            name=model_name,
            version=version.version,
            stage="Archived"
        )

    # Promote the new model to production
    client.transition_model_version_stage(
        name=model_name,
        version=latest_version_staging,
        stage="Production"
    )
    print(f"Model version {latest_version_staging} promoted to Production")

if __name__ == "__main__":
    promote_model()
