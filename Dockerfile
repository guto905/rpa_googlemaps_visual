# Use an image with Chrome installed (lightweight alternative could be used)
FROM python:3.11-slim

# Install dependencies for Chrome
RUN apt-get update && apt-get install -y wget gnupg2 ca-certificates unzip \
    fonts-liberation libnss3 libatk1.0-0 libatk-bridge2.0-0 libx11-xcb1 libxcomposite1 libxdamage1 libxrandr2 libxkbcommon0 libgtk-3-0 libasound2 libgbm1 xvfb \
    && rm -rf /var/lib/apt/lists/*

# Install Google Chrome
RUN wget -q -O /tmp/chrome.deb https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb \
    && apt-get update \
    && apt-get install -y /tmp/chrome.deb || true \
    && rm /tmp/chrome.deb

WORKDIR /app

COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY . /app

ENV PYTHONUNBUFFERED=1
ENV HEADLESS=true
ENV OUTPUT_DIR=/app/outputs

RUN mkdir -p /app/outputs

CMD ["python", "-m", "src.main"]
