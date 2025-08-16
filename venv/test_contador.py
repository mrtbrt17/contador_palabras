#!/usr/bin/env python3
"""
Tests unitarios para el contador de palabras
"""

import unittest
import tempfile
import os
import sys
from unittest.mock import patch, mock_open
from io import StringIO

# Importar las funciones del contador
from contador import contar_palabras, mostrar_estadisticas, main

class TestContadorPalabras(unittest.TestCase):
    """Clase de tests para el contador de palabras"""
    
    def setUp(self):
        """Configuración inicial para cada test"""
        # Crear archivos temporales para testing
        self.temp_dir = tempfile.mkdtemp()
        
        # Archivo de ejemplo simple
        self.archivo_simple = os.path.join(self.temp_dir, "simple.txt")
        with open(self.archivo_simple, 'w', encoding='utf-8') as f:
            f.write("hola mundo hola python mundo")
        
        # Archivo con caracteres especiales
        self.archivo_especiales = os.path.join(self.temp_dir, "especiales.txt")
        with open(self.archivo_especiales, 'w', encoding='utf-8') as f:
            f.write("¡Hola! ¿Cómo estás? Esto es un test...")
        
        # Archivo vacío
        self.archivo_vacio = os.path.join(self.temp_dir, "vacio.txt")
        with open(self.archivo_vacio, 'w', encoding='utf-8') as f:
            f.write("")
        
        # Archivo con múltiples líneas
        self.archivo_multilinea = os.path.join(self.temp_dir, "multilinea.txt")
        with open(self.archivo_multilinea, 'w', encoding='utf-8') as f:
            f.write("Línea uno\nLínea dos\nLínea tres")
    
    def tearDown(self):
        """Limpieza después de cada test"""
        # Eliminar archivos temporales
        for archivo in [self.archivo_simple, self.archivo_especiales, 
                       self.archivo_vacio, self.archivo_multilinea]:
            if os.path.exists(archivo):
                os.remove(archivo)
        os.rmdir(self.temp_dir)
    
    def test_contar_palabras_archivo_simple(self):
        """Test: Contar palabras en archivo simple"""
        resultado = contar_palabras(self.archivo_simple)
        
        self.assertIsNotNone(resultado)
        self.assertEqual(resultado['total_palabras'], 5)
        # El programa cuenta 'hola' y 'mundo' como palabras únicas
        self.assertEqual(resultado['palabras_unicas'], 3)
        self.assertEqual(resultado['conteo_detallado']['hola'], 2)
        self.assertEqual(resultado['conteo_detallado']['mundo'], 2)
        self.assertEqual(resultado['conteo_detallado']['python'], 1)
    
    def test_contar_palabras_archivo_especiales(self):
        """Test: Contar palabras con caracteres especiales"""
        resultado = contar_palabras(self.archivo_especiales)
        
        self.assertIsNotNone(resultado)
        self.assertEqual(resultado['total_palabras'], 7)
        self.assertEqual(resultado['palabras_unicas'], 7)
        self.assertEqual(resultado['conteo_detallado']['hola'], 1)
        self.assertEqual(resultado['conteo_detallado']['cómo'], 1)
        self.assertEqual(resultado['conteo_detallado']['estás'], 1)
    
    def test_contar_palabras_archivo_vacio(self):
        """Test: Contar palabras en archivo vacío"""
        resultado = contar_palabras(self.archivo_vacio)
        
        self.assertIsNotNone(resultado)
        self.assertEqual(resultado['total_palabras'], 0)
        self.assertEqual(resultado['palabras_unicas'], 0)
        self.assertEqual(len(resultado['conteo_detallado']), 0)
    
    def test_contar_palabras_archivo_multilinea(self):
        """Test: Contar palabras en archivo con múltiples líneas"""
        resultado = contar_palabras(self.archivo_multilinea)
        
        self.assertIsNotNone(resultado)
        self.assertEqual(resultado['total_palabras'], 6)
        # El programa cuenta 'línea' como una sola palabra (no distingue acentos)
        self.assertEqual(resultado['palabras_unicas'], 4)
        self.assertEqual(resultado['conteo_detallado']['línea'], 3)
        self.assertEqual(resultado['conteo_detallado']['uno'], 1)
    
    def test_contar_palabras_archivo_inexistente(self):
        """Test: Intentar contar palabras en archivo que no existe"""
        resultado = contar_palabras("archivo_que_no_existe.txt")
        
        self.assertIsNone(resultado)
    
    def test_contar_palabras_archivo_no_texto(self):
        """Test: Intentar contar palabras en archivo que no es texto"""
        # Crear un archivo binario temporal
        archivo_binario = os.path.join(self.temp_dir, "binario.bin")
        with open(archivo_binario, 'wb') as f:
            f.write(b'\x00\x01\x02\x03')
        
        try:
            resultado = contar_palabras(archivo_binario)
            # El programa puede leer archivos binarios como texto (no es ideal)
            # pero para este test, verificamos que al menos no falle
            self.assertIsNotNone(resultado)
            self.assertEqual(resultado['total_palabras'], 0)
        finally:
            if os.path.exists(archivo_binario):
                os.remove(archivo_binario)
    
    def test_contar_palabras_archivo_con_acentos(self):
        """Test: Contar palabras con acentos y ñ"""
        archivo_acentos = os.path.join(self.temp_dir, "acentos.txt")
        with open(archivo_acentos, 'w', encoding='utf-8') as f:
            f.write("año mañana café música")
        
        try:
            resultado = contar_palabras(archivo_acentos)
            
            self.assertIsNotNone(resultado)
            self.assertEqual(resultado['total_palabras'], 4)
            self.assertEqual(resultado['palabras_unicas'], 4)
            self.assertEqual(resultado['conteo_detallado']['año'], 1)
            self.assertEqual(resultado['conteo_detallado']['mañana'], 1)
            self.assertEqual(resultado['conteo_detallado']['café'], 1)
            self.assertEqual(resultado['conteo_detallado']['música'], 1)
        finally:
            if os.path.exists(archivo_acentos):
                os.remove(archivo_acentos)

