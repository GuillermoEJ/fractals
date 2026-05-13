"""
Generador de Espiral de Fibonacci
Crea un archivo PNG con la espiral de Fibonacci (también llamada espiral dorada)
"""

from PIL import Image, ImageDraw
import math

class FibonacciSpiral:
    def __init__(self, width=1000, height=1000, filepath="images/fibonacci_spiral.png"):
        """Inicializa el generador de la espiral de Fibonacci"""
        self.width = width
        self.height = height
        self.filepath = filepath
        self.image = Image.new('RGB', (width, height), 'black')
        self.draw = ImageDraw.Draw(self.image)
    
    def generate_fibonacci(self, n):
        """
        Genera los números de Fibonacci.
        
        Args:
            n: Número de términos de Fibonacci a generar
        
        Returns:
            Lista con los primeros n números de Fibonacci
        """
        fib = [1, 1]
        for i in range(2, n):
            fib.append(fib[-1] + fib[-2])
        return fib
    
    def generate(self, num_squares=10):
        """
        Genera la espiral de Fibonacci.
        
        Args:
            num_squares: Número de cuadrados de Fibonacci a dibujar
        """
        # Generar números de Fibonacci
        fib = self.generate_fibonacci(num_squares + 2)
        
        # Escala para que quepa en la imagen
        scale = min(self.width, self.height) / (fib[-1] * 1.5)
        
        # Centro de la espiral
        center_x = self.width // 2
        center_y = self.height // 2
        
        # Verde en diferentes tonalidades
        colors = []
        for i in range(num_squares):
            # Gradiente de verde
            green = int(100 + (i * 150 // num_squares))
            colors.append((0, green, 0))
        for i in range(min(num_squares, len(fib) - 1)):
            size = fib[i] * scale
            
            # Posición según patrón de Fibonacci
            if i == 0:
                x_offset, y_offset = 0, 0
            elif i == 1:
                x_offset, y_offset = size, 0
            elif i == 2:
                x_offset, y_offset = 0, -size
            elif i == 3:
                x_offset, y_offset = -size, 0
            elif i == 4:
                x_offset, y_offset = 0, size
            elif i == 5:
                x_offset, y_offset = size, 0
            else:
                # Patrón alterno aproximado
                x_offset = (size if i % 2 == 0 else -size)
                y_offset = (-size if i % 2 == 0 else size)
            
            x_start = center_x - size / 2 + x_offset
            y_start = center_y - size / 2 + y_offset
            x_end = x_start + size
            y_end = y_start + size
            
            # Dibujar cuadrado
            color = colors[i % len(colors)]
            self.draw.rectangle([x_start, y_start, x_end, y_end], outline=color, width=2)
            
            # Dibujar arco de la espiral
            self.draw_arc(x_start, y_start, size, i, color)
    
    def draw_arc(self, x, y, size, index, color):
        """Dibuja un arco de la espiral de Fibonacci"""
        # Arco aproximado con líneas
        radius = size / 2
        center_x = x + radius
        center_y = y + radius
        
        # Ángulo de inicio según índice
        start_angle = index * math.pi / 2
        end_angle = start_angle + math.pi / 2
        
        # Dibujar arco como polilínea
        steps = 20
        points = []
        for step in range(steps + 1):
            angle = start_angle + (end_angle - start_angle) * step / steps
            px = center_x + radius * math.cos(angle)
            py = center_y + radius * math.sin(angle)
            points.append((px, py))
        
        for i in range(len(points) - 1):
            self.draw.line([points[i], points[i+1]], fill=color, width=2)
    
    def save(self):
        """Guarda la imagen como archivo PNG"""
        self.image.save(self.filepath)
        print(f"[OK] Espiral de Fibonacci guardada como: {self.filepath}")


def main():
    print("Generando Espiral de Fibonacci...")
    fibonacci = FibonacciSpiral(width=1000, height=1000, filepath="images/fibonacci_spiral.png")
    fibonacci.generate(num_squares=10)
    fibonacci.save()


if __name__ == "__main__":
    main()
