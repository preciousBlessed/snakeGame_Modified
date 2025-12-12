from turtle import Turtle, Screen
from time import sleep
from snake import Snake
from food import Food, PoisonFoodManager
from scoreboard import Scoreboard
from obstacle import ObstacleManager
from lives import LiveBoard
import os, random

MAX_LIVES = 4
# Track Pressed Keys
key_pressed = set()

# Build the main screen
screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor(random.choice(["AliceBlue", "black", "sky blue"]))
screen.title("🐍 Snake Game")
screen.tracer(0)

# Initialize game components
serpent = Snake(key_pressed) # We initialized snake class with knowledge about user control ("key pressed")
poison_manager = PoisonFoodManager()
scoreboard = Scoreboard()
obstacles = ObstacleManager()
obstacles.create_obstacles(5)
food = Food(obstacles.obstacles)
live_board = LiveBoard(lives=MAX_LIVES, max_lives=MAX_LIVES)


game_is_on = True
game_paused = False
game_over_flag = False
sleep_speed = 0.1

def toggle_pause():
    global game_paused
    if not game_over_flag:
        game_paused = not game_paused

def restart_game():
    global game_is_on, game_paused, game_over_flag, sleep_speed
    game_over_flag = False
    game_paused = False
    sleep_speed = 0.1
    serpent.reset_snake()
    scoreboard.reset()
    food.refresh(obstacles.obstacles)
    poison_manager.clear_all()
    obstacles.create_obstacles(5)
    # Added life_board refresh
    live_board.reset_lives()

screen.listen()

# # Basic directional controls
# screen.onkey(serpent.up, "Up")
# screen.onkey(serpent.down, "Down")
# screen.onkey(serpent.left, "Left")
# screen.onkey(serpent.right, "Right")

# # Diagonal movement controls
# screen.onkey(serpent.up_right, "e")
# screen.onkey(serpent.up_left, "w") # formerly q
# screen.onkey(serpent.down_right, "d") # formerly c
# screen.onkey(serpent.down_left, "s") # formerly z


# From Movement Logic, this one is more better to use. Holding 
# Down two directional keys to get a diagonal.
screen.onkeypress(serpent.press_up, "Up")
screen.onkeyrelease(serpent.release_up, "Up")
screen.onkeypress(serpent.press_down, "Down")
screen.onkeyrelease(serpent.release_down, "Down")
screen.onkeypress(serpent.press_left, "Left")
screen.onkeyrelease(serpent.release_left, "Left")
screen.onkeypress(serpent.press_right, "Right")
screen.onkeyrelease(serpent.release_right, "Right")

# Pause and restart controls
screen.onkey(toggle_pause, "space") # formerly p
screen.onkey(restart_game, "r")

# Exit Controls
def exit_game():
    sb2 = Turtle()
    sb2.hideturtle()   
    sb2.color("grey")
    sb2.penup()
    sb2.goto(0, -250) 
    sb2.write("Exiting...", align="center", font=("Arial", 15, "normal"))
    screen.ontimer(screen.bye, 2000)

screen.onkey(exit_game, "Escape")


# Other Important Loop and Timing Control Constants
LOOP_COUNTER = 0
PAUSE_COUNTER = 0
FOOD_VAR = 0
SPECIAL_COUNTER = 0
LIFE_SAVER_COUNTER = 0

while game_is_on:
    screen.update()
    sleep(sleep_speed)
    
    if game_paused or game_over_flag:
        PAUSE_COUNTER += 1 # Accumulates the time the game loop appeared paused
        continue

    LOOP_COUNTER += 1 # Accumulate the time the loop runs without pausing.
    
    #movement logic for head
    # serpent.movement_logic(head=serpent.segments[0], key_pressed=key_pressed)
    serpent.movement_logic(head=serpent.segments[0])
    serpent.move()
    serpent.wrap_around()
    
    # Detect collision with normal/special food/life saving
    if serpent.segments[0].distance(food) < 15:
        FOOD_VAR = LOOP_COUNTER
        if food.is_special:
            scoreboard.increase_score(2)
        elif not food.is_special:
            scoreboard.increase_score(1)
        
        if food.is_life_saver:
            print("Yes, a life saver indeed!")
            live_board.increase_life(1)
            print("Lives now:", live_board.lives)
            LIFE_SAVER_COUNTER = LOOP_COUNTER
        
        serpent.extend()
        food.maybe_spawn_special(obstacles.obstacles)
        
        if food.is_special:
            SPECIAL_COUNTER = LOOP_COUNTER # Track the loop counter when a special food appears
        
        poison_manager.add_poison() # how do we make poison and special food disappear after some time?
        
        # Increase speed
        sleep_speed *= 0.95 # or reduce sleep time by 5%
        if sleep_speed < 0.02:
            sleep_speed = 0.02 # the minimum sleep_speed
    
    # Detect collision with any poison food
    if poison_manager.check_collision(serpent.segments[0]):
        scoreboard.decrease_score(1)
        serpent.shrink()  # Snake gets shorter!
    
    # Detect collision with obstacles
    if obstacles.check_collision(serpent.segments[0]):
        live_board.decrease_life(1)
        if live_board.no_lives_left():
            game_over_flag = True
            scoreboard.game_over()
    
    # Detect collision with own tail
    for segment in serpent.segments[1:]:
        if serpent.segments[0].distance(segment) < 10:
            live_board.decrease_life(1)
            if live_board.no_lives_left():
                game_over_flag = True
                scoreboard.game_over()
    
    
    # Remove Poison After 10 seconds of no claim
    if (LOOP_COUNTER - FOOD_VAR) == int(10//sleep_speed):
        poison_manager.clear_all()
    
    # Remove Special Food After 15 seconds of no claim
    if food.is_special and (LOOP_COUNTER - SPECIAL_COUNTER) == int(15//sleep_speed):
        food.clear_food(obstacles.obstacles)
        print("found a special")
    
    # Remove Life Saver After 20 seconds of no claim
    if food.is_life_saver and (LOOP_COUNTER - LIFE_SAVER_COUNTER) == int(20//sleep_speed):
        food.clear_food(obstacles.obstacles)
        print("life saver expired BUT IT expired")

          

screen.exitonclick()

