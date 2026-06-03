import turtle # imports the turtle library 
import random # imports the random library
#

#-------------------------------------------
# ---  background setup -------------------
#-------------------------------------------
w = turtle.Screen()   # command to 
w.bgcolor("#000000")  # sets the background colour to black 
w.setup(width=800, height=600)  #sets the size of the turtle window 

#-------------------------------------------
# ---  turtle configuration ----------------
#-------------------------------------------
t = turtle.Turtle() # makes the letter t the function 
t.color("black") # sets the colour of the turtle/pen to black
t.speed(0)  #speeds up drawing 
t.penup() # makes the turtle/pen get lifted from the "paper" so nothing gets drawn whilst its moving 
t.hideturtle()  # hides the turtle for faster drawing
#-------------------------------------------
# P.S. I HAVE TRIED TO SPEED IT UP AS FAST AS I CAN
#-------------------------------------------

#-------------------------------------------
# --- function to draw letter N ------------
#-------------------------------------------
def initial_N(t): # def stands for fucntion in python and is used to repeat given code when called for in future inside the code. You name it with a recognisable variable name so you dont get confused when calling it later of what it does 
    t.setheading(0) #points the turtle/pen upward as its 0 degrees 
    t.color("#00FF00") # Uses the Hex combo for colours giving me more colours than standard 
    t.pendown() # puts the pen on "paper" and starts drawing 
    t.speed(10)
    t.pensize(5) # adjusts the thickness of the pen 
    t.begin_fill() # starts filling the same with the colour of the pen as no other colour is specified 
    # ---Left side of N ---------------------
    t.left(90) # turns the pen/turtle to the given side in one spot. 
    t.forward(200) # moves the turtle/pen forwards how ever many pixels are in the bracket
    t.circle(25, 90) # draws a circle with the gradient of first integer and draws a quarter of a circle as its 90 degrees of a circle 
    t.right(90)
    t.forward(10)
    t.right(90)
    t.forward(80)
    # ----Middle diagonal line -------------
    t.right(60)
    t.forward(200)
    t.left(150)
    t.forward(140)
    t.circle(25, 90)
    # ---Right side of N --------------------
    t.right(90)
    t.forward(10)
    t.right(90)
    t.forward(80)
    t.right(90)
    t.forward(10)
    t.right(90)
    t.circle(25, 90)
    t.forward(200)
    t.circle(25, 90)
    t.right(90)
    t.forward(10)
    t.right(90)
    t.forward(50)
    t.right(60)
    t.forward(250)
    t.left(150)
    t.forward(180)
    t.circle(25, 90)
    t.right(90)
    t.forward(10)
    t.right(90)
    t.forward(85)
    t.right(90)
    t.forward(10)
    t.right(90)
    t.circle(25, 90)
    t.end_fill()
    t.penup()
#-------------------------------------------

#-------------------------------------------
# ---  function to draw snake eyes ---------
#-------------------------------------------
def snake_eyes(t):
    t.fillcolor("#FFFFFF") # this is the command to colour the shape being drawn in a given colour which is inside the brackets 
    t.pencolor("#000000")
    t.pendown()
    t.begin_fill()
    t.circle(15)
    t.end_fill()
    t.penup()
#-------------------------------------------

#-------------------------------------------
# ---  function to draw 1 ------------------
#-------------------------------------------
def draw_one(t, size=5): 
    t.pendown()
    t.pensize(1)
    t.setheading(90) 
    t.forward(size * 2)
    t.penup()
#-------------------------------------------

#-------------------------------------------
# ---  function to draw 0 ------------------
#-------------------------------------------
def draw_zero(t, size=5):
    t.pendown()
    t.pensize(1)
    t.setheading(0) # this command makes the pen/turtle face whatever angle is inside the brackets 
    for i in range(2): # this is command to create a loop and repeat it however many times as the integer inside the brackets 
        t.forward(size)
        t.left(90)
        t.forward(size * 2) # the star is a multiplication sign in python language and multiplies the short side by 2 to reate long side of the zero 
        t.left(90)
    t.penup()
#-------------------------------------------

#-------------------------------------------
# ---- green border around artwork----------
#-------------------------------------------
t.teleport(-380, -280) # teleport command makes it teleport to a given location on x and y axis given in the brackets, teleport is used instead of "goto" for a shortcut, otherwise you would have to write 3 seperate commands. penup - goto - pendown  
t.pendown()
t.pensize(6)
t.pencolor("#66FF66")
t.forward(760)
t.left(90)
t.forward(600)
t.left(90)
t.forward(760)
t.left(90)
t.forward(600)
t.penup()
#-------------------------------------------

#-------------------------------------------
# ---  Matrix style background -------------
#-------------------------------------------
greens = ["#00FF00", "#00CC00", "#009900"] # the square brackets make the variable have a list of different values which you can call out of at a later time  

for y in range(-250, 300, 15):  # gives the range of the area to be used on the y axis 
    for x in range(-350, 350, 15):   # gives the range of the area to be used on the x axis 
        t.goto(x, y)
        t.color(random.choice(greens)) # random makes it choose a random value (colour) from the variable greens 
        if random.choice([True, False]): # the boolean makes it decide if it draws a 1 or a 0 
            draw_one(t, 4) # calls the function previously made if it is true 
        else:
            draw_zero(t, 4) # calls the function previosuly made if it is false 
#-------------------------------------------

#-------------------------------------------
#--- Python Logo ---------------------------
#-------------------------------------------

# ---  blue snake --------------------------
t.goto(-60, 20)
t.pensize(4)
t.pencolor("#000000")
t.fillcolor("#306998")
t.begin_fill()
t.pendown()
t.setheading(0)
t.forward(100)
t.circle(25, 90)
t.forward(100)
t.circle(25, 90)
t.forward(100)
t.circle(25, 90)
t.forward(60)
t.left(90)
t.forward(60)
t.right(180)
t.forward(120)
t.circle(25, 90)
t.forward(100)
t.circle(25, 90)
t.forward(60)
t.left(90)
t.forward(60)
t.circle(-25, 90)
t.end_fill()
t.penup()
#-------------------------------------------

# ---  yellow snake -----------------------
t.goto(-75, -10)
t.fillcolor("#FFE873")
t.pendown()
t.pencolor("#000000")
t.begin_fill()
t.setheading(0)
t.right(90)
t.forward(100)
t.circle(25, 90)
t.forward(100)
t.circle(25, 90)
t.forward(60)
t.left(90)
t.forward(60)
t.right(180)
t.forward(120)
t.circle(25, 90)
t.forward(100)
t.circle(25, 90)
t.forward(60)
t.left(90)
t.forward(60)
t.circle(-25, 90)
t.forward(100)
t.circle(25, 90)
t.end_fill()
t.penup()
#-------------------------------------------

# ---  snake eyes --------------------------
# Top snake eye, blue snake
t.goto(-45, 120)
snake_eyes(t) # calls the previous function made, as it is labelled correctly it is easy to understand what it does 

# Bottom snake eye, yellow snake
t.goto(20, -100)
snake_eyes(t)

#-------------------------------------------
# ---  my initials -------------------------
#-------------------------------------------

# first initial 
t.goto(-300, -80)
t.right(90)
initial_N(t)

# Seoncd initial 
t.goto(120, -80)
t.right(90)
initial_N(t)
#-------------------------------------------

#-------------------------------------------
turtle.done()    # This command stops the window closing down after the drawing is finsihed 
#-------------------------------------------