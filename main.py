import turtle
from turtle import Turtle,Screen

screen = Screen()
screen.title("U.S States Game")
screen.setup(height =  500 , width = 730 )
image = "blank_states_img.gif"
screen.addshape(image)

# Python ke turtle module ke andar already ek hidden/default Turtle object hota hai.
turtle.shape(image)
screen.screensize(canvwidth = 725,canvheight = 491)

game_is_on = True
score = 0
import pandas as pd

name_of_states = pd.read_csv("50_states.csv")
all_states_list = name_of_states["state"].to_list()

correct_guess = []

while game_is_on:
    answer_state = screen.textinput(title=f"{score}/{len(all_states_list)}Guess the State", prompt ="What's another State name?").title()

    if answer_state == "exit".title():
        remaining_state_name = [state for state in all_states_list if state not in correct_guess]
        df = pd.DataFrame(remaining_state_name)
        remaining_list = df.to_csv("remain_state.stock_data.json")
        break

    #Guess if the guess is among the 50 states.
    if answer_state in all_states_list:
        score += 1
        correct_guess.append(answer_state)
        x = name_of_states[name_of_states["state"] == answer_state]["x"].to_list()[0]
        y = name_of_states[name_of_states["state"] == answer_state]["y"].to_list()[0]
        # .item() bhi use kr sakte  hai brother. and iloc[0] .

        timmy = Turtle()
        timmy.hideturtle()
        timmy.penup()
        timmy.goto(x,y)
        timmy.write(answer_state, move=False, align="center", font=("Arial", 8, "normal"))


screen.exitonclick()