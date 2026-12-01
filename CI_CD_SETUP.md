# CI/CD Deployment Guide

This guide explains how to set up GitHub Actions for automated deployment.

## 1. GitHub Repository Secrets
To enable automated deployment, add the following secrets to your GitHub repository:
- Go to **Settings** > **Secrets and variables** > **Actions**.
- Click **New repository secret**.

Add these:
- `GEMINI_API_KEY`: Your Gemini API Key.
- `SLACK_WEBHOOK_URL`: Your Slack Webhook URL.
- `SERVER_HOST`: IP address or domain of your remote server.
- `SERVER_USER`: SSH username for the server.
- `SSH_PRIVATE_KEY`: Your private SSH key to access the server.

## 3. Managing Pipeline Triggers

The deployment pipeline can be configured to run automatically or manually by modifying the `on:` section in `.github/workflows/deploy.yml`.

### Option A: Manual Trigger (Current Configuration)
This prevents automatic deployments. You must trigger the pipeline manually from the GitHub Actions tab.
```yaml
on:
  workflow_dispatch:
```

### Option B: Automatic Trigger on Push
This triggers the pipeline every time you push to the `main` branch.
```yaml
on:
  push:
    branches:
      - main
```

