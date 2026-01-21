FROM python:3.11-slim 

WORKDIR /app

RUN apt-get update && apt-get install -y curl && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir uv

COPY pyproject.toml ./

# Add the virtual environment to the PATH so dependencies are found
ENV PATH="/app/.venv/bin:$PATH"

RUN uv sync 

COPY app ./app

EXPOSE 8000

CMD ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
