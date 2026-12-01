# Architecture: Log Sanitiser & AI-Powered Observability Pipeline

This document provides a technical overview of the system architecture, component responsibilities, and data flows.

## 1. Design Principles
*   **Security-by-Design:** Redaction occurs at the edge (Vector), ensuring sensitive data never reaches long-term storage or analysis tools.
*   **Event-Driven RCA:** Troubleshooting automation is triggered only by anomaly detection, optimizing costs and reducing alert fatigue.
*   **Decoupled Components:** Services interact via standardized interfaces (logs, API, network), allowing for independent scaling and replacement.
*   **Production-Grade Reliability:** All components are containerized and managed via Docker Compose, facilitating easy environment reproduction.

---

## 2. Component Architecture

### A. Data Ingestion & Sanitisation
*   **Log Generator:** A Python service simulating microservice workloads. It generates unstructured logs containing synthetic PII, API keys, and database credentials to stress test the redaction pipeline.
*   **Vector Pipeline:** The "Edge Processor." It consumes raw logs from the `log-generator`, applies regex-based masking in real-time, removes internal metadata to prevent mapping conflicts, and routes the sanitized data to Elasticsearch and persistent file storage.

### B. Storage & Visualization
*   **Elasticsearch (ELK Stack):** Acts as the centralized, secure log data store. It indexes the redacted logs, enabling performant search and analytics.
*   **Kibana:** Provides the frontend visualization layer for Elasticsearch, allowing DevOps engineers to build dashboards, search log patterns, and monitor system health.

### C. AI-Driven Troubleshooting (RCA Bot)
*   **RCA Bot:** An event-driven monitoring service implemented in Python. It polls Elasticsearch based on configurable `trigger_thresholds`. Upon detecting an anomaly (e.g., error volume exceeded), it fetches the relevant error logs, generates a context-aware prompt, and invokes the **Gemini LLM** to perform a root cause analysis.
*   **Slack Integration:** Proactively delivers the LLM-generated RCA and troubleshooting steps to engineering teams, drastically reducing Mean Time to Resolution (MTTR).

### D. Validation & Load Testing
*   **Stress Agent:** A lightweight container running `stress-ng`. It is used to induce CPU and memory pressure on the system, forcing the log generator into failure modes to validate the RCA Bot's detection capabilities.

---

## 3. Data Flow

1.  **Ingestion:** The `log-generator` outputs raw logs to the Docker logs stream.
2.  **Transformation:** `Vector` intercepts these logs, applies redaction transforms (e.g., masking API keys/emails), and converts them to JSON.
3.  **Persistence:** Redacted JSON logs are indexed in `Elasticsearch`.
4.  **Anomaly Detection:** The `rca-bot` continuously polls Elasticsearch for logs matching "error" or other anomaly patterns.
5.  **AI Inference:** If the threshold of errors is met, the `rca-bot` constructs a prompt (using `config.yaml` templates) and sends the redacted logs to the Gemini API.
6.  **Alerting:** The LLM-generated RCA report is sent via `Slack Webhook` to the team.

---

## 4. Configuration Architecture

The system utilizes a dual-config approach for robustness:
1.  **YAML (`rca_bot/config.yaml`):** Stores structured logic (prompts, thresholds, model settings), promoting maintainability.
2.  **Environment Variables:** Used for sensitive secrets (`GEMINI_API_KEY`, `SLACK_WEBHOOK_URL`), supporting both containerized production and local development workflows.
