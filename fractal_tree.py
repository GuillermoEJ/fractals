import turtle
from math import cos, sin, radians

def draw_tree(branch_length, angle, depth, turtle_obj):
    """
    Dibuja un árbol fractal de forma recursiva.
    
    Args:
        branch_length: Longitud de la rama actual
        angle: Ángulo de rotación en grados
        depth: Profundidad de recursión (número de divisiones)
        turtle_obj: Objeto turtle para dibujar
    """
    
    if depth == 0:
        return
    
    # Dibujar la rama
    turtle_obj.forward(branch_length)
    
    # Guardar la posición y orientación actual
    turtle_obj.penup()
    saved_x = turtle_obj.xcor()
    saved_y = turtle_obj.ycor()
    saved_heading = turtle_obj.heading()
    turtle_obj.pendown()
    
    # Rama derecha (rotación positiva)
    turtle_obj.right(angle)
    draw_tree(branch_length * 0.7, angle, depth - 1, turtle_obj)
    
    # Volver a la posición guardada
    turtle_obj.penup()
    turtle_obj.setposition(saved_x, saved_y)
    turtle_obj.setheading(saved_heading)
    turtle_obj.pendown()
    
    # Rama izquierda (rotación negativa)
    turtle_obj.left(angle)
    draw_tree(branch_length * 0.7, angle, depth - 1, turtle_obj)
    
    # Volver a la posición guardada
    turtle_obj.penup()
    turtle_obj.setposition(saved_x, saved_y)
    turtle_obj.setheading(saved_heading)
    turtle_obj.pendown()


def main():
    # Configurar la ventana
    screen = turtle.Screen()
    screen.setup(width=1200, height=800)
    screen.bgcolor("black")
    
    # Configurar la tortuga
    t = turtle.Turtle()
    t.speed(2000)  # Velocidad máxima
    t.pensize(2)
    t.color("green")
    
    # Posición inicial (base del árbol)
    t.penup()
    t.goto(0, -300)
    t.pendown()
    
    # Orientar hacia arriba
    t.setheading(90)
    
    # Dibujar el árbol fractal
    # Parámetros: longitud_rama=100, ángulo=25°, profundidad=10
    draw_tree(100, 25, 10, t)
    
    # Ocultar la tortuga
    t.hideturtle()
    
    # Guardar como PNG
    ts = screen.getscreen().getcanvas()
    ts.postscript(file="fractal_tree.eps")
    
    # Alternativa: usar PIL para convertir y guardar como PNG
    try:
        from PIL import Image
        import subprocess
        
        # Convertir EPS a PNG usando ImageMagick (si está disponible)
        img = Image.open("fractal_tree.eps")
        img.save("fractal_tree.png")
        print("Árbol fractal guardado como 'fractal_tree.png'")
    except:
        # Si PIL no está disponible, usar métodos alternativos
        print("Para guardar como PNG, instala Pillow: pip install Pillow")
        print("EPS guardado como 'fractal_tree.eps'")
    
    # Mostrar la ventana
    screen.mainloop()


if __name__ == "__main__":
    main()