class TestMostrarEstadisticas(unittest.TestCase):
    """Clase de tests para mostrar estadísticas"""
    
    def test_mostrar_estadisticas_resultado_none(self):
        """Test: Mostrar estadísticas con resultado None"""
        # Capturar la salida estándar
        with patch('sys.stdout', new=StringIO()) as fake_output:
            mostrar_estadisticas(None, "test.txt")
            output = fake_output.getvalue()
            
            # No debería mostrar nada
            self.assertEqual(output, "")
    
    def test_mostrar_estadisticas_resultado_valido(self):
        """Test: Mostrar estadísticas con resultado válido"""
        from collections import Counter
        
        resultado = {
            'total_palabras': 10,
            'palabras_unicas': 8,
            'conteo_detallado': Counter(['hola', 'mundo', 'hola', 'python']),
            'contenido': 'hola mundo hola python\nsegunda línea'
        }
        
        with patch('sys.stdout', new=StringIO()) as fake_output:
            mostrar_estadisticas(resultado, "test.txt")
            output = fake_output.getvalue()
            
            # Verificar que se muestren las estadísticas
            self.assertIn("ESTADÍSTICAS DEL ARCHIVO", output)
            self.assertIn("Total de palabras: 10", output)
            self.assertIn("Palabras únicas: 8", output)
            self.assertIn("TOP 10 PALABRAS MÁS FRECUENTES", output)
            self.assertIn("ESTADÍSTICAS ADICIONALES", output)

