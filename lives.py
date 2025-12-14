from turtle import Turtle

DEFAULT_MAX_LIVES = 4

class LiveBoard(Turtle):
    """
    LiveBoard class manages and displays the player's remaining lives.
    Inherits from Turtle to render text and symbols on the screen.
    """

    def __init__(self, lives=DEFAULT_MAX_LIVES, max_lives=DEFAULT_MAX_LIVES):
        """
        Initialize the LiveBoard with a given number of lives and maximum lives.
        Displays heart symbols to represent remaining lives.

        Args:
            lives (int): Initial number of lives (default is DEFAULT_MAX_LIVES).
            max_lives (int): Maximum number of lives allowed (default is DEFAULT_MAX_LIVES).
        """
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
        """
        Update the display of lives on the screen.
        Shows the number of remaining lives as heart symbols.
        """
        self.clear()
        self.write(f"Lives Remaining\n{self.life_symbols}", 
                   align="left", font=("Arial", 12, "normal"))

    def increase_life(self, points=1):
        """
        Increase the number of lives by a given amount.
        Ensures lives do not exceed the maximum allowed.

        Args:
            points (int): Number of lives to add (default is 1).
        """
        self.lives = min(self.lives + points, self.max_lives)
        self.life_symbols = "❤️" * self.lives
        self.update_life_score()

    def decrease_life(self, points=1):
        """
        Decrease the number of lives by a given amount.
        Ensures lives do not drop below zero.

        Args:
            points (int): Number of lives to subtract (default is 1).
        """
        self.lives = max(self.lives - points, 0)
        self.life_symbols = "❤️" * self.lives
        self.update_life_score()
    
    def no_lives_left(self):
        """
        Check if the player has no lives remaining.

        Returns:
            bool: True if lives are zero, False otherwise.
        """
        return self.lives <= 0
    
    def reset_lives(self):
        """
        Reset lives back to the maximum allowed.
        Updates the display accordingly.
        """
        self.clear()
        self.lives = self.max_lives
        self.life_symbols = "❤️" * self.lives
        self.update_life_score()
