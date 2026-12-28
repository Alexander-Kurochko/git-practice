FROM python:3.12-slim

WORKDIR /app

COPY app.py database.py ./

CMD ["python", "app.py"]
