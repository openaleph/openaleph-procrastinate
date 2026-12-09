FROM python:3.14-slim

RUN apt-get update && \
    apt-get install -y git pkg-config libicu-dev build-essential && \
    apt-get autoremove -y && apt-get clean && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /src

COPY requirements.txt ./
RUN pip install --no-cache-dir --no-deps -r requirements.txt

COPY openaleph_procrastinate /src/openaleph_procrastinate
COPY setup.py pyproject.toml README.md VERSION LICENSE NOTICE /src/

RUN pip install --no-cache-dir --no-deps -q .

ENV PROCRASTINATE_APP="openaleph_procrastinate.lakehouse.app"
CMD ["procrastinate", "worker", "-q", "openaleph-procrastinate"]
