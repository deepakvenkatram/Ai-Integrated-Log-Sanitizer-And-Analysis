FROM python:3.12-slim

WORKDIR /app

# Copy the already-installed dependencies from the host to the container's site-packages
COPY venv/lib/python3.12/site-packages /usr/local/lib/python3.12/site-packages

COPY rca_bot/ /app/rca_bot/
COPY exports/ /app/exports/

CMD ["python3", "rca_bot/analyze.py"]
