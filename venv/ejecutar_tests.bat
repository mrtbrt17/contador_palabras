@echo off
echo 🧪 EJECUTANDO TESTS DEL CONTADOR DE PALABRAS
echo ================================================

REM Activar entorno virtual
call Scripts\activate.bat

REM Ejecutar tests
python test_contador.py

REM Pausar para ver resultados
pause
