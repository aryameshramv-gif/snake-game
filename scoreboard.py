from turtle import Turtle

ALIGN = 'center'
FONT = 'Courier', 22, 'normal'
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        with open('data.txt') as file:
             self.high_score = int(file.read())
        self.color('white')
        self.penup()
        self.hideturtle()
        self.setposition(0, 270)
        self.update_score()


    def update_score(self):
        self.clear()
        self.write(f"Score = {self.score}, High Score = {self.high_score}", align=ALIGN, font=(FONT))

    def reset_score(self):
        if self.score > self.high_score:
            self.high_score = self.score
            with open('data.txt',mode='w') as file:
                file.write(str(self.high_score))
        self.score = 0
        self.update_score()

    # def game_over(self):
    #     self.setposition(0,0)
    #     self.write("GAME OVER", align=ALIGN, font=(FONT))

    def increase_score(self):
        self.score += 1

        self.update_score()

