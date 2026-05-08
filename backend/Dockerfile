FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Install dependencies
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

# Copy application
COPY . /app

# Expose port (Render sets $PORT at runtime)
ENV PORT=5000
EXPOSE 5000

# Use a WSGI server for production; bind to the port provided by the host ($PORT)
CMD ["sh", "-c", "gunicorn wsgi:app -b 0.0.0.0:$PORT --workers 2 --threads 2 --timeout 120"]
