FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8810

ENV DEBUG = False
ENV PORT = 8810
ENV GAME_CSV_FILES = /app/games.csv

CMD ["uvicorn","main:app","--host","0.0.0.0","--port","8810"]