"""
Ejecuta todos los generadores de fractales
"""

import subprocess
import sys
import os
import shutil

def clean_images():
    """Limpia la carpeta de imágenes"""
    images_dir = "images"
    if os.path.exists(images_dir):
        shutil.rmtree(images_dir)
        print(f"[LIMPIAR] Carpeta '{images_dir}' eliminada")
    os.makedirs(images_dir)
    print(f"[CREAR] Carpeta '{images_dir}' creada\n")

def run_all():
    """Ejecuta todos los scripts generadores de fractales"""
    
    # Limpiar images al inicio
    clean_images()
    
    fractal_scripts = [
        ("fractal_tree_pil.py", "Arbol Fractal"),
        ("sierpinski_triangle.py", "Triangulo de Sierpinski"),
        ("koch_snowflake.py", "Copo de Nieve de Koch"),
        ("mandelbrot_set.py", "Conjunto de Mandelbrot"),
        ("julia_set.py", "Conjunto de Julia"),
        ("fibonacci_spiral.py", "Espiral de Fibonacci"),
        ("newton_fractal.py", "Newton Fractal (z^n*sin(z) - 1)"),
        ("linkedin_banner.py", "Banner Fractal LinkedIn (1000x1000)"),
    ]
    
    print("=" * 60)
    print("GENERADOR DE FRACTALES - Ejecutar todos".center(60))
    print("=" * 60)
    print()
    
    for script, description in fractal_scripts:
        print(f"Ejecutando {description}...")
        print(f"  Comando: python {script}")
        
        try:
            result = subprocess.run([sys.executable, script], 
                                    capture_output=True, 
                                    text=True, 
                                    timeout=300)
            
            if result.returncode == 0:
                print(f"  ✓ Éxito")
                if result.stdout:
                    print(f"  {result.stdout.strip()}")
            else:
                print(f"  ✗ Error")
                if result.stderr:
                    print(f"  {result.stderr.strip()}")
        except subprocess.TimeoutExpired:
            print(f"  ✗ Timeout (tardó demasiado)")
        except Exception as e:
            print(f"  ✗ Excepción: {e}")
        
        print()
    
    print("=" * 60)
    print("¡Todos los fractales han sido generados!".center(60))
    print("=" * 60)


if __name__ == "__main__":
    run_all()
