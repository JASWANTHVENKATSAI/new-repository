FROM python:3.11-slim
WORKDIR /service
COPY ml-service/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY ml-service/app ./app
COPY data/raw/Crop_recommendation.csv ./data/Crop_recommendation.csv
COPY data/processed/climate/Dataset_B_Historical_Climate_2015_2025_Point_15_9_80_5.csv ./data/historical_climate.csv
RUN mkdir -p /service/artifacts
ENV CROP_DATA_PATH=/service/data/Crop_recommendation.csv
ENV CLIMATE_DATA_PATH=/service/data/historical_climate.csv
ENV MODEL_DIR=/service/artifacts
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
