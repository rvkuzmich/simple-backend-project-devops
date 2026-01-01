FROM python:3.11-alpine

WORKDIR /app

COPY app.py .

RUN apk add --no-cache curl

RUN addgroup -g 1000 -S appuser && \
    adduser -u 1000 -S appuser -G appuser && \
    chown -R appuser:appuser /app

USER appuser

EXPOSE 8080

CMD ["python", "app.py"]
