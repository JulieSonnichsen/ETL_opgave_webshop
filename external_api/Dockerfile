FROM python:3.12-slim

WORKDIR /app

COPY external_api/requirements.txt ./requirements.txt
COPY external_api/requirements-dev.txt ./requirements-dev.txt

RUN pip install --no-cache-dir -r requirements-dev.txt

COPY external_api/app ./app
COPY external_api/tests ./tests
COPY shared ./shared

EXPOSE 8000

CMD ["python", "-m", "app.cli"]