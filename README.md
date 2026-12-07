# Python & Docker CI/CD Pipeline

[![CI/CD Pipeline](https://github.com/afrooz1/github-actions-cicd-practice/actions/workflows/ci.yml/badge.svg)](https://github.com/afrooz1/github-actions-cicd-practice/actions/workflows/ci.yml)

A hands-on DevOps project demonstrating automated Python testing, Docker image building, API validation, and Docker Hub image publishing using **GitHub Actions**.

The project uses a Python FastAPI calculator application to demonstrate how code changes can be validated, packaged into Docker images, and prepared for deployment.

## Project Overview

This project demonstrates a practical CI/CD workflow:

1. Developers work on feature branches and create Pull Requests.
2. GitHub Actions automatically runs Python tests.
3. A Docker image is built and the containerized API is tested.
4. After successful checks and a push to the `main` branch, the image is published to Docker Hub.
5. The published image is pulled and deployed manually using Docker Desktop to simulate development, staging, and production environments.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Application development |
| FastAPI | REST API framework |
| Pytest | Automated Python testing |
| Docker | Application containerization |
| Git & GitHub | Version control and collaboration |
| GitHub Actions | CI/CD workflow automation |
| Docker Hub | Docker image registry |
| curl | API and health-check verification |

## Project Structure

```text
github-actions-cicd-practice/
├── .github/
│   └── workflows/
│       └── ci.yml
├── app/
│   └── calculator.py
├── tests/
│   └── test_calculator.py
├── Dockerfile
├── .dockerignore
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

## CI/CD Workflow

```text
          Developer
              |
              v
        Feature Branch
              |
              v
         Pull Request
              |
              v
        GitHub Actions
              |
              v
        Python Tests
              |
              v
         Docker Build
              |
              v
       Start API Container
              |
              v
         API Validation
              |
              v
      All Required Checks Pass
              |
              v
         Merge to Main
              |
              v
       Docker Image Publishing
              |
              v
           Docker Hub
```

### Pipeline Stages

**1. Automated Python Testing**

- Runs on GitHub-hosted Ubuntu runners.
- Sets up Python 3.12.
- Installs project dependencies.
- Executes automated tests using Pytest.

**2. Docker Build and API Validation**

- Builds the application Docker image.
- Starts a Docker container.
- Waits for the API health endpoint.
- Tests application endpoints using curl.
- Displays container logs and cleans up the test container.

**3. Docker Image Publishing**

- Runs only on pushes to the `main` branch.
- Requires successful Python tests and Docker build/API validation.
- Authenticates with Docker Hub using GitHub Actions secrets.
- Publishes the image with two tags:
  - `latest`
  - Git commit SHA

Pull Requests run validation but do not publish images to Docker Hub.

## Docker Hub Image

**Repository:** [afrooz6/calculator-app](https://hub.docker.com/r/afrooz6/calculator-app)

The workflow publishes:

```text
afrooz6/calculator-app:latest
afrooz6/calculator-app:<commit-sha>
```

The commit-SHA tag helps identify the exact source revision associated with an image, improving traceability and release management.

## Application API

The project includes the following FastAPI endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Application welcome message |
| GET | `/health` | Application health check |
| GET | `/add?a=5&b=3` | Addition |
| GET | `/subtract?a=5&b=3` | Subtraction |
| GET | `/multiply?a=5&b=3` | Multiplication |
| GET | `/divide?a=10&b=2` | Division |

Interactive API documentation is available through FastAPI Swagger UI at `/docs`.

## Run Locally

### Prerequisites

- Git
- Python 3.12+
- Docker Desktop

### 1. Clone the Repository

```bash
git clone https://github.com/afrooz1/github-actions-cicd-practice.git

cd github-actions-cicd-practice
```

### 2. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Run Automated Tests

```bash
python -m pytest -v
```

### 4. Build the Docker Image

```bash
docker build -t calculator-app:latest .
```

### 5. Run the Application

```bash
docker run -d \
  --name calculator-api \
  -p 8000:8000 \
  calculator-app:latest
```

### 6. Verify the Application

Health check:

```bash
curl http://localhost:8000/health
```

Expected response:

```json
{"status":"healthy"}
```

Test addition:

```bash
curl "http://localhost:8000/add?a=5&b=3"
```

Expected response:

```json
{"operation":"addition","result":8.0}
```

Open interactive API documentation:

```text
http://localhost:8000/docs
```

## GitHub Actions Configuration

The CI/CD workflow is located at:

```text
.github/workflows/ci.yml
```

### Required GitHub Secrets

Configure the following secrets in your GitHub repository under:

`Settings → Secrets and variables → Actions`

| Secret | Description |
|---|---|
| `DOCKERHUB_USERNAME` | Docker Hub username |
| `DOCKERHUB_TOKEN` | Docker Hub access token with required permissions |

Never store registry credentials directly in workflow files or source code.

## Deployment Practice

After publishing the Docker image, the project was deployed manually using Docker Desktop to simulate three environments.

| Environment | Container | Host Port |
|---|---|---:|
| Development | `calculator-api` | 8000 |
| Staging | `calculator-staging` | 8001 |
| Production simulation | `calculator-prod` | 8002 |

All three containers used the same published Docker image.

Deployment verification included:

- Checking running containers with `docker ps`.
- Checking application health using `/health`.
- Testing API functionality using curl.
- Inspecting the Docker image ID and digest.

**Note:** These environments were simulated as separate containers on one local Docker Desktop host. Deployment was performed manually; automated deployment to a remote server or production environment is not implemented.

## Key DevOps Concepts Practised

- Continuous Integration and Continuous Delivery fundamentals.
- Git branching and Pull Request workflows.
- GitHub Actions workflows, jobs, steps, runners, secrets and job dependencies.
- Automated Python testing.
- Docker image building and containerization.
- Docker Hub authentication and image publishing.
- Image tagging using `latest` and commit SHA.
- Artifact promotion across deployment environments.
- Health checks and deployment verification.
- Deployment strategies and rollback concepts.

## Future Improvements

- Implement automated deployment to a remote staging server.
- Add a production deployment job with approval requirements.
- Introduce Docker image vulnerability scanning.
- Improve API test coverage, including error scenarios.
- Practise automated rollback using versioned Docker images.

## Author

**Afrooz Habib**

Junior DevOps Engineer | Computer Science Graduate

[GitHub Profile](https://github.com/afrooz1)

---

*This is a hands-on learning project focused on understanding CI/CD practices and applying them through GitHub Actions and Docker.*
