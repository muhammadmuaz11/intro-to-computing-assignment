import turtle
import winsound
import random
import time

# SCREEN SETUP
screen = turtle.Screen()
screen.title("Simple Pong Game")
screen.bgcolor("black")
screen.setup(width=800, height=600)
screen.tracer(0)  # Disable automatic screen updates for manual control

# PADDLE A (LEFT SIDE)
paddleA = turtle.Turtle()
paddleA.speed(0)  # Animation speed (0 = fastest)
paddleA.shape("square")
paddleA.color("white")
paddleA.shapesize(stretch_wid=8, stretch_len=1)  # Width=8, Height=1
paddleA.penup()  # Don't draw lines when moving
paddleA.goto(-350, 0)  # Position on left side

# PADDLE B (RIGHT SIDE)
paddleB = turtle.Turtle()
paddleB.speed(0)
paddleB.shape("square")
paddleB.color("white")
paddleB.shapesize(stretch_wid=8, stretch_len=1)
paddleB.penup()
paddleB.goto(350, 0)  # Position on right side

# PONG BALL
pongBall = turtle.Turtle()
pongBall.speed(1)
pongBall.shape("circle")
pongBall.color("white")
pongBall.penup()
pongBall.goto(0, 0)  # Start at center
pongBall.dx = 0.35  # Horizontal speed
pongBall.dy = -0.35  # Vertical speed

# SCORE DISPLAY
scoreCard = turtle.Turtle()
scoreCard.speed(0)
scoreCard.color("white")
scoreCard.penup()
scoreCard.hideturtle()  # Hide the turtle cursor
scoreCard.goto(0, 260)  # Position at top
scoreCard.write("Player A: 0  Player B: 0", align="center", font=("Courier", 24, "normal"))

# SCORE VARIABLES
playerAScore = 0
playerBScore = 0

# PADDLE SIZE VARIABLES
paddleAsize = 8  # Initial paddle A width
paddleBsize = 8  # Initial paddle B width

# GAME OVER FLAG
gameOver = False

# MOVEMENT FUNCTIONS

# Paddle A moves up (controlled by 'W' key)
def paddleAup():
    y = paddleA.ycor()  # Get current Y position
    if y < 230:  # Check if not at top boundary
        y += 20
    if y >= 230:  # stop at top boundary
        y = 230
    paddleA.sety(y)
    
# Paddle A moves down (controlled by 'S' key)
def paddleAdown():
    y = paddleA.ycor()
    if y > -230:  # Check if not at bottom boundary
        y -= 20
    if y <= -230:  # stop at bottom boundary
        y = -230
    paddleA.sety(y)

# Paddle B moves up (controlled by 'UP' arrow key)
def paddleBup():
    y = paddleB.ycor()
    if y < 230:  # Check if not at top boundary
        y += 20
    if y >= 230:  # stop at top boundary
        y = 230
    paddleB.sety(y)
    
# Paddle B moves down (controlled by 'DOWN' arrow key)
def paddleBdown():
    y = paddleB.ycor()
    if y > -230: # Check if not at bottom boundary
        y -= 20
    if y <= -230:  # stop at bottom boundary
        y = -230
    paddleB.sety(y)

# WINNER DISPLAY
def show_winner(winner, score):
    """Display winner message with their score"""
    global gameOver
    gameOver = True  # Set game over flag
    
    pongBall.hideturtle()  # Hide the ball
    paddleA.hideturtle()  # Hide paddle A
    paddleB.hideturtle()  # Hide paddle B
    
    scoreCard.clear()
    scoreCard.goto(0, 100) # Position for winner message
    scoreCard.write(f"{winner} WINS!", align="center", font=("Courier", 48, "bold"))
    
    scoreCard.goto(0, 20) # Position for final score
    scoreCard.write(f"Final Score: {score}", align="center", font=("Courier", 32, "normal"))
    
    scoreCard.goto(0, -50) # Position for closing message
    scoreCard.write("Window will close in 5 seconds...", align="center", font=("Courier", 16, "normal"))
    
    screen.update()
    time.sleep(5)  # Display winner for 5 seconds

# KEYBOARD LISTENERS
screen.listen() # Listen for keyboard input

