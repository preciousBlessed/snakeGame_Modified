from turtle import Turtle
from lives import LiveBoard


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.high_score = 0
        self.color("gray")
        self.penup()
        self.hideturtle()
        self.goto(0, 270)
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.write(f"Score : {self.score}    High Score : {self.high_score}", align="center", font=("Arial", 15, "normal")) # I added high score display as well

    def increase_score(self, points=1):
        """Increase score by given points"""
        self.score += points
        # Added high score update logic
        if self.score > self.high_score:
            self.high_score = self.score
        self.update_scoreboard()

    def decrease_score(self, points=1):
        """Decrease score (for poison food)"""
        self.score -= points
        # self.high_score -= points # Whether we choose to decrease high score or not, it's up to us. But I think we can prefer not to reduce it
        
        # To prevent negative scores 
        if self.score < 0:
            self.score = 0
        
        # Added high score update logic
        if self.score > self.high_score:
            self.high_score = self.score
        
        self.update_scoreboard()

    def game_over(self):
        self.goto(0, 0)
        self.write("GAME OVER - Press R to restart or Esc to Quit", align="center", font=("Arial", 15, "normal"))

    def reset(self):
        self.score = 0
        self.high_score = self.high_score  # Retain high score
        self.clear()
        self.goto(0, 270)
        self.update_scoreboard()