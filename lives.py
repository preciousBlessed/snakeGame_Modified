from turtle import Turtle

DEFAULT_MAX_LIVES = 4

class LiveBoard(Turtle):

    def __init__(self, lives=DEFAULT_MAX_LIVES, max_lives=DEFAULT_MAX_LIVES):
        super().__init__()
        self.max_lives = max_lives
        self.lives = min(lives, self.max_lives)
        self.life_symbols = "❤️" * self.lives
        self.color("red")
        self.penup()
        self.hideturtle()
        self.goto(-280, 250)
        self.update_life_score()

    def update_life_score(self):
        self.clear()
        self.write(f"Lives Remaining\n{self.life_symbols}", align="left", font=("Arial", 12, "normal"))

    def increase_life(self, points=1):
        """Increase life score by given points"""
        self.lives = min(self.lives + points, self.max_lives)
        self.life_symbols = "❤️" * self.lives
        self.update_life_score()

    def decrease_life(self, points=1):
        """Decrease life score (for case when snake hits obstacle or itself)"""
        # self.lives -= points
        # self.life_symbols = "❤️" * self.lives
        # self.update_life_score()
        self.lives = max(self.lives - points, 0)
        self.life_symbols = "❤️" * self.lives
        self.update_life_score()
    
    def no_lives_left(self):
        return self.lives <= 0
    
    def reset_lives(self):
        self.clear()
        self.lives = self.max_lives
        self.life_symbols = "❤️" * self.lives
        self.update_life_score()