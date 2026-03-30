import turtle

def draw_flower(x, y, petals, color):
    t = turtle.Turtle()
    t.speed(0.5)
    t.penup()
    t.goto(x, y)
    t.pendown()
    
    for _ in range(petals):
        t.color(color)
        t.circle(70)
        t.right(360 / petals)
    
    # Draw center
    t.color('yellow')
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.dot(15)

turtle.Screen()
draw_flower(0, 0, 11, 'red')
turtle.done()