# Python + uv in one small image
FROM ghcr.io/astral-sh/uv:python3.13-bookworm-slim

WORKDIR /app

# Faster startup and reliable logs in containers
ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    PYTHONUNBUFFERED=1

# 1) Install dependencies first (cached unless pyproject/uv.lock change)
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-install-project --no-dev

# 2) Copy the server code
COPY server.py ./

# Run as a non-root user (Kubernetes best practice)
RUN useradd --create-home --uid 1000 appuser && chown -R appuser /app
USER appuser

# Use the virtual environment uv created
ENV PATH="/app/.venv/bin:$PATH"

EXPOSE 8000

# Serve MCP over HTTP at http://<host>:8000/mcp
CMD ["fastmcp", "run", "server.py", "--transport", "http", "--host", "0.0.0.0", "--port", "8000"]
