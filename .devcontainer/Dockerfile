FROM python:3.12

WORKDIR /workspaces/ETL_opgave_webshop

COPY data_processing_pipeline/requirements.txt ./data_processing_pipeline/
COPY data_processing_pipeline/requirements-dev.txt ./data_processing_pipeline/

COPY external_api/requirements.txt ./external_api/
COPY external_api/requirements-dev.txt ./external_api/

RUN pip install --no-cache-dir \
-r data_processing_pipeline/requirements-dev.txt \
-r external_api/requirements-dev.txt

CMD ["sleep", "infinity"]