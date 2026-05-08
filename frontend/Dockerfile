FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

COPY . /app

# Render will set $PORT; default to 8501
ENV PORT=8501
EXPOSE 8501

# Use shell form so $PORT variable works in CMD
CMD streamlit run streamlit_app.py --server.port $PORT --server.headless true
