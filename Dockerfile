FROM python:3.11-slim

WORKDIR /app

COPY add.py /app/

CMD ["python", "-c", "from add import add; print(add(2, 3))"]