class TestMain(unittest.TestCase):
    """Clase de tests para la función main"""
    
    @patch('builtins.input')
    @patch('sys.stdout', new_callable=StringIO)
    def test_main_salir_directo(self, mock_stdout, mock_input):
        """Test: Función main sale directamente"""
        mock_input.return_value = "salir"
        
        main()
        
        output = mock_stdout.getvalue()
        self.assertIn("CONTADOR DE PALABRAS", output)
        self.assertIn("¡Hasta luego!", output)
    
    @patch('builtins.input')
    @patch('sys.stdout', new_callable=StringIO)
    def test_main_archivo_inexistente(self, mock_stdout, mock_input):
        """Test: Función main con archivo inexistente"""
        mock_input.side_effect = ["archivo_inexistente.txt", "n"]
        
        main()
        
        output = mock_stdout.getvalue()
        self.assertIn("CONTADOR DE PALABRAS", output)
        self.assertIn("no existe", output)
        self.assertIn("¡Hasta luego!", output)
    
    @patch('builtins.input')
    @patch('sys.stdout', new_callable=StringIO)
    def test_main_entrada_vacia(self, mock_stdout, mock_input):
        """Test: Función main con entrada vacía"""
        mock_input.side_effect = ["", "salir"]
        
        main()
        
        output = mock_stdout.getvalue()
        self.assertIn("CONTADOR DE PALABRAS", output)
        self.assertIn("Por favor ingresa una ruta válida", output)
        self.assertIn("¡Hasta luego!", output)

class TestCasosEspeciales(unittest.TestCase):
    """Clase de tests para casos especiales"""
    
    def test_contar_palabras_con_numeros(self):
        """Test: Contar palabras que incluyen números"""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False, encoding='utf-8') as f:
            f.write("Python 3.12 es genial, versión 2024")
            archivo_temp = f.name
        
        try:
            resultado = contar_palabras(archivo_temp)
            
            self.assertIsNotNone(resultado)
            # El programa cuenta '3.12' como una palabra y '2024' como otra
            self.assertEqual(resultado['total_palabras'], 7)
            self.assertEqual(resultado['palabras_unicas'], 7)
            self.assertEqual(resultado['conteo_detallado']['python'], 1)
            self.assertEqual(resultado['conteo_detallado']['es'], 1)
            self.assertEqual(resultado['conteo_detallado']['genial'], 1)
        finally:
            if os.path.exists(archivo_temp):
                os.remove(archivo_temp)
    
    def test_contar_palabras_con_simbolos(self):
        """Test: Contar palabras con símbolos especiales"""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False, encoding='utf-8') as f:
            f.write("C++ & Python #programming @2024")
            archivo_temp = f.name
        
        try:
            resultado = contar_palabras(archivo_temp)
            
            self.assertIsNotNone(resultado)
            # El programa cuenta 'c' (de C++), 'python', 'programming', '2024'
            self.assertEqual(resultado['total_palabras'], 4)
            self.assertEqual(resultado['palabras_unicas'], 4)
            self.assertEqual(resultado['conteo_detallado']['c'], 1)
            self.assertEqual(resultado['conteo_detallado']['python'], 1)
            self.assertEqual(resultado['conteo_detallado']['programming'], 1)
        finally:
            if os.path.exists(archivo_temp):
                os.remove(archivo_temp)

def ejecutar_tests():
    """Función para ejecutar todos los tests"""
    print("🧪 EJECUTANDO TESTS UNITARIOS DEL CONTADOR DE PALABRAS")
    print("=" * 60)
    
    # Crear suite de tests
    loader = unittest.TestLoader()
    suite = loader.discover('.', pattern='test_contador.py')
    
    # Ejecutar tests
    runner = unittest.TextTestRunner(verbosity=2)
    resultado = runner.run(suite)
    
    # Mostrar resumen
    print("\n" + "=" * 60)
    print("📊 RESUMEN DE TESTS")
    print("=" * 60)
    print(f"Tests ejecutados: {resultado.testsRun}")
    print(f"Errores: {len(resultado.errors)}")
    print(f"Fallos: {len(resultado.failures)}")
    
    if resultado.wasSuccessful():
        print("🎉 ¡Todos los tests pasaron exitosamente!")
    else:
        print("❌ Algunos tests fallaron. Revisa los errores arriba.")
    
    return resultado.wasSuccessful()

if __name__ == '__main__':
    ejecutar_tests()
