FROM python:3.13

RUN pip install fastapi uvicorn

COPY . . 

CMD ["uvicorn" , "main:app","--host" , "0.0.0.0" , "--port","8000"]