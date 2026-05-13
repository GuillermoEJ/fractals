"""
Generador de Conjunto de Mandelbrot
Crea un archivo PNG con la visualización del conjunto de Mandelbrot
"""

from PIL import Image
import math

class MandelbrotSet:
    def __init__(self, width=1600, height=1200, filepath="images/mandelbrot_set.png"):
        """Inicializa el generador del conjunto de Mandelbrot"""
        self.width = width
        self.height = height
        self.filepath = filepath
        self.image = Image.new('RGB', (width, height), 'black')
    
    def mandelbrot(self, c, max_iter=100):
        """
        Calcula el número de iteraciones para un punto complejo.
        
        Args:
            c: Número complejo (parte real + parte imaginaria*j)
            max_iter: Máximo número de iteraciones
        
        Returns:
            Número de iteraciones antes de diverger
        """
        z = 0
        for n in range(max_iter):
            if abs(z) > 2:
                return n
            z = z*z + c
        return max_iter
    
    def color_from_iterations(self, iterations, max_iter):
        """Convierte número de iteraciones a color (gradiente verde)"""
        if iterations == max_iter:
            return (0, 0, 0)  # Negro para puntos en el conjunto
        
        # Gradiente verde: oscuro -> claro
        ratio = iterations / max_iter
        green = int(50 + 200 * ratio)
        return (0, green, 0)  # Verde
    
    def generate(self, xmin=-2.5, xmax=1.0, ymin=-1.25, ymax=1.25, max_iterations=100):
        """
        Genera el conjunto de Mandelbrot.
        
        Args:
            xmin, xmax, ymin, ymax: Límites del área a visualizar
            max_iterations: Máximo número de iteraciones
        """
        pixels = self.image.load()
        
        for py in range(self.height):
            for px in range(self.width):
                # Mapear coordenadas de píxel a plano complejo
                x = xmin + (xmax - xmin) * px / self.width
                y = ymin + (ymax - ymin) * py / self.height
                
                c = complex(x, y)
                iterations = self.mandelbrot(c, max_iterations)
                color = self.color_from_iterations(iterations, max_iterations)
                
                pixels[px, py] = color
            
            # Mostrar progreso cada fila
            if (py + 1) % 100 == 0:
                print(f"  Procesando: {py + 1}/{self.height} filas")
    
    def save(self):
        """Guarda la imagen como archivo PNG"""
        self.image.save(self.filepath)
        print(f"[OK] Conjunto de Mandelbrot guardado como: {self.filepath}")


def main():
    print("Generando Conjunto de Mandelbrot...")
    mandelbrot = MandelbrotSet(width=1600, height=1200, filepath="images/mandelbrot_set.png")
    mandelbrot.generate(max_iterations=100)
    mandelbrot.save()


if __name__ == "__main__":
    main()
