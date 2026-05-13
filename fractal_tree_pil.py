"""
Generador de Árbol Fractal
Crea un archivo PNG con un típico árbol fractal enseñado en Ciencias de la Computación
"""

from PIL import Image, ImageDraw
import math

class FractalTree:
    def __init__(self, width=1200, height=800, filepath="images/fractal_tree.png"):
        """Inicializa el generador de árbol fractal"""
        self.width = width
        self.height = height
        self.filepath = filepath
        # Crear imagen con fondo negro
        self.image = Image.new('RGB', (width, height), 'black')
        self.draw = ImageDraw.Draw(self.image)
    
    def draw_branch(self, x1, y1, angle, length, depth):
        """
        Dibuja una rama del árbol de forma recursiva.
        
        Args:
            x1, y1: Posición inicial de la rama
            angle: Ángulo en radianes
            length: Longitud de la rama
            depth: Profundidad de recursión
        """
        
        if depth == 0 or length < 1:
            return
        
        # Calcular punto final de la rama
        x2 = x1 + length * math.cos(angle)
        y2 = y1 - length * math.sin(angle)  # Restar porque Y crece hacia abajo
        
        # Determinar color y grosor según profundidad
        # Ramas más profundas son más delgadas
        thickness = max(1, depth // 2)
        
        # Verde oscuro a verde claro según profundidad
        green_intensity = int(80 + (depth * 15))
        green_intensity = min(255, green_intensity)
        color = (0, green_intensity, 0)  # RGB: verde
        
        # Dibujar la rama
        self.draw.line([(x1, y1), (x2, y2)], fill=color, width=thickness)
        
        # Ángulos para las ramas secundarias
        angle_offset = math.radians(25)  # 25 grados
        
        # Rama derecha
        self.draw_branch(x2, y2, angle - angle_offset, length * 0.7, depth - 1)
        
        # Rama izquierda
        self.draw_branch(x2, y2, angle + angle_offset, length * 0.7, depth - 1)
    
    def generate(self, start_x=None, start_y=None, depth=10):
        """
        Genera el árbol fractal.
        
        Args:
            start_x: Posición X inicial (default: centro)
            start_y: Posición Y inicial (default: abajo)
            depth: Profundidad del árbol (más profundidad = más ramas)
        """
        
        if start_x is None:
            start_x = self.width // 2
        if start_y is None:
            start_y = self.height - 100
        
        # Comenzar desde la base, ángulo hacia arriba (90 grados)
        initial_angle = math.radians(90)
        initial_length = 80
        
        self.draw_branch(start_x, start_y, initial_angle, initial_length, depth)
    
    def save(self):
        """Guarda la imagen como archivo PNG"""
        self.image.save(self.filepath)
        print(f"[OK] Árbol fractal guardado como: {self.filepath}")
        print(f"  Tamaño: {self.width}x{self.height} píxeles")


def main():
    # Crear generador
    tree = FractalTree(width=1200, height=800, filepath="images/fractal_tree.png")
    
    # Generar árbol fractal con profundidad 10
    tree.generate(depth=10)
    
    # Guardar como PNG
    tree.save()


if __name__ == "__main__":
    main()
