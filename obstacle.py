from turtle import Turtle
import random

class Obstacle(Turtle):
    def __init__(self, x, y):
        super().__init__()
        self.shape("square")
        self.color("grey")
        self.penup()
        self.shapesize(stretch_wid=1.5, stretch_len=1.5) # We maintain a square shape for now, for our obstacles
        self.speed("fastest")
        self.goto(x, y)

class ObstacleManager:
    def __init__(self):
        self.obstacles = []
    
    def create_obstacles(self, count=5):
        """Create random obstacles on the screen"""
        self.clear_obstacles()
        for _ in range(count):
            # Random position, avoiding center area where snake starts
            x = random.randint(-260, 260)
            y = random.randint(-260, 260)
            # Avoid spawning near center (snake start area)
            while abs(x) < 60 and abs(y) < 60:
                x = random.randint(-260, 260)
                y = random.randint(-260, 260)
            obstacle = Obstacle(x, y)
            self.obstacles.append(obstacle)
    
    def clear_obstacles(self):
        """Remove all obstacles"""
        for obs in self.obstacles:
            obs.goto(1000, 1000)
            obs.hideturtle()
        self.obstacles.clear()
    
    def check_collision(self, snake_head):
        """Check if snake head collides with any obstacle"""
        for obs in self.obstacles:
            if snake_head.distance(obs) < 15:
                return True
        return False
    
    def add_obstacle(self):
        """Add a single new obstacle (for level up)"""
        x = random.randint(-260, 260)
        y = random.randint(-260, 260)
        while abs(x) < 60 and abs(y) < 60:
            x = random.randint(-260, 260)
            y = random.randint(-260, 260)
        obstacle = Obstacle(x, y)
        self.obstacles.append(obstacle)
