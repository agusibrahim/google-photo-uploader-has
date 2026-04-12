# Google Photos Uploader - Home Assistant App Dockerfile
ARG BUILD_FROM=ghcr.io/home-assistant/base:3.23
FROM ${BUILD_FROM}

# Install Python and required packages
RUN apk add --no-cache \
    python3 \
    py3-pip \
    gcc \
    musl-dev \
    libc-dev \
    linux-headers \
    cifs-utils \
    inotify-tools

# Install Python dependencies
COPY requirements.txt /tmp/
RUN pip3 install --no-cache-dir --break-system-packages -r /tmp/requirements.txt && \
    rm /tmp/requirements.txt

# Copy root filesystem
COPY rootfs /

# Set proper permissions
RUN chmod +x /etc/services.d/gphotos/run && \
    chmod +x /usr/bin/gphotos_uploader.py

LABEL \
    org.opencontainers.image.title="Home Assistant App: Google Photos Uploader" \
    org.opencontainers.image.description="Monitor a folder and automatically upload photos to Google Photos in original quality." \
    org.opencontainers.image.source="https://github.com/agusibrahim/google-photo-uploader-has" \
    org.opencontainers.image.licenses="MIT"
