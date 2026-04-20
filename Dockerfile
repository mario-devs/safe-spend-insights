# Use official Python slim image for performance
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies (needed for cryptography/numpy)
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code and initial data
COPY . .

# Environment variables for Python
ENV PYTHONPATH=/app/src
ENV PYTHONUNBUFFERED=1

# Command to run mock generation and then the main audit app
CMD ["bash", "-c", "python src/generate_mock.py && python src/app.py"]
