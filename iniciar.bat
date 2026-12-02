@echo off
cd /d "%~dp0"
echo Instalando dependencias...
python -m pip install -r requirements.txt
echo.
echo Abrindo o navegador em http://127.0.0.1:5000
start "" http://127.0.0.1:5000
echo Servidor ligado. Para parar, feche esta janela.
python -m backend.app
pause
