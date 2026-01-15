@echo off
setlocal enabledelayedexpansion
title INSTALADOR PDF ASSEMBLER v1.0
color 0B

:: --- CONFIGURACIÓN DE RUTAS Y URLs ---
set "APP_NAME=PDF Assembler"
set "INSTALL_DIR=%ProgramFiles%\%APP_NAME%"
set "DOCS_DIR=%USERPROFILE%\Documents\%APP_NAME%"
set "URL_PYTHON=https://www.python.org/ftp/python/3.10.11/python-3.10.11-amd64.exe"
set "URL_TESS=https://digi.bib.uni-mannheim.de/tesseract/tesseract-ocr-w64-setup-5.3.1.20230401.exe"
set "URL_GS=https://github.com/artifexsoftware/ghostpdl-downloads/releases/download/gs10011/gs10011w64.exe"

echo ======================================================
echo    INSTALADOR AUTONOMO: %APP_NAME%
echo ======================================================

:: 1. VERIFICAR PERMISOS
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo [ERROR] Debes ejecutar este script como ADMINISTRADOR.
    pause
    exit /b
)

:: 2. CREAR DIRECTORIOS PROFESIONALES
echo [*] Configurando rutas de sistema...
if not exist "%INSTALL_DIR%" mkdir "%INSTALL_DIR%"
if not exist "%DOCS_DIR%\Entrada" mkdir "%DOCS_DIR%\Entrada"
if not exist "%DOCS_DIR%\Finalizados" mkdir "%DOCS_DIR%\Finalizados"

:: 3. DESCARGA DE DEPENDENCIAS (Usando CURL nativo)
echo [*] Descargando componentes necesarios (esto puede tardar)...
echo [+] Bajando Python...
curl -L -# %URL_PYTHON% -o python_setup.exe
echo [+] Bajando Tesseract OCR...
curl -L -# %URL_TESS% -o tesseract_setup.exe
echo [+] Bajando Ghostscript...
curl -L -# %URL_GS% -o gs_setup.exe

:: 4. INSTALACION SILENCIOSA
echo [*] Instalando Python (Capa Base)...
start /wait python_setup.exe /quiet InstallAllUsers=1 PrependPath=1
echo [*] Instalando Motores de Procesado (Tesseract y GS)...
start /wait tesseract_setup.exe /S
start /wait gs_setup.exe /S

:: 5. CONFIGURACIÓN DEL PATH DE WINDOWS (Para Tesseract)
echo [*] Registrando variables de entorno...
setx PATH "%PATH%;C:\Program Files\Tesseract-OCR;C:\Program Files\gs\gs10.06.1\bin" /M >nul

:: 6. INSTALACION DE LIBRERIAS PYTHON (PIP)
echo [*] Instalando librerias de Vision Artificial y PDF...
"%ProgramFiles%\Python310\python.exe" -m pip install --upgrade pip
"%ProgramFiles%\Python310\python.exe" -m pip install customtkinter Pillow opencv-python img2pdf ocrmypdf

:: 7. MOVER BINARIOS Y LIMPIEZA
echo [*] Limpiando instaladores y moviendo aplicacion...
if exist "PDF Assembler.py" copy /Y "PDF Assembler.py" "%INSTALL_DIR%\"
del /f /q python_setup.exe
del /f /q tesseract_setup.exe
del /f /q gs_setup.exe

:: 8. FINALIZACIÓN
echo ======================================================
echo    INSTALACION COMPLETADA EXITOSAMENTE
echo ======================================================
echo Localizacion: %INSTALL_DIR%
echo Proyectos: %DOCS_DIR%
echo.
echo Presiona una tecla para iniciar la aplicacion...
pause
start "" "%ProgramFiles%\Python310\pythonw.exe" "%INSTALL_DIR%\PDF Assembler.py"
exit
