FROM mcr.microsoft.com/playwright/python:v1.49.0-jammy
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY server.py .
CMD ["gunicorn", "-b", "0.0.0.0:10000", "--timeout", "120", "server:app"]
