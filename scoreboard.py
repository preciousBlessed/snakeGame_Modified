from turtle import Turtle
from lives import LiveBoard


class Scoreboard(Turtle):
    """
    Scoreboard class for displaying and managing the player's score and high score.
    Inherits from Turtle to allow drawing text on the screen.
    """
    def __init__(self):
        """
        Initialize the scoreboard with score and high score set to zero.
        Configures the turtle for text display at the top of the screen.
        """
        super().__init__()
        self.score = 0
        self.high_score = 0
        self.color("gray")
        self.penup()
        self.hideturtle()
        self.goto(0, 270)
        self.update_scoreboard()

    def update_scoreboard(self):
        """
        Clear the previous text and update the scoreboard display
        with the current score and high score.
        """
        self.clear()
        self.write(f"Score : {self.score}    High Score : {self.high_score}", 
                   align="center", font=("Arial", 15, "normal"))  # I added high score display as well

    def increase_score(self, points=1):
        """
        Increase the score by a given number of points.
        Also updates the high score if the new score exceeds it.
        
        Args:
            points (int): Number of points to add (default is 1).
        """
        self.score += points
        if self.score > self.high_score:
            self.high_score = self.score
        self.update_scoreboard()

    def decrease_score(self, points=1):
        """
        Decrease the score by a given number of points (used for poison food).
        Prevents the score from going negative. High score is not reduced.
        
        Args:
            points (int): Number of points to subtract (default is 1).
        """
        self.score -= points
        if self.score < 0:
            self.score = 0
        if self.score > self.high_score:
            self.high_score = self.score
        self.update_scoreboard()

    def game_over(self):
        """
        Display the 'Game Over' message at the center of the screen,
        with instructions to restart or quit.
        """
        self.goto(0, 0)
        self.write("GAME OVER - Press R to restart or Esc to Quit", 
                   align="center", font=("Arial", 15, "normal"))

    def reset(self):
        """
        Reset the score to zero while retaining the high score.
        Clears the screen and repositions the scoreboard at the top.
        """
        self.score = 0
        self.high_score = self.high_score  # Retain high score
        self.clear()
        self.goto(0, 270)
        self.update_scoreboard()
