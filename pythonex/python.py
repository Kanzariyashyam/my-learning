import turtle
import time

# screen setup
screen = turtle.Screen()
screen.setup(900, 600)
screen.bgcolor("white")

pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)
pen.pensize(3)

# -------------------------
# single person draw
# -------------------------
def draw_single_person(x, y, color, name, arm_style, leg_style, dead):
    pen.penup()
    pen.goto(x, y)
    pen.setheading(0)
    pen.color(color)

    # body
    if dead:
        pen.goto(x - 30, y - 40)
        pen.pendown()
        pen.forward(60)
        pen.penup()

        pen.goto(x + 40, y - 30)
        pen.pendown()
        pen.circle(15)
        pen.penup()

        pen.goto(x - 10, y - 90)
        pen.write(name, align="center", font=("Arial", 14, "bold"))
        return

    pen.pendown()
    pen.goto(x, y + 60)

    # head
    pen.penup()
    pen.goto(x, y + 60)
    pen.pendown()
    pen.circle(15)

    # arms
    pen.penup()
    pen.goto(x, y + 40)
    pen.pendown()
    if arm_style == "tired":
        pen.goto(x - 20, y + 20)
        pen.penup()
        pen.goto(x, y + 40)
        pen.pendown()
        pen.goto(x + 20, y + 20)
    elif arm_style == "up":
        pen.goto(x - 20, y + 65)
        pen.penup()
        pen.goto(x, y + 40)
        pen.pendown()
        pen.goto(x + 20, y + 65)

    # legs
    pen.penup()
    pen.goto(x, y)
    pen.pendown()
    if leg_style == "walk1":
        pen.goto(x - 15, y - 25)
        pen.penup()
        pen.goto(x, y)
        pen.pendown()
        pen.goto(x + 20, y - 10)
    else:
        pen.goto(x - 20, y - 10)
        pen.penup()
        pen.goto(x, y)
        pen.pendown()
        pen.goto(x + 15, y - 25)

    # name
    pen.penup()
    pen.goto(x, y - 55)
    pen.write(name, align="center", font=("Arial", 14, "bold"))


# -------------------------
# draw both persons
# -------------------------
def draw_person(x, y, color, name, arm_style, leg_style, dead):
    pen.clear()

    # ground
    pen.penup()
    pen.goto(-450, -120)
    pen.pendown()
    pen.color("black")
    pen.forward(900)

    # Python
    draw_single_person(-180 + x[0], -50 + y[0], color[0], name[0],
                       arm_style[0], leg_style[0], dead[0])

    # Java
    draw_single_person(180 + x[1], -50 + y[1], color[1], name[1],
                       arm_style[1], leg_style[1], dead[1])


# -------------------------
# animation start
# -------------------------

python_x = 0
java_y = 0

# Python tired walking
for i in range(8):
    python_x += 10
    style = "walk1" if i % 2 == 0 else "walk2"

    draw_person(
        x=[python_x, 0],
        y=[0, 0],
        color=["blue", "red"],
        name=["Python", "Java"],
        arm_style=["tired", "normal"],
        leg_style=[style, "walk1"],
        dead=[False, False]
    )
    time.sleep(0.3)

# Java jump up
for i in range(10):
    java_y += 15

    draw_person(
        x=[python_x, 0],
        y=[0, java_y],
        color=["blue", "red"],
        name=["Python", "Java"],
        arm_style=["tired", "up"],
        leg_style=["walk1", "walk1"],
        dead=[False, False]
    )
    time.sleep(0.15)

# Java fall down
for i in range(14):
    java_y -= 18

    draw_person(
        x=[python_x, 0],
        y=[0, java_y],
        color=["blue", "red"],
        name=["Python", "Java"],
        arm_style=["tired", "up"],
        leg_style=["walk2", "walk1"],
        dead=[False, False]
    )
    time.sleep(0.12)

# Java dead
draw_person(
    x=[python_x, 0],
    y=[0, 0],
    color=["blue", "red"],
    name=["Python", "Java"],
    arm_style=["tired", "normal"],
    leg_style=["walk1", "walk1"],
    dead=[False, True]
)

turtle.done()