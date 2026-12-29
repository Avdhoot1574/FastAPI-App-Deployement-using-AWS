# GitHub OIDC setup for AWS

This repository is designed to use GitHub OIDC instead of permanent AWS access keys.

## Why OIDC?

GitHub Actions obtains a short-lived token and assumes an AWS IAM role. You do not save a permanent AWS access key or secret access key in GitHub.

## Important for repositories created after 15 July 2026

GitHub's default OIDC subject now includes immutable owner and repository IDs. The expected format for a workflow on the `main` branch is:

```text
repo:OWNER@OWNER_ID/REPO@REPO_ID:ref:refs/heads/main
```

You can retrieve the IDs with GitHub CLI after creating the repository:

```powershell
gh auth login
gh api repos/YOUR_GITHUB_USERNAME/cloud-devops-fastapi --jq '{owner_id:.owner.id, repo_id:.id}'
```

## 1. Create the GitHub OIDC provider in AWS

In AWS IAM, create an OpenID Connect identity provider if your account does not already have one:

- Provider URL: `https://token.actions.githubusercontent.com`
- Audience: `sts.amazonaws.com`

## 2. Create the GitHub Actions role

Create an IAM role named:

```text
cloud-devops-fastapi-github-actions-role
```

Use `iam/github-oidc-trust-policy-template.json` as the trust policy after replacing:

- `<AWS_ACCOUNT_ID>`
- `<GITHUB_OWNER>`
- `<OWNER_ID>`
- `<GITHUB_REPO>`
- `<REPO_ID>`

Attach an inline permissions policy using `iam/github-actions-permissions.json`.

## 3. Add GitHub repository variables

Open:

**GitHub repository → Settings → Secrets and variables → Actions → Variables**

Create these repository variables:

```text
AWS_REGION=eu-west-2
AWS_ROLE_ARN=arn:aws:iam::<ACCOUNT_ID>:role/cloud-devops-fastapi-github-actions-role
ECS_EXECUTION_ROLE_ARN=<terraform output ecs_execution_role_arn>
ECS_INFRASTRUCTURE_ROLE_ARN=<terraform output ecs_infrastructure_role_arn>
```

No permanent AWS secret key is required.
