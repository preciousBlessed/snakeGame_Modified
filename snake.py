from turtle import Turtle
from movement_logic import MovementLogic

STARTING_POSITIONS = [(0,0), (-20,0), (-40,0)]
MOVE_DISTANCE = 20

# Rainbow colors for snake segments
RAINBOW_COLORS = ["red", "orange", "yellow", "green", "blue", "indigo", "violet"] # Nicely done!

class Snake(MovementLogic):
    """
    Snake class that manages the snake's segments, movement, 
    wrap-around behavior, color updates, and growth/shrink mechanics.
    Inherits directional logic from MovementLogic.
    """
    def __init__(self, key_pressed):
        """
        Initialize the Snake object.
        
        Args:
            key_pressed (str): Key pressed input for movement logic.
        """
        super().__init__(key_pressed)
        self.key_pressed = key_pressed
        self.segments = []
        self.create_snake()

    def create_snake(self):
        """
        Create the initial snake with predefined starting positions.
        Each segment is a Turtle object shaped as a square.
        """
        for position in STARTING_POSITIONS:
            seg = Turtle()
            seg.speed(0)
            seg.shape("square")
            seg.color("green")
            seg.penup()
            seg.showturtle()
            seg.goto(position)
            self.segments.append(seg)
        self.segments[0].direction = "stop"

    def move(self):
        """
        Move the snake forward by updating each segment's position 
        to follow the one in front, then moving the head forward.
        """
        for seg_num in range(len(self.segments) - 1, 0, -1):
            new_x = self.segments[seg_num - 1].xcor() 
            new_y = self.segments[seg_num - 1].ycor()
            self.segments[seg_num].goto(new_x, new_y)
        self.segments[0].forward(MOVE_DISTANCE)
        self.segments[0].speed(0)

    def wrap_around(self):
        """
        Wrap around the snake head when it goes out of bounds.
        Enables the snake to pass through walls and appear on the opposite side.
        """
        head = self.segments[0]
        x = head.xcor()
        y = head.ycor()
        if x > 290:
            head.goto(-290, y)
        elif x < -290:
            head.goto(290, y)
        if y > 290:
            head.goto(head.xcor(), -290)
        elif y < -290:
            head.goto(head.xcor(), 290)
        
        # Alternative approach (unstable):
        # if head.xcor() > 290 or head.xcor() < -290:
        #     head.setx(-head.xcor())
        # if head.ycor() > 290 or head.ycor() < -290:
        #     head.sety(-head.ycor())

    def update_colors(self):
        """
        Update snake segment colors to create a rainbow effect.
        Colors cycle through the RAINBOW_COLORS list.
        """
        for i, segment in enumerate(self.segments):
            color_index = i % len(RAINBOW_COLORS)
            segment.color(RAINBOW_COLORS[color_index])

    def up(self):
        """Change snake head direction to up (90°), unless currently moving down."""
        if self.segments[0].heading() != 270:
            self.segments[0].setheading(90)

    def down(self):
        """Change snake head direction to down (270°), unless currently moving up."""
        if self.segments[0].heading() != 90:
            self.segments[0].setheading(270)

    def left(self):
        """Change snake head direction to left (180°), unless currently moving right."""
        if self.segments[0].heading() != 0:
            self.segments[0].setheading(180)
 
    def right(self):
        """Change snake head direction to right (0°), unless currently moving left."""
        if self.segments[0].heading() != 180:
            self.segments[0].setheading(0)

    def up_right(self): # north_east
        """Change snake head direction to diagonally up-right (45°)."""
        if self.segments[0].heading() != 225:
            self.segments[0].setheading(45)
    
    def up_left(self): # north_west
        """Change snake head direction to diagonally up-left (135°)."""
        if self.segments[0].heading() != 315:
            self.segments[0].setheading(135)
    
    def down_right(self): # south_east
        """Change snake head direction to diagonally down-right (315°)."""
        if self.segments[0].heading() != 135:
            self.segments[0].setheading(315)
    
    def down_left(self): # south_west
        """Change snake head direction to diagonally down-left (225°)."""
        if self.segments[0].heading() != 45:
            self.segments[0].setheading(225)

    def extend(self):
        """
        Extend the snake by adding a new segment 
        at the position of the last segment.
        """
        self.add_segment(self.segments[-1].position())

    def add_segment(self, position):
        """
        Add a new segment to the snake at the given position.
        
        Args:
            position (tuple): Coordinates (x, y) for the new segment.
        """
        new_segment = Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("green")
        new_segment.penup()
        new_segment.goto(position)
        self.segments.append(new_segment)
        self.update_colors()  # Update colors after adding segment

    def reset_snake(self):
        """
        Reset the snake to its initial state.
        Moves all current segments off-screen, clears them, 
        and recreates the starting snake.
        """
        for seg in self.segments:
            seg.goto(1000, 1000)  # Move off screen
            seg.hideturtle()
        self.segments.clear()
        self.create_snake()

    def shrink(self):
        """
        Shrink the snake by removing the last segment.
        Used for poison food mechanics. Ensures at least 3 segments remain.
        """
        if len(self.segments) > 3:  # Keep at least 3 segments
            last_seg = self.segments.pop()
            last_seg.goto(1000, 1000)
            last_seg.hideturtle()