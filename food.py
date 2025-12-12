from turtle import Turtle
from obstacle import Obstacle
import random

class Food(Turtle):
    def __init__(self, OBS:Obstacle):
        super().__init__()
        self.shape("circle")
        self.penup()
        self.color("khaki")
        self.shapesize(stretch_wid=0.5, stretch_len=0.5)
        self.speed("fastest")
        self.is_special = False
        self.is_life_saver = False # Added this line.
        self.refresh(OBS)

    def refresh(self, OBS:Obstacle):
        """Spawn normal food at random position"""
        random_x = random.randint(-280, 280)
        random_y = random.randint(-280, 280)
        self.goto(random_x, random_y)

        # To prevent food from being inside obstacles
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
        """Spawn special golden food (2x points)"""
        random_x = random.randint(-280, 280)
        random_y = random.randint(-280, 280)
        self.goto(random_x, random_y)

        # To prevent food from being inside obstacles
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
        """Spawns a food that gives 1 more life, but total life is <= 4"""
        random_x = random.randint(-280, 280)
        random_y = random.randint(-280, 280)
        self.goto(random_x, random_y)

        # To prevent food from being inside obstacles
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
        20% chance to spawn life saver
        25% chance to spawn special food
        55% chance to spawn regular food
        """
        r = random.random()
        if r < 0.20:
            self.spawn_life_saver(OBS)
        elif 0.2 < r < 0.45:
            self.spawn_special(OBS)
        elif r > 0.45:
            self.refresh(OBS)
    
    def clear_food(self, OBS:Obstacle):
        """Remove food"""
        self.goto(1000, 1000)
        # self.hideturtle()
        self.clear()
        self.is_special = False
        self.is_life_saver = False
        self.refresh(OBS)


class PoisonFood(Turtle):
    """Single poison food item"""
    def __init__(self, x, y):
        super().__init__()
        self.shape("circle")
        self.penup()
        self.color("red")
        self.shapesize(stretch_wid=0.5, stretch_len=0.5)
        self.speed("fastest")
        self.goto(x, y)


class PoisonFoodManager:
    """Manages multiple poison food items"""
    def __init__(self):
        self.poison_foods = []
    
    def add_poison(self):
        """Add a new poison food at random position"""
        x = random.randint(-280, 280)
        y = random.randint(-280, 280)
        poison = PoisonFood(x, y)
        self.poison_foods.append(poison)
    
    def check_collision(self, snake_head):
        """Check if snake ate any poison food, return True if eaten"""
        for poison in self.poison_foods[:]:
            if snake_head.distance(poison) < 15:
                poison.goto(1000, 1000)
                # poison.hideturtle()
                self.poison_foods.remove(poison)
                return True
        return False
    
    def clear_all(self):
        """Remove all poison foods"""
        for poison in self.poison_foods:
            poison.goto(1000, 1000)
            poison.hideturtle()
        self.poison_foods.clear()
    
    def count(self):
        """Return number of poison foods"""
        return len(self.poison_foods)