
FROM python:3.12-slim

# Configure Python runtime
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    APP_ENV=production

# Apply available operating system updates
RUN apt-get update && \
    apt-get upgrade -y && \
    rm -rf /var/lib/apt/lists/*

# Set the working directory
WORKDIR /app

# Create an unprivileged user
RUN groupadd --gid 10001 mednova && \
    useradd --uid 10001 --gid 10001 \
    --no-create-home --shell /usr/sbin/nologin mednova

# Install runtime dependencies
COPY app/requirements.txt .
RUN python -m pip install --no-cache-dir --upgrade pip && \
    python -m pip install --no-cache-dir -r requirements.txt && \
    python -m pip check && \
    python -m pip uninstall -y pip

# Copy application source code
COPY app/app.py .

# Run the application as a non-root user
USER 10001:10001

# Document the application port
EXPOSE 8000

# Start the application server
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "2", "--worker-tmp-dir", "/tmp", "--no-control-socket", "--access-logfile", "-", "--error-logfile", "-", "app:app"]

