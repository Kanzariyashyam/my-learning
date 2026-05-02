import turtle

t = turtle.Turtle()
t.speed(3)

# FACE
t.penup()
t.goto(0, -100)
t.pendown()
t.circle(100)

# LEFT EYE
t.penup()
t.goto(-35, 40)
t.pendown()
t.begin_fill()
t.circle(10)
t.end_fill()

# RIGHT EYE
t.penup()
t.goto(35, 40)
t.pendown()
t.begin_fill()
t.circle(10)
t.end_fill()

# SMILE
t.penup()
t.goto(-40, -20)
t.setheading(-60)
t.pendown()
t.circle(50, 120)

# HEART
t.penup()
t.goto(0, -150)
t.color("red")
t.pendown()
t.begin_fill()
t.left(140)
t.forward(40)
t.circle(-20, 200)
t.left(120)
t.circle(-20, 200)
t.forward(40)
t.end_fill()

# TEXT
t.penup()
t.goto(-80, -220)
t.color("black")
t.write("Sweet Heart", font=("Arial", 20, "bold"))

t.hideturtle()
turtle.done()