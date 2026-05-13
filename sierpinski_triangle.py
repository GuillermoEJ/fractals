"""
Generador de Triángulo de Sierpinski
Crea un archivo PNG con el famoso triángulo fractal de Sierpinski
"""

from PIL import Image, ImageDraw
import random

class SierpinskiTriangle:
    def __init__(self, width=1000, height=1000, filepath="images/sierpinski_triangle.png"):
        """Inicializa el generador del triángulo de Sierpinski"""
        self.width = width
        self.height = height
        self.filepath = filepath
        self.image = Image.new('RGB', (width, height), 'black')
        self.draw = ImageDraw.Draw(self.image)
    
    def generate_recursive(self, x1, y1, x2, y2, x3, y3, depth=8):
        """
        Genera el triángulo de Sierpinski de forma recursiva.
        
        Args:
            x1, y1, x2, y2, x3, y3: Coordenadas de los 3 vértices
            depth: Profundidad de recursión
        """
        
        if depth == 0:
            # Dibujar triángulo lleno
            self.draw.polygon([(x1, y1), (x2, y2), (x3, y3)], fill='lime', outline='lime')
        else:
            # Calcular puntos medios
            mid12_x, mid12_y = (x1 + x2) / 2, (y1 + y2) / 2
            mid23_x, mid23_y = (x2 + x3) / 2, (y2 + y3) / 2
            mid31_x, mid31_y = (x3 + x1) / 2, (y3 + y1) / 2
            
            # Recursivamente generar 3 triángulos más pequeños
            self.generate_recursive(x1, y1, mid12_x, mid12_y, mid31_x, mid31_y, depth - 1)
            self.generate_recursive(mid12_x, mid12_y, x2, y2, mid23_x, mid23_y, depth - 1)
            self.generate_recursive(mid31_x, mid31_y, mid23_x, mid23_y, x3, y3, depth - 1)
    
    def generate(self, depth=8):
        """
        Genera el triángulo de Sierpinski.
        
        Args:
            depth: Profundidad del fractal (6-8 recomendado)
        """
        # Vértices del triángulo principal
        x1, y1 = self.width // 2, 50  # Arriba
        x2, y2 = 50, self.height - 50  # Abajo izquierda
        x3, y3 = self.width - 50, self.height - 50  # Abajo derecha
        
        self.generate_recursive(x1, y1, x2, y2, x3, y3, depth)
    
    def save(self):
        """Guarda la imagen como archivo PNG"""
        self.image.save(self.filepath)
        print(f"[OK] Triángulo de Sierpinski guardado como: {self.filepath}")


def main():
    print("Generando Triángulo de Sierpinski...")
    sierpinski = SierpinskiTriangle(width=1000, height=1000, filepath="images/sierpinski_triangle.png")
    sierpinski.generate(depth=8)
    sierpinski.save()


if __name__ == "__main__":
    main()
