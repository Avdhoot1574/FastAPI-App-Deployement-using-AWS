# End-to-End Cloud DevOps Project on AWS

A beginner-friendly but portfolio-ready DevOps project that demonstrates a complete software delivery pipeline:

**FastAPI → Tests → Docker → Amazon ECR → GitHub Actions → Amazon ECS Fargate Express Mode → HTTPS endpoint**

## What this project demonstrates

- Python/FastAPI application development
- Automated testing with `pytest`
- Docker containerization
- Git and GitHub workflow
- AWS Elastic Container Registry (ECR)
- Amazon ECS on AWS Fargate
- Infrastructure as Code with Terraform
- IAM roles and least-privilege concepts
- Secure GitHub Actions authentication with AWS OIDC
- Continuous Integration (CI)
- Continuous Deployment (CD)
- Health checks
- Automatic scaling
- CloudWatch-backed ECS logging/monitoring

## Architecture

```text
Developer
   |
   | git push
   v
GitHub Repository
   |
   v
GitHub Actions
   |-- Run pytest
   |-- Build Docker image
   |-- Authenticate to AWS with OIDC
   |-- Push image to Amazon ECR
   |-- Deploy image to ECS Express Mode
   v
Amazon ECS / Fargate
   |
   | HTTPS
   v
Public Application URL
```

ECS Express Mode manages supporting components such as the Application Load Balancer, networking defaults, auto scaling and monitoring while keeping the resources visible in your AWS account.

---

# Phase 1 — Run the application locally

## 1. Create a Python virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

## 2. Install dependencies

```powershell
pip install -r requirements.txt
```

## 3. Run the tests

```powershell
pytest -q
```

You should see three passing tests.

## 4. Start the API

```powershell
uvicorn app.main:app --reload --port 8080
```

Open:

```text
http://127.0.0.1:8080
http://127.0.0.1:8080/health
http://127.0.0.1:8080/docs
```

---

# Phase 2 — Run with Docker

Build the image:

```powershell
docker build -t cloud-devops-fastapi:local .
```

Run it:

```powershell
docker run --rm -p 8080:8080 cloud-devops-fastapi:local
```

Test:

```powershell
Invoke-RestMethod http://localhost:8080/health
```

---

# Phase 3 — Provision the AWS foundation with Terraform

The Terraform configuration creates:

- Amazon ECR repository
- ECS task execution IAM role
- ECS Express infrastructure IAM role
- ECR image lifecycle policy

Prerequisites:

- AWS CLI installed and authenticated
- Terraform installed
- An AWS account

Confirm AWS access:

```powershell
aws sts get-caller-identity
```

Then:

```powershell
cd infra
terraform init
terraform fmt -check
terraform validate
terraform plan
terraform apply
```

After applying, save the outputs:

```powershell
terraform output
```

You will need the two IAM role ARNs for GitHub repository variables.

Return to the repository root:

```powershell
cd ..
```

---

# Phase 4 — Create the GitHub repository

Example commands:

```powershell
git init
git add .
git commit -m "Initial end-to-end cloud DevOps project"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/cloud-devops-fastapi.git
git push -u origin main
```

The first push will run the test job. The deployment job stays skipped until `AWS_ROLE_ARN` is configured. Before deploying, complete the OIDC setup in:

```text
docs/oidc-setup.md
```

---

# Phase 5 — Configure GitHub Actions

Create these GitHub repository variables:

```text
AWS_REGION
AWS_ROLE_ARN
ECS_EXECUTION_ROLE_ARN
ECS_INFRASTRUCTURE_ROLE_ARN
```

**Important:** the actual workflow expects the uppercase variable `AWS_ROLE_ARN`; use that exact spelling.

Recommended values:

```text
AWS_REGION=eu-west-2
AWS_ROLE_ARN=<GitHub Actions IAM role ARN>
ECS_EXECUTION_ROLE_ARN=<Terraform output>
ECS_INFRASTRUCTURE_ROLE_ARN=<Terraform output>
```

The pipeline is stored at:

```text
.github/workflows/ci-cd.yml
```

For every pull request to `main`, GitHub Actions runs the tests.

Once the AWS repository variables are configured, every push to `main` (or a manual workflow run) makes GitHub Actions:

1. Runs tests.
2. Authenticates to AWS using OIDC.
3. Logs into ECR.
4. Builds the Docker image.
5. Tags the image with the Git commit SHA.
6. Pushes it to ECR.
7. Creates or updates the ECS Express service.
8. Performs a `/health` load-balancer health check.
9. Publishes the live application URL in the GitHub Actions job summary.

---

# Phase 6 — Prove continuous deployment

Change the message in `app/main.py`, for example:

```python
"message": "My second automated DevOps deployment is live!"
```

Commit and push:

```powershell
git add .
git commit -m "Update application message"
git push
```

Watch GitHub Actions. When the workflow finishes, refresh the AWS application URL. Your change should be live without manually deploying the container.

That is Continuous Deployment.

---

# Useful AWS checks

List ECR images:

```powershell
aws ecr list-images --repository-name cloud-devops-fastapi --region eu-west-2
```

List ECS clusters:

```powershell
aws ecs list-clusters --region eu-west-2
```

Describe the Express service from the AWS console under Amazon ECS.

---

# Cleanup

Cloud resources can generate charges. When you finish practising, delete the ECS Express service first from the ECS console or AWS CLI, then destroy the Terraform-managed foundation:

```powershell
cd infra
terraform destroy
```

The Terraform configuration allows the practice ECR repository to be removed with its images during cleanup.

---
