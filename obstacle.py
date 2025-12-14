from turtle import Turtle
import random

class Obstacle(Turtle):
    """
    Represents a single obstacle in the game.
    Inherits from Turtle to allow drawing and positioning on the screen.
    """
    def __init__(self, x, y):
        """
        Initialize an obstacle at the given (x, y) coordinates.
        
        Args:
            x (int): X-coordinate of the obstacle.
            y (int): Y-coordinate of the obstacle.
        """
        super().__init__()
        self.shape("square")
        self.color("grey")
        self.penup()
        self.shapesize(stretch_wid=1.5, stretch_len=1.5)  # Square shape for obstacles
        self.speed("fastest")
        self.goto(x, y)


class ObstacleManager:
    """
    Manages multiple obstacles in the game.
    Provides functionality to create, clear, check collisions, and add new obstacles.
    """
    def __init__(self):
        """Initialize the obstacle manager with an empty obstacle list."""
        self.obstacles = []
    
    def create_obstacles(self, count=5):
        """
        Create a specified number of random obstacles on the screen.
        Ensures obstacles do not spawn near the center (snake start area).
        
        Args:
            count (int): Number of obstacles to create (default is 5).
        """
        self.clear_obstacles()
        for _ in range(count):
            x = random.randint(-260, 260)
            y = random.randint(-260, 260)
            # Avoid spawning near center (snake start area)
            while abs(x) < 60 and abs(y) < 60:
                x = random.randint(-260, 260)
                y = random.randint(-260, 260)
            obstacle = Obstacle(x, y)
            self.obstacles.append(obstacle)
    
    def clear_obstacles(self):
        """
        Remove all obstacles from the screen.
        Moves them off-screen and clears the obstacle list.
        """
        for obs in self.obstacles:
            obs.goto(1000, 1000)
            obs.hideturtle()
        self.obstacles.clear()
    
    def check_collision(self, snake_head):
        """
        Check if the snake head collides with any obstacle.
        
        Args:
            snake_head (Turtle): The snake's head segment.
        
        Returns:
            bool: True if collision occurs, False otherwise.
        """
        for obs in self.obstacles:
            if snake_head.distance(obs) < 15:
                return True
        return False
    
    def add_obstacle(self):
        """
        Add a single new obstacle to the screen (used for level progression).
        Ensures the obstacle does not spawn near the center.
        """
        x = random.randint(-260, 260)
        y = random.randint(-260, 260)
        while abs(x) < 60 and abs(y) < 60:
            x = random.randint(-260, 260)
            y = random.randint(-260, 260)
        obstacle = Obstacle(x, y)
        self.obstacles.append(obstacle)
