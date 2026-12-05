FROM python:3.12-slim
WORKDIR /app
COPY mcp_server.py /app/mcp_server.py
ENV PYTHONUNBUFFERED=1
ENTRYPOINT ["python", "-u", "/app/mcp_server.py"]
