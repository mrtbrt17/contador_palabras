# 🔤 Contador de Palabras

Un programa en Python para contar palabras en archivos de texto con estadísticas detalladas.

## 🚀 Características

- ✅ Cuenta total de palabras en archivos de texto
- ✅ Identifica palabras únicas
- ✅ Muestra las 10 palabras más frecuentes
- ✅ Estadísticas adicionales (líneas, caracteres, promedio)
- ✅ Soporte para múltiples formatos (.txt, .md, .py, .js, .html, .css)
- ✅ Manejo de errores robusto
- ✅ Interfaz de usuario amigable

## 📋 Requisitos

- Python 3.6 o superior
- Solo usa librerías estándar de Python (no requiere instalaciones adicionales)

## 🛠️ Instalación

1. **Clona o descarga el proyecto**
2. **Crea un entorno virtual (recomendado):**
   ```bash
   python -m venv venv
   ```

3. **Activa el entorno virtual:**
   - **Windows PowerShell:**
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```
   - **Windows Command Prompt:**
     ```cmd
     venv\Scripts\activate.bat
     ```
   - **Linux/Mac:**
     ```bash
     source venv/bin/activate
     ```

## 🎯 Uso

### Ejecutar el programa:
```bash
python contador.py
```

### Seguir las instrucciones en pantalla:
1. Ingresa la ruta del archivo que quieres analizar
2. El programa mostrará estadísticas detalladas
3. Puedes analizar múltiples archivos en la misma sesión
4. Escribe 'salir' para terminar

### Ejemplo de uso:
```
🔤 CONTADOR DE PALABRAS
==============================

📁 Ingresa la ruta del archivo de texto (o 'salir' para terminar): ejemplo.txt

============================================================
📊 ESTADÍSTICAS DEL ARCHIVO: ejemplo.txt
============================================================
📁 Ruta completa: C:\Users\...\ejemplo.txt
📝 Total de palabras: 45
🔤 Palabras únicas: 35

🏆 TOP 10 PALABRAS MÁS FRECUENTES:
----------------------------------------
 1. 'de': 4 veces
 2. 'palabras': 3 veces
 3. 'para': 2 veces
...
```

## 📁 Archivos del Proyecto

- `contador.py` - Programa principal
- `ejemplo.txt` - Archivo de ejemplo para pruebas
- `requirements.txt` - Dependencias (solo librerías estándar)
- `README.md` - Este archivo de documentación

## 🔧 Personalización

El programa es fácil de personalizar:

- **Cambiar tipos de archivo soportados:** Modifica la línea 25 en `contador.py`
- **Ajustar número de palabras más frecuentes:** Cambia el valor en la línea 67
- **Agregar nuevas estadísticas:** Modifica la función `mostrar_estadisticas`

## 🐛 Solución de Problemas

### Error de codificación:
- El programa usa UTF-8 por defecto
- Si tienes problemas, verifica que el archivo sea texto válido

### Archivo no encontrado:
- Verifica que la ruta sea correcta
- Usa rutas absolutas si es necesario

### Permisos:
- Asegúrate de tener permisos de lectura en el archivo

## 📝 Licencia

Este proyecto es de código abierto y está disponible para uso educativo y personal.

## 🤝 Contribuciones

¡Las contribuciones son bienvenidas! Puedes:
- Reportar bugs
- Sugerir nuevas características
- Mejorar la documentación
- Optimizar el código

---

¡Disfruta contando palabras! 🎉
