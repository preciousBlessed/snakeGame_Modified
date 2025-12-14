from turtle import Turtle
from obstacle import Obstacle
import random

class Food(Turtle):
    """
    Represents food items that the snake can eat.
    Food can be normal, special (golden, worth extra points), or life-saver (adds lives).
    Inherits from Turtle to allow drawing and positioning on the screen.
    """
    def __init__(self, OBS:Obstacle):
        """
        Initialize a food item and spawn it on the screen.
        
        Args:
            OBS (list[Obstacle]): List of obstacles to avoid when spawning food.
        """
        super().__init__()
        self.shape("circle")
        self.penup()
        self.color("khaki")
        self.shapesize(stretch_wid=0.5, stretch_len=0.5)
        self.speed("fastest")
        self.is_special = False
        self.is_life_saver = False  # Indicates if food grants extra life
        self.refresh(OBS)

    def refresh(self, OBS:Obstacle):
        """
        Spawn normal food at a random position, avoiding obstacles.
        
        Args:
            OBS (list[Obstacle]): List of obstacles to avoid.
        """
        random_x = random.randint(-280, 280)
        random_y = random.randint(-280, 280)
        self.goto(random_x, random_y)

        # Prevent food from spawning inside obstacles
        while not all([self.distance(obs) > 20 for obs in OBS]):
            random_x = random.randint(-280, 280)
            random_y = random.randint(-280, 280)
            self.goto(random_x, random_y)

        self.color("khaki")
        self.shape("circle")
        self.penup()
        self.shapesize(stretch_wid=0.5, stretch_len=0.5)
        self.is_special = False
        self.is_life_saver = False

    def spawn_special(self, OBS:Obstacle):
        """
        Spawn special golden food worth double points.
        
        Args:
            OBS (list[Obstacle]): List of obstacles to avoid.
        """
        random_x = random.randint(-280, 280)
        random_y = random.randint(-280, 280)
        self.goto(random_x, random_y)

        while not all([self.distance(obs) > 20 for obs in OBS]):
            random_x = random.randint(-280, 280)
            random_y = random.randint(-280, 280)
            self.goto(random_x, random_y)
        
        self.color("gold")
        self.shape("circle")
        self.penup()
        self.shapesize(stretch_wid=0.8, stretch_len=0.8)
        self.is_special = True
        self.is_life_saver = False
    
    def spawn_life_saver(self, OBS:Obstacle):
        """
        Spawn a life-saver food that grants one extra life (up to max lives).
        
        Args:
            OBS (list[Obstacle]): List of obstacles to avoid.
        """
        random_x = random.randint(-280, 280)
        random_y = random.randint(-280, 280)
        self.goto(random_x, random_y)

        while not all([self.distance(obs) > 20 for obs in OBS]):
            random_x = random.randint(-280, 280)
            random_y = random.randint(-280, 280)
            self.goto(random_x, random_y)

        self.color("green")
        self.shape("turtle")
        self.shapesize(stretch_wid=1.1, stretch_len=1.1)
        self.penup()
        self.is_special = False
        self.is_life_saver = True
    
    def maybe_spawn_special(self, OBS:Obstacle):
        """
        Randomly decide which type of food to spawn:
        - 20% chance: life-saver
        - 25% chance: special golden food
        - 55% chance: regular food
        
        Args:
            OBS (list[Obstacle]): List of obstacles to avoid.
        """
        r = random.random()
        if r < 0.20:
            self.spawn_life_saver(OBS)
        elif 0.2 < r < 0.45:
            self.spawn_special(OBS)
        elif r > 0.45:
            self.refresh(OBS)
    
    def clear_food(self, OBS:Obstacle):
        """
        Remove food from the screen and respawn it.
        
        Args:
            OBS (list[Obstacle]): List of obstacles to avoid when respawning.
        """
        self.goto(1000, 1000)
        self.clear()
        self.is_special = False
        self.is_life_saver = False
        self.refresh(OBS)


class PoisonFood(Turtle):
    """
    Represents a single poison food item that reduces the snake's length or score.
    Inherits from Turtle for rendering and positioning.
    """
    def __init__(self, x, y):
        """
        Initialize poison food at a given position.
        
        Args:
            x (int): X-coordinate of poison food.
            y (int): Y-coordinate of poison food.
        """
        super().__init__()
        self.shape("circle")
        self.penup()
        self.color("red")
        self.shapesize(stretch_wid=0.5, stretch_len=0.5)
        self.speed("fastest")
        self.goto(x, y)


class PoisonFoodManager:
    """
    Manages multiple poison food items in the game.
    Provides functionality to add, check collisions, clear, and count poison foods.
    """
    def __init__(self):
        """Initialize the poison food manager with an empty list."""
        self.poison_foods = []
    
    def add_poison(self):
        """Add a new poison food at a random position."""
        x = random.randint(-280, 280)
        y = random.randint(-280, 280)
        poison = PoisonFood(x, y)
        self.poison_foods.append(poison)
    
    def check_collision(self, snake_head):
        """
        Check if the snake head collides with any poison food.
        
        Args:
            snake_head (Turtle): The snake's head segment.
        
        Returns:
            bool: True if collision occurs (poison eaten), False otherwise.
        """
        for poison in self.poison_foods[:]:
            if snake_head.distance(poison) < 15:
                poison.goto(1000, 1000)
                self.poison_foods.remove(poison)
                return True
        return False
    
    def clear_all(self):
        """Remove all poison foods from the screen."""
        for poison in self.poison_foods:
            poison.goto(1000, 1000)
            poison.hideturtle()
        self.poison_foods.clear()
    
    def count(self):
        """
        Return the number of poison foods currently active.
        
        Returns:
            int: Number of poison foods.
        """
        return len(self.poison_foods)
