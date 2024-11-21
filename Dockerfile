FROM python:3.10

COPY main.py main.py

ENTRYPOINT [ "python3", "main.py"]