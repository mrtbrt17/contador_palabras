# Pedir al usuario la ruta de un archivo de texto
import os
import re
from collections import Counter

def contar_palabras(ruta_archivo):
    """
    Función para contar palabras en un archivo de texto
    """
    try:
        # Verificar si el archivo existe
        if not os.path.exists(ruta_archivo):
            print(f"❌ Error: El archivo '{ruta_archivo}' no existe.")
            return None
        
        # Verificar si es un archivo de texto
        if not ruta_archivo.lower().endswith(('.txt', '.md', '.py', '.js', '.html', '.css')):
            print(f"⚠️  Advertencia: '{ruta_archivo}' no parece ser un archivo de texto.")
            respuesta = input("¿Deseas continuar de todas formas? (s/n): ").lower()
            if respuesta not in ['s', 'si', 'sí', 'y', 'yes']:
                return None
        
        # Leer el archivo
        with open(ruta_archivo, 'r', encoding='utf-8') as archivo:
            contenido = archivo.read()
        
        # Limpiar el contenido (remover caracteres especiales y convertir a minúsculas)
        contenido_limpio = re.sub(r'[^\w\s]', ' ', contenido.lower())
        
        # Dividir en palabras y filtrar palabras vacías
        palabras = [palabra for palabra in contenido_limpio.split() if palabra.strip()]
        
        # Contar palabras
        contador = Counter(palabras)
        
        return {
            'total_palabras': len(palabras),
            'palabras_unicas': len(contador),
            'conteo_detallado': contador,
            'contenido': contenido
        }
        
    except UnicodeDecodeError:
        print(f"❌ Error: No se puede leer el archivo '{ruta_archivo}'. Puede que no sea un archivo de texto válido.")
        return None
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        return None

def mostrar_estadisticas(resultado, ruta_archivo):
    """
    Función para mostrar las estadísticas del conteo
    """
    if resultado is None:
        return
    
    print("\n" + "="*60)
    print(f"📊 ESTADÍSTICAS DEL ARCHIVO: {os.path.basename(ruta_archivo)}")
    print("="*60)
    print(f"📁 Ruta completa: {os.path.abspath(ruta_archivo)}")
    print(f"📝 Total de palabras: {resultado['total_palabras']:,}")
    print(f"🔤 Palabras únicas: {resultado['palabras_unicas']:,}")
    
    # Mostrar las 10 palabras más frecuentes
    print(f"\n🏆 TOP 10 PALABRAS MÁS FRECUENTES:")
    print("-" * 40)
    for i, (palabra, frecuencia) in enumerate(resultado['conteo_detallado'].most_common(10), 1):
        print(f"{i:2d}. '{palabra}': {frecuencia:,} veces")
    
    # Mostrar estadísticas adicionales
    if resultado['total_palabras'] > 0:
        print(f"\n📈 ESTADÍSTICAS ADICIONALES:")
        print("-" * 40)
        print(f"Promedio de palabras por línea: {resultado['total_palabras'] / len(resultado['contenido'].splitlines()):.1f}")
        print(f"Líneas en el archivo: {len(resultado['contenido'].splitlines()):,}")
        print(f"Caracteres (con espacios): {len(resultado['contenido']):,}")
        print(f"Caracteres (sin espacios): {len(resultado['contenido'].replace(' ', '')):,}")

def main():
    """
    Función principal del programa
    """
    print("🔤 CONTADOR DE PALABRAS")
    print("=" * 30)
    
    while True:
        # Pedir al usuario la ruta del archivo
        ruta_archivo = input("\n📁 Ingresa la ruta del archivo de texto (o 'salir' para terminar): ").strip()
        
        # Verificar si el usuario quiere salir
        if ruta_archivo.lower() in ['salir', 'exit', 'quit', 'q']:
            print("👋 ¡Hasta luego!")
            break
        
        # Si no se ingresó nada, continuar
        if not ruta_archivo:
            print("⚠️  Por favor ingresa una ruta válida.")
            continue
        
        # Contar palabras en el archivo
        resultado = contar_palabras(ruta_archivo)
        
        # Mostrar estadísticas
        mostrar_estadisticas(resultado, ruta_archivo)
        
        # Preguntar si quiere continuar
        continuar = input("\n🔄 ¿Deseas analizar otro archivo? (s/n): ").lower()
        if continuar not in ['s', 'si', 'sí', 'y', 'yes']:
            print("👋 ¡Hasta luego!")
            break

if __name__ == "__main__":
    main()
