@echo off

echo ***TaxiAPI***
echo Run API server

python -m uvicorn api.main:app --host 127.0.0.1 --port 60000

pause