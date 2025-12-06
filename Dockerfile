FROM arm32v7/debian:bullseye-slim

# Install system dependencies
RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip \
    python3-dev \
    gcc \
    g++ \
    make \
    && rm -rf /var/lib/apt/lists/*

# Install Python packages using piwheels
RUN pip3 install --no-cache-dir \
    --index-url https://www.piwheels.org/simple \
    --extra-index-url https://pypi.org/simple \
    numpy==1.21.6 \
    pandas==1.5.3 \
    selenium \
    webdriver-manager

WORKDIR /workspace
CMD ["python3"]
