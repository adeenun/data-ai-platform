# End-to-End Data & AI Platform Template

This project is a lightweight, resource-constrained template for a complete Data & AI Platform. It is designed to run locally on a machine with limited resources (e.g., 8GB RAM) while being robust enough to scale to the cloud.

## Architecture

The platform follows a decoupled architecture, separating compute and storage for better scalability and manageability.

- **Storage Layer**: 
  - **MinIO**: Acts as an S3-compatible Data Lake for storing raw and processed data.
  - **PostgreSQL**: Serves as the Metadata database for Airflow and MLflow.
- **Orchestration**: **Apache Airflow** manages data pipelines and ML workflows.
- **Processing Engine**: **Apache Spark** (Standalone) processes large datasets.
- **MLOps & Serving**: 
  - **MLflow**: Tracks experiments and registers models.
  - **FastAPI**: Serves the trained models as a REST API.
- **Monitoring**: **Prometheus & Grafana** provide system and pipeline observability.

## Resource Optimization

To ensure this stack runs smoothly on an 8GB RAM machine, strict memory limits have been configured in `docker-compose.yml`. The total memory allocated across all containers is approximately 6 GB, leaving room for the host OS.

## Prerequisites
- Docker & Docker Compose
- `make` utility
- Python 3.9+ (for local development and formatting)

## Quick Start (Step-by-Step Guide)

1. **Initialize the environment**
   Run the initialization command to set up directories and copy `.env.example` to `.env`:
   ```bash
   make init
   ```

2. **Start the platform**
   Bring up all services in detached mode:
   ```bash
   make up
   ```
   *Note: Airflow might take a minute or two to initialize its database on the first run.*

3. **Access the Services**
   - **Airflow UI**: [http://localhost:8080](http://localhost:8080)
   - **MinIO Console**: [http://localhost:9001](http://localhost:9001) (User: `admin` / Pass: `minio_admin_pass`)
   - **Spark Master UI**: [http://localhost:8081](http://localhost:8081)
   - **MLflow UI**: [http://localhost:5001](http://localhost:5001)
   - **FastAPI Docs**: [http://localhost:8000/docs](http://localhost:8000/docs)
   - **Prometheus**: [http://localhost:9090](http://localhost:9090)
   - **Grafana**: [http://localhost:3000](http://localhost:3000)

4. **Monitor Logs**
   If you want to see what's happening behind the scenes:
   ```bash
   make logs
   ```

5. **Stop the platform**
   To stop all services and remove the volumes (warning: data will be lost unless you back up volumes):
   ```bash
   make down
   ```

## Development Commands
- `make format`: Auto-formats all Python code using `black` and `isort`.
- `make lint`: Checks Python code for style issues using `flake8`.
