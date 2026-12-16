From python:3.12-slim

WORKDIR /app

COPY main_calcul.py .

CMD ["python","main_calcul.py"]
