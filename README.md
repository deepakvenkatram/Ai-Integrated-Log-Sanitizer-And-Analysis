# Log Sanitiser & AI-Powered Observability Pipeline

![CI Pipeline](https://github.com/your-username/log_sanitiser/actions/workflows/main.yml/badge.svg)

## 📖 Overview
In modern containerized environments, application logs often accidentally capture sensitive information—such as API keys, PII, and database credentials—posing a significant security risk when aggregated for monitoring.

This project delivers a **security-first, AI-augmented observability pipeline**. It combines automated log redaction with intelligent, proactive troubleshooting to ensure developers have access to insights without compromising security compliance.

---

## Architecture
![Architecture Diagram](Architecture.png)

### Key Components
*   **Log Generator:** Simulates microservices producing sensitive logs (PII, credentials).
*   **Vector Pipeline:** Intercepts, redacts (via regex), and routes logs to storage.
*   **Elasticsearch & Kibana:** Centralized storage and visualization for redacted logs.
*   **RCA Bot:** An event-driven service that monitors Elasticsearch, detects log volume anomalies, triggers LLM analysis (Gemini), and notifies developers via Slack.
*   **Stress Agent:** Induces synthetic load to test pipeline resilience and anomaly detection.

---

## 🚀 Features

### 🛡️ Security-by-Design
*   **Real-Time Redaction:** Sensitive patterns are masked at the edge (Vector) before reaching storage.
*   **Regex Validation:** Unit tests ensure redaction rules cover PII, API keys, and connection strings.

### 🤖 AI-Powered Troubleshooting
*   **Proactive RCA:** Automatically analyzes error logs when anomalies are detected, providing actionable Root Cause Analysis.
*   **LLM Integration:** Powered by Gemini, featuring configurable system instructions for domain-specific troubleshooting.

### ⚙️ DevOps Best Practices
*   **Containerized Orchestration:** Fully managed via Docker Compose.
*   **Infrastructure-as-Code:** Automated setup and service dependency management.
*   **CI/CD:** Automated linting and testing pipeline via GitHub Actions.
*   **Proactive Alerting:** Event-driven notification system via Slack Webhooks.

---

## 🛠️ Setup & Configuration

### Prerequisites
*   [Docker](https://docs.docker.com/get-docker/) & [Docker Compose](https://docs.docker.com/compose/install/)
*   [Gemini API Key](https://aistudio.google.com/app/apikey)
*   [Slack Webhook URL](https://api.slack.com/messaging/webhooks)

### Configuration
Secrets can be managed via Environment Variables or `rca_bot/config.yaml`.

| Variable | Description |
| :--- | :--- |
| `GEMINI_API_KEY` | API Key for Gemini LLM analysis. |
| `SLACK_WEBHOOK_URL` | Webhook URL for proactive Slack notifications. |

#### Option: Environment Variables (Recommended)
```bash
export GEMINI_API_KEY='your_gemini_api_key'
export SLACK_WEBHOOK_URL='your_slack_webhook_url'
```

#### Option: Local Config (`rca_bot/config.yaml`)
```yaml
secrets:
  GEMINI_API_KEY: 'your_gemini_api_key'
  SLACK_WEBHOOK_URL: 'your_slack_webhook_url'
```

---

## ⚡ Deployment & Usage

### Launch the Stack
```bash
docker compose up -d
```

### Induce Load (Stress Test)
Restart the stress agent to simulate high-traffic anomalies:
```bash
docker compose restart stress-agent
```

### Monitor Pipeline
*   **Logs:** `docker compose logs -f vector`
*   **Bot Activity:** `docker compose logs -f rca-bot`
*   **Visualization:** Access Kibana at `http://localhost:5601`.

---

## 📚 Troubleshooting
For common issues like network connectivity, configuration, or Docker build failures, please refer to the [TROUBLESHOOTING.md](TROUBLESHOOTING.md) guide included in this repository.

---

## 📊 Portfolio Impact
This project demonstrates expertise in:
- **Security Engineering:** Implementing compliant logging pipelines.
- **Observability:** Architecting modern ELK/Vector stacks.
- **AI Integration:** Leveraging LLMs for proactive DevOps automation.
<<<<<<< HEAD
- **Operational Excellence:** CI/CD pipelines, automated testing, and event-driven alerting.
=======
- **Operational Excellence:** CI/CD pipelines, automated testing, and event-driven alerting.
>>>>>>> origin/main
