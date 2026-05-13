"""
Generador de Banner Fractal para LinkedIn
Crea un banner 1584x396 con un árbol fractal centrado
"""

from PIL import Image, ImageDraw
import math

class LinkedInBanner:
    def __init__(self, width=1000, height=1000, filepath="images/linkedin_banner.png"):
        """Inicializa el generador del banner fractal"""
        self.width = width
        self.height = height
        self.filepath = filepath
        self.image = Image.new('RGB', (width, height), 'black')
        self.draw = ImageDraw.Draw(self.image)
    
    def draw_tree_branch(self, x1, y1, angle, length, depth, thickness=2):
        """
        Dibuja una rama del árbol de forma recursiva.
        
        Args:
            x1, y1: Posición inicial de la rama
            angle: Ángulo en radianes
            length: Longitud de la rama
            depth: Profundidad de recursión
            thickness: Grosor de la rama
        """
        
        if depth == 0 or length < 1:
            return
        
        # Calcular punto final de la rama
        x2 = x1 + length * math.cos(angle)
        y2 = y1 - length * math.sin(angle)  # Restar porque Y crece hacia abajo
        
        # Grosor según profundidad
        current_thickness = max(1, thickness - (11 - depth) // 2)
        
        # Color verde con degradado
        green_intensity = int(100 + (depth * 15))
        green_intensity = min(255, green_intensity)
        color = (0, green_intensity, 0)  # RGB: verde
        
        # Dibujar la rama
        self.draw.line([(x1, y1), (x2, y2)], fill=color, width=current_thickness)
        
        # Ángulos para las ramas secundarias (abierto para ver la copa en detalle)
        angle_offset = math.radians(22)  # Aumentado a 22 grados para abrirse más
        
        # Rama derecha (rotación positiva)
        self.draw_tree_branch(x2, y2, angle - angle_offset, length * 0.72, depth - 1, current_thickness)
        
        # Rama izquierda (rotación negativa)
        self.draw_tree_branch(x2, y2, angle + angle_offset, length * 0.72, depth - 1, current_thickness)
    
    def generate(self):
        """Genera el árbol fractal centrado en el banner"""
        
        # Centro horizontal, base en la parte inferior para ver árbol completo
        center_x = self.width // 2  # Centro
        base_y = self.height - 50  # Base inferior con margen
        
        # Orientar hacia arriba (90 grados)
        initial_angle = math.radians(90)
        initial_length = 200  # Árbol grande
        initial_depth = 14  # Profundidad para detalles
        
        # Dibujar el árbol fractal
        self.draw_tree_branch(center_x, base_y, initial_angle, initial_length, initial_depth)
    
    def save(self):
        """Guarda la imagen como archivo PNG"""
        self.image.save(self.filepath)
        print(f"[OK] Banner de LinkedIn guardado como: {self.filepath}")
        print(f"  Dimensiones: {self.width}x{self.height} píxeles")


def main():
    print("Generando Banner Fractal para LinkedIn...")
    banner = LinkedInBanner(width=1000, height=1000, filepath="images/linkedin_banner.png")
    banner.generate()
    banner.save()


if __name__ == "__main__":
    main()
