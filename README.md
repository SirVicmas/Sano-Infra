# Sano

## Clinic Appointment Tracker

Sano is a simple web application for managing clinic appointments. It was developed as part of a DevOps technical assessment to demonstrate application development, infrastructure management, automation, deployment, and monitoring.

The application uses fictional patient data. It does not store real patient information.

## Features

- Register patients using unique patient codes.
- Create appointments for registered patients.
- View patient and appointment records.
- Track appointment status.
- Enforce database relationships and appointment status constraints.
- Run automated tests against PostgreSQL.
- Deploy the application to AWS EC2 using GitHub Actions.
- Monitor host resources and availability using Prometheus and Grafana.

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, Flask |
| Frontend | HTML, CSS, JavaScript, Jinja2 |
| Database | PostgreSQL |
| ORM | Flask-SQLAlchemy |
| Database migrations | Flask-Migrate, Alembic |
| Testing | pytest |
| Containerisation | Docker, Docker Compose |
| Dependency management | pip-tools |
| Version control | Git, GitHub |
| Infrastructure as Code | Terraform |
| Cloud platform | AWS |
| CI/CD | GitHub Actions |
| AWS authentication | GitHub OIDC, IAM |
| Deployment | AWS Systems Manager (SSM) |
| Monitoring | Prometheus, Grafana, Node Exporter |
| Web server | Nginx |

## Architecture

### Application architecture

```mermaid
flowchart TD
    User[User]
    Nginx[Nginx]
    Flask[Flask Application]
    SQLAlchemy[Flask-SQLAlchemy]
    PostgreSQL[(PostgreSQL)]

    User --> Nginx
    Nginx --> Flask
    Flask --> SQLAlchemy
    SQLAlchemy --> PostgreSQL
```

The Flask application handles requests and interacts with PostgreSQL through SQLAlchemy. Database schema changes are managed through Flask-Migrate and Alembic.

### AWS infrastructure

    Internet((Internet))
     AWS[AWS]
      VPC[Virtual Private Cloud]
            EC2[EC2 Instance]
            Nginx[Nginx]
            Docker[Docker Compose]
            App[Flask Application]
            DB[(PostgreSQL)]
            Monitoring[Prometheus and Grafana]
  
        S3[(S3 Artifact Storage)]
        SSM[AWS Systems Manager]

    Internet --> Nginx
    Nginx --> Docker
    Docker --> App
    App --> DB
    EC2 --> Monitoring
    S3 --> SSM
    SSM --> EC2

Terraform manages the AWS infrastructure configuration. The application and monitoring services run on the EC2 host using Docker.

### CI/CD workflow

flowchart TD
    Developer[Developer pushes to main]
    GitHub[GitHub Actions]
    Tests[Run pytest]
    Build[Build Docker image]
    OIDC[Authenticate with AWS using OIDC]
    S3[Upload artifacts to S3]
    SSM[Deploy through AWS SSM]
    EC2[EC2 instance]
    Migration[Apply database migrations]
    Start[Start application]
    Health[Verify application endpoints]

    Developer --> GitHub
    GitHub --> Tests
    Tests --> Build
    Build --> OIDC
    OIDC --> S3
    S3 --> SSM
    SSM --> EC2
    EC2 --> Migration
    Migration --> Start
    Start --> Health
```

GitHub Actions runs tests before building the Docker image. For pushes to `main`, the workflow uses OpenID Connect to obtain temporary AWS credentials, uploads deployment artifacts to S3, and deploys the application to EC2 through Systems Manager.

**## Repository Structure**

Sano-Infra/
├── backend/
│   ├── models/
│   ├── routes/
│   ├── config.py
│   ├── extensions.py
│   └── __init__.py
├── frontend/
│   ├── templates/
│   └── static/
├── migrations/
├── tests/
├── scripts/
├── infra/
│   ├── terraform/
│   └── monitoring/
│       ├── prometheus/
│       └── grafana/
├── task4/
├── .github/
│   └── workflows/
│       └── ci.yml
├── Dockerfile
├── compose.yaml
├── compose.prod.yaml
├── requirements.in
├── requirements.txt
└── README.md
```

| Directory | Purpose |
|---|---|
| `backend/` | Flask application, configuration, database extensions, models, and routes |
| `frontend/` | Templates and static frontend assets |
| `migrations/` | Database schema migration history |
| `tests/` | Automated application tests |
| `scripts/` | Supporting scripts |
| `infra/terraform/` | AWS infrastructure configuration |
| `infra/monitoring/` | Prometheus configuration and alert rules |
| `task4/` | S3 upload and retrieval test artifacts |
| `.github/workflows/` | GitHub Actions automation |

## Local Development

### Prerequisites

- Python 3.12
- Docker
- Docker Compose
- Git

### Clone the repository

```bash
git clone https://github.com/SirVicmas/Sano-Infra.git
cd Sano-Infra
```

### Configure environment variables

Create a local `.env` file using `.env.example` as a reference, where available.

Do not commit `.env` files or credentials.

### Install dependencies

Create and activate a virtual environment:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

Install the locked dependencies:

```bash
pip install --require-hashes -r requirements.txt
```

### Run the application

Use Docker Compose to start the application and its database:

```bash
docker compose up --build
```

Stop the services:

```bash
docker compose down
```

## Testing

The project uses pytest for automated tests.

GitHub Actions starts a temporary PostgreSQL 16 service for the test job.

Tests run before the Docker image build and deployment stages.

To run tests locally:

```bash
pytest -v
```

Configure the test database using `TEST_DATABASE_URL` before running tests that require PostgreSQL.

## Infrastructure

AWS infrastructure is managed with Terraform.

The project includes configuration for:

- VPC and networking
- EC2 application hosting
- Security groups
- Elastic IP
- S3 artifact storage
- IAM roles and policies
- GitHub Actions OIDC authentication

Terraform state is stored remotely in S3 with state locking enabled.

## CI/CD

GitHub Actions automates the deployment workflow.

The pipeline:

1. Checks out the repository.
2. Installs project dependencies.
3. Runs automated tests.
4. Builds the Docker image.
5. Authenticates with AWS using OIDC.
6. Uploads deployment artifacts to S3.
7. Uses AWS Systems Manager to deploy to EC2.
8. Applies database migrations.
9. Starts the application.
10. Checks application endpoints.

AWS credentials are not stored as long-lived access keys in GitHub Actions.

## Monitoring

The EC2 host is monitored using Prometheus, Grafana, and Node Exporter.

Prometheus collects host metrics and evaluates alert rules.

Grafana provides dashboards for:

- CPU usage
- Memory usage
- Disk usage
- Host availability

Configured alerts include:

- Host unavailable
- High memory usage
- High CPU usage

The monitoring stack runs in Docker containers with configured memory limits.

## Security Considerations

- AWS access is restricted through IAM roles and policies.
- GitHub Actions uses OIDC for temporary AWS credentials.
- SSH access is restricted to an approved source IP.
- Database access is not exposed directly to the public internet.
- Application secrets are supplied through environment configuration.
- S3 public access is blocked.
- The application uses fictional patient data only.

## Project Status

The project includes a Flask application, relational database models, automated tests, containerisation, AWS infrastructure managed with Terraform, CI/CD deployment through GitHub Actions, and host monitoring with Prometheus and Grafana.

The repository represents a practical DevOps assessment focused on application delivery, infrastructure automation, deployment security, and operational monitoring.
