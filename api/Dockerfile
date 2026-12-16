FROM python:3.12-slim
WORKDIR /app
COPY app.py .
RUN apt-get update && \
    apt-get install -y curl
EXPOSE 5000
CMD ["python", "app.py"]
