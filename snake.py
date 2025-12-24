from turtle import Turtle

X_POSITIONS = [0, -20, -40]
INITIAL_POSITIONS = [(0,0),(-20,0),(-40,0)]
MOVE_DISTANCE = 20
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0
class Snake(Turtle):

    def __init__(self):
        self.segments = []
        self.create_snake()
        self.head = self.segments[0]

    def create_snake(self):
        for initial_positions in range(0, len(INITIAL_POSITIONS)):
            self.add_segments(INITIAL_POSITIONS[initial_positions])

    def add_segments(self,positions):
            new_turtle = Turtle(shape='square')
            new_turtle.penup()
            new_turtle.color('lime green')
            new_turtle.setposition(positions)
            self.segments.append(new_turtle)

    def reset_snake(self):
        for seg in self.segments:
            seg.goto(1000,1000)
        self.segments.clear()
        self.create_snake()
        self.head = self.segments[0]

    def extend_snake(self):
        self.add_segments(self.segments[-1].position())

    def move(self):
        for seg_num in range(len(self.segments) - 1, 0, -1):
            new_x = self.segments[seg_num - 1].xcor()
            new_y = self.segments[seg_num - 1].ycor()
            self.segments[seg_num].goto(new_x, new_y)
        self.head.forward(MOVE_DISTANCE)


    def up(self):
        # for seg in self.segments:
        #     seg.setheading(90)
        if self.head.heading() != DOWN:
            self.head.setheading(UP)
    def down(self):
        # for seg in self.segments:
        #     seg.setheading(270)
        if self.head.heading() != UP:
            self.head.setheading(DOWN)
    def left(self):
        # for seg in self.segments:
        #     seg.setheading(180)
        if self.head.heading() !=RIGHT:
            self.head.setheading(LEFT)
    def right(self):
        # for seg in self.segments:
        #     seg.setheading(0)
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)