# Key bindings for paddle movement
screen.onkeypress(paddleAup, "w")      # paddle for player  A up
screen.onkeypress(paddleAdown, "s")    # paddle for player A down
screen.onkeypress(paddleBup, "Up")     # paddle for player B up
screen.onkeypress(paddleBdown, "Down") # paddle for player B down

# MAIN GAME LOOP
while not gameOver: # continue updating the screen until game over
    screen.update()  # screen update method to refresh the screen

    # BALL MOVEMENT
    pongBall.setx(pongBall.xcor() + pongBall.dx)  # Move ball horizontally
    pongBall.sety(pongBall.ycor() + pongBall.dy)  # Move ball vertically

    # TOP & BOTTOM COLLISION
    if pongBall.ycor() > 290:  # Hit top wall
        pongBall.sety(290)
        pongBall.dy *= -1  # Reverse vertical direction
        winsound.PlaySound("up_down_hit_sound.wav", winsound.SND_ASYNC)

    if pongBall.ycor() < -290:  # Hit bottom wall
        pongBall.sety(-290)
        pongBall.dy *= -1  # Reverse vertical direction
        winsound.PlaySound("up_down_hit_sound.wav", winsound.SND_ASYNC)

    # SCORING: PLAYER A SCORES
    if pongBall.xcor() > 390:  # Ball goes past right paddle
        pongBall.goto(0, 0)  # Reset to center
        pongBall.dx *= -1  # Reverse direction
        playerAScore += 1  # Increase Player A score
        
        # Player B missed - reduce paddle B size
        if paddleBsize > 0:  # Reduce until size reaches 0
            paddleBsize -= 1
            
            # Only update shape if size is greater than 0
            if paddleBsize > 0:
                paddleB.shapesize(stretch_wid=paddleBsize, stretch_len=1)
            else:
                paddleB.hideturtle()  # Hide paddle when size reaches 0
        
        scoreCard.clear()
        scoreCard.goto(0, 260)
        scoreCard.write(f"Player A: {playerAScore}  Player B: {playerBScore}", align="center", font=("Courier", 24, "normal"))
        
        # Check if Player B's paddle is completely gone
        if paddleBsize == 0:
            show_winner("Player A", f"{playerAScore} - {playerBScore}")
        
        # Check if Player A wins by score
        if playerAScore >= 10:
            show_winner("Player A", f"{playerAScore} - {playerBScore}")

    # SCORING: PLAYER B SCORES
    if pongBall.xcor() < -390:  # Ball goes past left paddle
        pongBall.goto(0, 0)  # Reset to center
        pongBall.dx *= -1  # Reverse direction
        playerBScore += 1  # Increase Player B score
        
        # Player A missed - reduce paddle A size
        if paddleAsize > 0:  # Reduce until size reaches 0
            paddleAsize -= 1
            
            # Only update shape if size is greater than 0
            if paddleAsize > 0:
                paddleA.shapesize(stretch_wid=paddleAsize, stretch_len=1)
            else:
                paddleA.hideturtle()  # Hide paddle when size reaches 0
        
        scoreCard.clear()
        scoreCard.goto(0, 260)
        scoreCard.write(f"Player A: {playerAScore}  Player B: {playerBScore}", align="center", font=("Courier", 24, "normal"))
        
        # Check if Player A's paddle is completely gone
        if paddleAsize == 0:
            show_winner("Player B", f"{playerBScore} - {playerAScore}")
        
        # Check if Player B wins by score
        if playerBScore >= 10:
            show_winner("Player B", f"{playerBScore} - {playerAScore}")

    # PADDLE A COLLISION
    if (pongBall.xcor() < -340 and pongBall.xcor() > -350) and (pongBall.ycor() < paddleA.ycor() + 50 and pongBall.ycor() > paddleA.ycor() - 50):
        pongBall.setx(-340)  # Stop ball from going through paddle
        pongBall.dx *= -1  # Reverse direction
        winsound.PlaySound("paddle_hit_sound.wav", winsound.SND_ASYNC)
        
    # PADDLE B COLLISION
    if (pongBall.xcor() > 340 and pongBall.xcor() < 350) and (pongBall.ycor() < paddleB.ycor() + 50 and pongBall.ycor() > paddleB.ycor() - 50):
        pongBall.setx(340)  # Stop ball from going through paddle
        pongBall.dx *= -1  # Reverse direction
        winsound.PlaySound("paddle_hit_sound.wav", winsound.SND_ASYNC)
