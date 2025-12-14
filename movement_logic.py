from turtle import Turtle

class MovementLogic():
    """
    MovementLogic class enables snake movement in all 8 directions 
    (up, down, left, right, and diagonals). 
    It restricts transitions that would cause immediate 180-degree reversals.
    """
    def __init__(self, key_pressed:set):
        """
        Initialize MovementLogic with a set of currently pressed keys.
        
        Args:
            key_pressed (set): A set tracking active key presses.
        """
        self.key_pressed = key_pressed

    def press_up(self):
        """Register 'Up' key press."""
        self.key_pressed.add("Up")

    def release_up(self):
        """Unregister 'Up' key release."""
        self.key_pressed.discard("Up")

    def press_down(self):
        """Register 'Down' key press."""
        self.key_pressed.add("Down")

    def release_down(self):
        """Unregister 'Down' key release."""
        self.key_pressed.discard("Down")

    def press_left(self):
        """Register 'Left' key press."""
        self.key_pressed.add("Left")

    def release_left(self):
        """Unregister 'Left' key release."""
        self.key_pressed.discard("Left")

    def press_right(self):
        """Register 'Right' key press."""
        self.key_pressed.add("Right")

    def release_right(self):
        """Unregister 'Right' key release."""
        self.key_pressed.discard("Right")

    def movement_logic(self, head:Turtle):
        """
        Apply movement logic to the snake's head based on pressed keys.
        Supports diagonal and single-direction movement, 
        while preventing direct 180-degree reversals.
        
        Args:
            head (Turtle): The snake's head segment (Turtle object).
        """
        # Diagonal Checks
        if "Up" in self.key_pressed and "Right" in self.key_pressed:
            if head.heading() != 225:
                head.setheading(45)  # Up-Right

        elif "Up" in self.key_pressed and "Left" in self.key_pressed:
            if head.heading() != 315:
                head.setheading(135)  # Up-Left
        
        elif "Down" in self.key_pressed and "Right" in self.key_pressed:
            if head.heading() != 135:
                head.setheading(315)  # Down-Right
            
        elif "Down" in self.key_pressed and "Left" in self.key_pressed:
            if head.heading() != 45:
                head.setheading(225)  # Down-Left
            
        # Single Direction Checks
        elif "Up" in self.key_pressed and head.heading() != 270:
            head.setheading(90)

        elif "Down" in self.key_pressed and head.heading() != 90:
            head.setheading(270)
            
        elif "Left" in self.key_pressed and head.heading() != 0:
            head.setheading(180)
            
        elif "Right" in self.key_pressed and head.heading() != 180:
            head.setheading(0)
