
FROM python:3.10-slim

WORKDIR /usr/src/app

COPY requirements/base.txt requirements/
COPY requirements/develop.txt requirements/
RUN pip install --no-cache-dir -r requirements/develop.txt
# RUN pip install --no-cache-dir -r requirements/production.txt

COPY . .

EXPOSE 8000

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
