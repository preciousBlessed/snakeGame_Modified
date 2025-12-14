from turtle import Turtle, Screen
from time import sleep
from snake import Snake
from food import Food, PoisonFoodManager
from scoreboard import Scoreboard
from obstacle import ObstacleManager
from lives import LiveBoard
import os, random

MAX_LIVES = 4
# Track pressed keys for movement logic
key_pressed = set()

# ---------------- Screen Setup ----------------
screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor(random.choice(["AliceBlue", "black", "sky blue"]))
screen.title("🐍 Snake Game")
screen.tracer(0)

# ---------------- Game Components ----------------
serpent = Snake(key_pressed)  # Snake initialized with key press tracking
poison_manager = PoisonFoodManager()
scoreboard = Scoreboard()
obstacles = ObstacleManager()
obstacles.create_obstacles(5)
food = Food(obstacles.obstacles) # Initialize all food with current obstacles so that the food does not spawn on obstacles
live_board = LiveBoard(lives=MAX_LIVES, max_lives=MAX_LIVES)

# ---------------- Game State Flags ----------------
game_is_on = True
game_paused = False
game_over_flag = False
sleep_speed = 0.1

def toggle_pause():
    """
    Toggle pause state of the game.
    Prevents pausing if the game is already over.
    """
    global game_paused
    if not game_over_flag:
        game_paused = not game_paused

def restart_game():
    """
    Restart the game by resetting snake, scoreboard, food, poison, obstacles, and lives.
    """
    global game_is_on, game_paused, game_over_flag, sleep_speed
    game_over_flag = False
    game_paused = False
    sleep_speed = 0.1
    serpent.reset_snake()
    scoreboard.reset()
    food.refresh(obstacles.obstacles)
    poison_manager.clear_all()
    obstacles.create_obstacles(5)
    live_board.reset_lives()

screen.listen()

# ---------------- Controls ----------------
# Movement logic using press/release for diagonal support
screen.onkeypress(serpent.press_up, "Up")
screen.onkeyrelease(serpent.release_up, "Up")
screen.onkeypress(serpent.press_down, "Down")
screen.onkeyrelease(serpent.release_down, "Down")
screen.onkeypress(serpent.press_left, "Left")
screen.onkeyrelease(serpent.release_left, "Left")
screen.onkeypress(serpent.press_right, "Right")
screen.onkeyrelease(serpent.release_right, "Right")

# Pause and restart controls
screen.onkey(toggle_pause, "space")
screen.onkey(restart_game, "r")

def exit_game():
    """
    Exit the game gracefully with a message before closing the window.
    """
    sb2 = Turtle()
    sb2.hideturtle()   
    sb2.color("grey")
    sb2.penup()
    sb2.goto(0, -250) 
    sb2.write("Exiting...", align="center", font=("Arial", 15, "normal"))
    screen.ontimer(screen.bye, 2000)

screen.onkey(exit_game, "Escape")

# ---------------- Loop Counters ----------------
LOOP_COUNTER = 0
PAUSE_COUNTER = 0
FOOD_VAR = 0
SPECIAL_COUNTER = 0
LIFE_SAVER_COUNTER = 0

# ---------------- Main Game Loop ----------------
while game_is_on:
    screen.update()
    sleep(sleep_speed)
    
    if game_paused or game_over_flag:
        PAUSE_COUNTER += 1  # Track time spent paused
        continue

    LOOP_COUNTER += 1  # Track active loop iterations
    
    # Snake movement
    serpent.movement_logic(head=serpent.segments[0])
    serpent.move()
    serpent.wrap_around()
    
    # Collision with food
    if serpent.segments[0].distance(food) < 15:
        FOOD_VAR = LOOP_COUNTER
        if food.is_special:
            scoreboard.increase_score(2)
        else:
            scoreboard.increase_score(1)
        
        if food.is_life_saver:
            print("Yes, a life saver indeed!")
            live_board.increase_life(1)
            print("Lives now:", live_board.lives)
            LIFE_SAVER_COUNTER = LOOP_COUNTER
        
        serpent.extend()
        food.maybe_spawn_special(obstacles.obstacles)
        
        if food.is_special:
            SPECIAL_COUNTER = LOOP_COUNTER
        
        poison_manager.add_poison()
        
        # Speed increase
        sleep_speed *= 0.95
        if sleep_speed < 0.02:
            sleep_speed = 0.02
    
    # Collision with poison food
    if poison_manager.check_collision(serpent.segments[0]):
        scoreboard.decrease_score(1)
        serpent.shrink()
    
    # Collision with obstacles
    if obstacles.check_collision(serpent.segments[0]):
        live_board.decrease_life(1)
        if live_board.no_lives_left():
            game_over_flag = True
            scoreboard.game_over()
    
    # Collision with own tail
    for segment in serpent.segments[1:]:
        if serpent.segments[0].distance(segment) < 10:
            live_board.decrease_life(1)
            if live_board.no_lives_left():
                game_over_flag = True
                scoreboard.game_over()
    
    # Timed removal of items
    if (LOOP_COUNTER - FOOD_VAR) == int(10 // sleep_speed):
        poison_manager.clear_all()
    
    if food.is_special and (LOOP_COUNTER - SPECIAL_COUNTER) == int(15 // sleep_speed):
        food.clear_food(obstacles.obstacles)
        print("Special food expired")
    
    if food.is_life_saver and (LOOP_COUNTER - LIFE_SAVER_COUNTER) == int(20 // sleep_speed):
        food.clear_food(obstacles.obstacles)
        print("Life saver expired")

# ---------------- Exit ----------------
screen.exitonclick()
