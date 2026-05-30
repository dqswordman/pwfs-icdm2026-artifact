FROM python:3.9-slim
WORKDIR /artifact
COPY environment/requirements.txt /artifact/environment/requirements.txt
RUN pip install --no-cache-dir -r environment/requirements.txt
COPY . /artifact
