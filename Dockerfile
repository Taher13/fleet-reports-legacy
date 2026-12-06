FROM python:3.11.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py ./
COPY reports ./reports
COPY var ./var
COPY config ./config
EXPOSE 8086
CMD ["flask", "--app", "app", "run", "--host", "0.0.0.0", "--port", "8086"]
