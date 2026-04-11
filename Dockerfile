FROM python:3.10

WORKDIR /app

COPY . .

RUN pip install --no-cache-dir -r requirements.txt

# Run via module (important for validator)
CMD ["python", "-m", "server.app"]
