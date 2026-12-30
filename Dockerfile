FROM ollama/ollama:latest

# Install Python and curl
RUN apt-get update && apt-get install -y --no-install-recommends \
    python3 python3-pip curl ca-certificates \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Install Python dependencies
COPY requirements.txt /app/requirements.txt
RUN pip3 install --no-cache-dir -r /app/requirements.txt

# Copy app
COPY . /app

# Make startup script executable
RUN chmod +x /app/start.sh

EXPOSE 7860

CMD ["/app/start.sh"]