FROM python:3.10

# all files will be copied here 
WORKDIR /app

COPY main.py main.py

ENTRYPOINT [ "python3", "./app/main.py"]