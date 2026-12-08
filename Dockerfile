FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

# Les arguments passés à `docker run` sont transmis à app.py
ENTRYPOINT ["python", "app.py"]
