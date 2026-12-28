FROM python:3.12-slim

WORKDIR /app

COPY app.py database.py ./

EXPOSE 8000

CMD ["python", "app.py"]
