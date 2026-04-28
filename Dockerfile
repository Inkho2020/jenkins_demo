FROM python:3.14
RUN pip install uv
WORKDIR /app
COPY pyproject.toml .
COPY uv.lock .
RUN uv sync --frozen --no-cache
COPY src/main.py .
EXPOSE 8000
CMD ["uv", "run", "python", "main.py"]
