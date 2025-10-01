# Python slim image with Streamlit, Pydantic, Pandas, FastAPI, Azure SDK, and CA certs
# Base small image
FROM python:3.13.7-slim-bookworm

# Prevents Python from writing .pyc files and enables output flushing
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

# Install system dependencies and CA certificates
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
       ca-certificates \
       build-essential \
    && update-ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Create a non-root user
RUN useradd -m -u 1000 appuser
WORKDIR /app

# Copy only minimal files first for better layer caching
COPY requirements.txt /app/requirements.txt

# Install Python dependencies
# - streamlit (UI)
# - pydantic (data validation)
# - pandas (dataframes)
# - fastapi + uvicorn (API server)
# - azure-identity + azure-storage-blob (common Azure SDKs)
# If you need more Azure SDKs, add them to the list or requirements.txt
RUN pip install --no-cache-dir \
    -r /app/requirements.txt \
    streamlit \
    pydantic \
    pandas \
    fastapi \
    "uvicorn[standard]" \
    azure-identity \
    azure-storage-blob

