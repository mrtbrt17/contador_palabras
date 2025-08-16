# Script de PowerShell para ejecutar tests
Write-Host "🧪 EJECUTANDO TESTS DEL CONTADOR DE PALABRAS" -ForegroundColor Green
Write-Host "===============================================" -ForegroundColor Green

# Activar entorno virtual
& ".\Scripts\Activate.ps1"

# Ejecutar tests
python test_contador.py

# Pausar para ver resultados
Read-Host "Presiona Enter para continuar..."
