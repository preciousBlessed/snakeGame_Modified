from turtle import Turtle

class MovementLogic():
    """
    Docstring for MovementLogic
    We set this class up to enable movement in all 8 directions, 
    with restrictions of transitioning between 180 degree rotations.
    """
    def __init__(self, key_pressed:set):
        self.key_pressed = key_pressed

    def press_up(self):
        self.key_pressed.add("Up")
    def release_up(self):
        self.key_pressed.discard("Up")
    ...
    def press_down(self):
        self.key_pressed.add("Down")
    def release_down(self):
        self.key_pressed.discard("Down")

    def press_left(self):
        self.key_pressed.add("Left")
    def release_left(self):
        self.key_pressed.discard("Left")

    def press_right(self):
        self.key_pressed.add("Right")
    def release_right(self):
        self.key_pressed.discard("Right")

    
    def movement_logic(self, head:Turtle):
        # Diagonal Checks
        if "Up" in self.key_pressed and "Right" in self.key_pressed:
            if head.heading() != 225:
                head.setheading(45) # Up-Right

        elif "Up" in self.key_pressed and "Left" in self.key_pressed:
            if head.heading() != 315:
                head.setheading(135) # Up-Left
        
        elif "Down" in self.key_pressed and "Right" in self.key_pressed:
            if head.heading() != 135:
                head.setheading(315) # Down Right
            
        elif "Down" in self.key_pressed and "Left" in self.key_pressed:
            if head.heading() != 45:
                head.setheading(225) # Down Left
            
        
        # Single Direction Checks
        elif "Up" in self.key_pressed and head.heading() != 270:
            head.setheading(90)

        elif "Down" in self.key_pressed and head.heading() != 90:
            head.setheading(270)
            
        elif "Left" in self.key_pressed and head.heading() != 0:
            head.setheading(180)
            
        elif "Right" in self.key_pressed and head.heading() != 180:
            head.setheading(0)
