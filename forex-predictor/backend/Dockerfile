FROM python:3.11-slim
WORKDIR /app
COPY ./app /app
COPY ../model.joblib /app/../model.joblib
RUN pip install --no-cache-dir --upgrade pip
RUN pip install --no-cache-dir fastapi uvicorn[standard] numpy scikit-learn joblib
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
