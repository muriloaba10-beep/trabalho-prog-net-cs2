@echo off
cd /d "%~dp0"
if not exist "venv\Scripts\python.exe" (
  echo Criando ambiente virtual...
  python -m venv venv
  if errorlevel 1 goto erro
)
venv\Scripts\python.exe -m django --version >nul 2>&1
if errorlevel 1 (
  echo Instalando dependencias. E necessario ter internet na primeira vez...
  venv\Scripts\python.exe -m pip install -r requirements.txt
  if errorlevel 1 goto erro
)
set "PRIMEIRA_EXECUCAO=0"
if not exist "db.sqlite3" set "PRIMEIRA_EXECUCAO=1"
venv\Scripts\python.exe manage.py migrate
if errorlevel 1 goto erro
if "%PRIMEIRA_EXECUCAO%"=="1" (
  venv\Scripts\python.exe manage.py loaddata dados.json
  if errorlevel 1 goto erro
)
echo Acesse http://127.0.0.1:8000/ e mantenha esta janela aberta.
start "" http://127.0.0.1:8000/
venv\Scripts\python.exe manage.py runserver
pause
exit /b
:erro
echo Nao foi possivel iniciar. Verifique se o Python e a internet estao disponiveis e consulte o README.
pause
exit /b 1
