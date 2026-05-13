"""
Generador de Copo de Nieve de Koch
Crea un archivo PNG con el famoso copo de nieve fractal de Koch
"""

from PIL import Image, ImageDraw
import math

class KochSnowflake:
    def __init__(self, width=1000, height=1000, filepath="images/koch_snowflake.png"):
        """Inicializa el generador del copo de nieve de Koch"""
        self.width = width
        self.height = height
        self.filepath = filepath
        self.image = Image.new('RGB', (width, height), 'black')
        self.draw = ImageDraw.Draw(self.image)
    
    def draw_koch_line(self, x1, y1, x2, y2, depth):
        """
        Dibuja una línea de Koch de forma recursiva.
        
        Args:
            x1, y1, x2, y2: Puntos inicial y final
            depth: Profundidad de recursión
        """
        
        if depth == 0:
            # Caso base: dibujar línea recta
            self.draw.line([(x1, y1), (x2, y2)], fill='lime', width=2)
        else:
            # Dividir la línea en 3 segmentos
            dx = x2 - x1
            dy = y2 - y1
            
            # Primeros puntos de corte
            x_1_3 = x1 + dx / 3
            y_1_3 = y1 + dy / 3
            
            x_2_3 = x1 + 2 * dx / 3
            y_2_3 = y1 + 2 * dy / 3
            
            # Punto del pico (rotado 60 grados)
            angle = math.atan2(dy, dx) + math.pi / 3
            length = math.sqrt(dx*dx + dy*dy) / 3
            
            x_peak = x_1_3 + length * math.cos(angle)
            y_peak = y_1_3 + length * math.sin(angle)
            
            # Recursivamente dibujar 4 segmentos
            self.draw_koch_line(x1, y1, x_1_3, y_1_3, depth - 1)
            self.draw_koch_line(x_1_3, y_1_3, x_peak, y_peak, depth - 1)
            self.draw_koch_line(x_peak, y_peak, x_2_3, y_2_3, depth - 1)
            self.draw_koch_line(x_2_3, y_2_3, x2, y2, depth - 1)
    
    def generate(self, depth=4):
        """
        Genera el copo de nieve de Koch.
        
        Args:
            depth: Profundidad del fractal (3-5 recomendado)
        """
        # Centro y radio del triángulo equilátero
        center_x = self.width // 2
        center_y = self.height // 2
        radius = min(self.width, self.height) // 2.5
        
        # Vértices del triángulo equilátero
        vertices = []
        for i in range(3):
            angle = i * 2 * math.pi / 3 + math.pi / 2
            x = center_x + radius * math.cos(angle)
            y = center_y + radius * math.sin(angle)
            vertices.append((x, y))
        
        # Dibujar 3 lados del copo
        for i in range(3):
            x1, y1 = vertices[i]
            x2, y2 = vertices[(i + 1) % 3]
            self.draw_koch_line(x1, y1, x2, y2, depth)
    
    def save(self):
        """Guarda la imagen como archivo PNG"""
        self.image.save(self.filepath)
        print(f"[OK] Copo de Nieve de Koch guardado como: {self.filepath}")


def main():
    print("Generando Copo de Nieve de Koch...")
    koch = KochSnowflake(width=1000, height=1000, filepath="images/koch_snowflake.png")
    koch.generate(depth=4)
    koch.save()


if __name__ == "__main__":
    main()
