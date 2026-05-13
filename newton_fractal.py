"""
Generador de Newton Fractal
p(z) = z^n * sin(z) - 1
Método de Newton: z_{n+1} = z_n - p(z_n) / p'(z_n)
"""

from PIL import Image
import cmath
import math

class NewtonFractal:
    def __init__(self, width=1200, height=1200, filepath="images/newton_fractal.png", n=3):
        """Inicializa el generador del Newton fractal"""
        self.width = width
        self.height = height
        self.filepath = filepath
        self.n = n  # Grado: z^n * sin(z) - 1
        self.image = Image.new('RGB', (width, height), 'black')
    
    def p(self, z):
        """
        Función: p(z) = z^n * sin(z) - 1
        """
        try:
            z_power = z ** self.n
            sin_z = cmath.sin(z)
            result = z_power * sin_z - 1
            
            # Si el valor se hace demasiado grande, retornar valor grande
            if abs(result) > 1e10:
                return complex(1e10, 1e10)
            
            return result
        except (OverflowError, ValueError):
            return complex(1e10, 1e10)
    
    def p_prime(self, z):
        """
        Derivada: p'(z) = n*z^(n-1)*sin(z) + z^n*cos(z)
        Regla del producto: d/dz[z^n * sin(z)] = n*z^(n-1)*sin(z) + z^n*cos(z)
        """
        try:
            z_power_n_minus_1 = z ** (self.n - 1)
            z_power_n = z ** self.n
            sin_z = cmath.sin(z)
            cos_z = cmath.cos(z)
            
            term1 = self.n * z_power_n_minus_1 * sin_z
            term2 = z_power_n * cos_z
            result = term1 + term2
            
            # Si el valor se hace demasiado grande
            if abs(result) > 1e10:
                return complex(1e10, 1e10)
            
            return result
        except (OverflowError, ValueError):
            return complex(1e10, 1e10)
    
    def newton_iteration(self, z, max_iter=100):
        """
        Aplica el método de Newton y retorna:
        - número de iteraciones
        - valor final de z
        """
        for iteration in range(max_iter):
            p_z = self.p(z)
            
            # Si está muy cerca de una raíz, converge
            if abs(p_z) < 1e-8:
                return iteration
            
            p_prime_z = self.p_prime(z)
            
            # Evitar división por cero
            if abs(p_prime_z) < 1e-10:
                return max_iter
            
            # Newton's method: z = z - p(z)/p'(z)
            z = z - p_z / p_prime_z
        
        return max_iter
    
    def color_from_iterations(self, iterations, max_iter):
        """Convierte número de iteraciones a color con gradientes invertidos"""
        # Si converge rápido, colores oscuros (fondo tipo negro)
        if iterations < max_iter * 0.2:
            return (0, 0, 0)  # Negro para puntos que convergen rápido
        
        # Para puntos que no convergen rápido, gradiente bonito
        ratio = (iterations - max_iter * 0.2) / (max_iter * 0.8)
        ratio = min(1.0, max(0.0, ratio))  # Limitar a [0, 1]
        
        # Gradiente púrpura -> cian -> amarillo -> rojo caliente (invertido)
        if ratio < 0.33:
            # Púrpura a Cian
            t = ratio / 0.33
            r = int(128 * (1 - t))
            g = int(100 + 155 * t)
            b = 255
        elif ratio < 0.66:
            # Cian a Amarillo
            t = (ratio - 0.33) / 0.33
            r = int(255 * t)
            g = 255
            b = int(255 * (1 - t))
        else:
            # Amarillo a Naranja/Rojo
            t = (ratio - 0.66) / 0.34
            r = 255
            g = int(255 * (1 - t * 0.7))
            b = 0
        
        return (min(255, r), min(255, g), min(255, b))
    
    def generate(self, xmin=-2.5, xmax=2.5, ymin=-2.5, ymax=2.5, max_iterations=100):
        """
        Genera el Newton fractal.
        
        Args:
            xmin, xmax, ymin, ymax: Límites del plano complejo
            max_iterations: Máximo número de iteraciones
        """
        pixels = self.image.load()
        
        for py in range(self.height):
            for px in range(self.width):
                # Mapear coordenadas de píxel a plano complejo
                x = xmin + (xmax - xmin) * px / self.width
                y = ymin + (ymax - ymin) * py / self.height
                
                # Comenzar en el punto del píxel
                z = complex(x, y)
                
                # Aplicar método de Newton
                iterations = self.newton_iteration(z, max_iterations)
                color = self.color_from_iterations(iterations, max_iterations)
                
                pixels[px, py] = color
            
            # Mostrar progreso
            if (py + 1) % 100 == 0:
                print(f"  Procesando: {py + 1}/{self.height} filas")
    
    def save(self):
        """Guarda la imagen como archivo PNG"""
        self.image.save(self.filepath)
        print(f"[OK] Newton fractal guardado como: {self.filepath}")
        print(f"  Función: p(z) = z^{self.n} * sin(z) - 1")
        print(f"  Dimensiones: {self.width}x{self.height} píxeles")


def main():
    # Probar con n=3
    print("Generando Newton Fractal: p(z) = z^3 * sin(z) - 1...")
    newton = NewtonFractal(width=1200, height=1200, filepath="images/newton_fractal.png", n=3)
    newton.generate(xmin=-2.5, xmax=2.5, ymin=-2.5, ymax=2.5, max_iterations=100)
    newton.save()


if __name__ == "__main__":
    main()
