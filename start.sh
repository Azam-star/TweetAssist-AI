#!/usr/bin/env bash
set -e

# Start Ollama daemon in background
ollama serve &

# Wait for Ollama to be ready
for i in $(seq 1 60); do
  if curl -s http://localhost:11434/api/tags >/dev/null 2>&1; then
    break
  fi
  sleep 2
done

# Pull required models (idempotent)
ollama pull gemma3
ollama pull mxbai-embed-large

# Build vector DB if empty
python vector.py

# Run Streamlit
exec streamlit run main.py --server.port 7860 --server.address 0.0.0.0 --server.headless true