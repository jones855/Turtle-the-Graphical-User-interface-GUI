import random
import turtle as t

t.colormode(255)
colour = [(229, 228, 227), (226, 224, 225), (198, 175, 119), (125, 36, 23), (187, 157, 50), (170, 104, 56), (5, 56, 83),
          (201, 216, 205), (109, 67, 85), (39, 35, 34), (223, 224, 227), (84, 141, 61), (20, 122, 175), (111, 161, 176),
          (75, 38, 48), (8, 67, 47), (65, 154, 134), (132, 41, 43), (184, 98, 81), (183, 180, 181), (210, 200, 108),
          (178, 201, 186), (150, 180, 170), (90, 143, 158), (28, 81, 59), (193, 190, 192), (17, 78, 98),
          (215, 184, 172), (190, 190, 195), (78, 72, 31)]

tomi= t.Turtle()
tomi.penup()
tomi.hideturtle()
tomi.setheading(225)
tomi.forward(250)
tomi.setheading(0)

num_n=101

tomi.speed("fastest")

for dot_count in range(1, num_n):
   tomi.dot(20, random.choice(colour))
   tomi.forward(50)

   if dot_count % 10 == 0:
      tomi.setheading(90)
      tomi.forward(50)
      tomi.setheading(180)
      tomi.forward(500)
      tomi.setheading(0)

screen = t.Screen()
screen.exitonclick()