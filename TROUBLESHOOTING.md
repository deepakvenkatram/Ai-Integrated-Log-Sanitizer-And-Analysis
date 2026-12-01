# Troubleshooting Guide: Log Sanitiser & Observability Pipeline

This guide helps you resolve common issues when running the pipeline in either standalone or containerized modes.

---

## 1. Connection Errors

### "Failed to establish a new connection: [Errno 111] Connection refused"
**Context:** The RCA Bot cannot reach Elasticsearch.

*   **If running in Docker:**
    Ensure `rca_bot/fetch_errors.py` is configured to use the service name (`http://elasticsearch:9200`) instead of `http://localhost:9200`. Docker containers cannot resolve `localhost` to the host machine's services.
    
*   **If running Standalone (Host):**
    Ensure `rca_bot/fetch_errors.py` is configured to use `http://localhost:9200`.

---

## 2. Configuration & Secrets

### "API key not found" or "API key not valid"
**Context:** Gemini or Slack integrations are failing.

The RCA Bot supports two configuration methods:

1.  **Environment Variables (Recommended for Production/Docker):**
    Ensure your shell has the variables exported:
    ```bash
    export GEMINI_API_KEY='your_key'
    export SLACK_WEBHOOK_URL='your_url'
    ```

2.  **`rca_bot/config.yaml` (Recommended for Local Testing):**
    If running standalone, you can place your secrets directly in `config.yaml` within a `secrets` block:
    ```yaml
    secrets:
      GEMINI_API_KEY: 'your_key'
      SLACK_WEBHOOK_URL: 'your_url'
    ```

---

## 3. Running Modes

### Running as a Containerized Service
Use this for production/demonstration.
1. Ensure your environment variables are exported.
2. Run: `docker compose up -d`
3. Check logs: `docker compose logs -f rca-bot`

### Running Standalone (Local Development)
Use this for quick code changes or debugging.
1. Create a virtual environment: `python3 -m venv venv`
2. Install dependencies: `./venv/bin/pip install -r rca_bot/requirements.txt pyyaml google-generativeai slack_sdk`
3. Configure `rca_bot/fetch_errors.py` to use `http://localhost:9200`.
4. Run: `./venv/bin/python3 rca_bot/analyze.py`

---

## 4. Docker Build Issues
If `docker compose up -d` fails during image building (e.g., due to network restrictions), the `Dockerfile` is pre-configured to copy site-packages from the host's `./venv` directory to avoid internet dependencies during the build.
*   Ensure the host's `venv` is up-to-date before building: `./venv/bin/pip install -r rca_bot/requirements.txt ...`
*   Then rebuild: `docker compose build --no-cache rca-bot`
