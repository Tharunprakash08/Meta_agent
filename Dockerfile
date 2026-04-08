FROM python:3.10-slim

WORKDIR /app

COPY . .

RUN pip install --no-cache-dir fastapi uvicorn requests openai pydantic

EXPOSE 7860

CMD ["python", "inference.py"]