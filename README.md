# Day 25 – U.S. States Game

## Overview

This project is an interactive U.S. States guessing game built using Python, Turtle Graphics, and Pandas.

The player has to guess the names of all 50 U.S. states. Whenever the player enters a correct state name, its name appears at the corresponding location on the map.

The game keeps track of the correct guesses and allows the player to type `Exit` to finish the game and save the names of the remaining states into a CSV file.

## Features

- Interactive U.S. map using Turtle Graphics.
- Guess all 50 U.S. states.
- Displays correctly guessed states on the map.
- Tracks the player's score.
- Reads state names and coordinates from a CSV file.
- Saves the remaining unguessed states when the player exits.

## Project Structure

```text
Day-25-US-States-Game/
│
├── main.py
├── 50_states.csv
├── blank_states_img.gif
└── remaining_states.csv (generated when exiting)
```

## How the Project Works

### 1. Creating the Game Screen

The project uses Python's Turtle module to create the game window.

- Sets the window title.
- Configures the screen dimensions.
- Loads the blank U.S. map image.
- Uses the map as the background for the game.

### 2. Loading State Data with Pandas

```python
name_of_states = pd.read_csv("50_states.csv")
all_states_list = name_of_states["state"].to_list()
```

The `read_csv()` function loads the CSV file into a Pandas DataFrame.

The `to_list()` method converts the state column into a Python list.

This makes it easier to check whether the player's answer exists in the list of states.

### 3. Taking User Input

```python
answer_state = screen.textinput(
    title=f"{score}/{len(all_states_list)} Guess the State",
    prompt="What's another State name?"
).title()
```

The `textinput()` method displays a dialog box where the player can enter a state name.

The `title()` string method converts the answer into title case to make matching more consistent.

### 4. Checking Correct Answers

```python
if answer_state in all_states_list:
    score += 1
    correct_guess.append(answer_state)
```

The program checks whether the entered state exists in the list.

If the answer is correct:

- The score increases.
- The guessed state is added to `correct_guess`.
- Its coordinates are retrieved from the DataFrame.

### 5. Extracting Coordinates Using Pandas

```python
x = name_of_states[name_of_states["state"] == answer_state]["x"].to_list()[0]
y = name_of_states[name_of_states["state"] == answer_state]["y"].to_list()[0]
```

This uses Boolean filtering to find the row matching the guessed state.

The program then extracts its X and Y coordinates.

These coordinates determine where the state name should appear on the map.

### 6. Displaying the State Name

```python
timmy = Turtle()
timmy.hideturtle()
timmy.penup()
timmy.goto(x, y)
timmy.write(
    answer_state,
    move=False,
    align="center",
    font=("Arial", 8, "normal")
)
```

A Turtle object is created to write the correct state name at its corresponding map location.

### 7. Saving Remaining States

When the player types `Exit`, the program finds all states that have not been guessed.

```python
remaining_state_name = [
    state for state in all_states_list
    if state not in correct_guess
]
```

This list comprehension filters out the states already present in `correct_guess`.

The remaining states are converted into a Pandas DataFrame and saved using `to_csv()`.

## Python Concepts Used

- Python Turtle Graphics
- Pandas Library
- CSV File Handling
- DataFrame and Series
- `pd.read_csv()`
- `pd.DataFrame()`
- `.to_list()`
- Boolean Filtering
- List Comprehensions
- Python Lists
- Conditional Statements
- While Loops
- String Methods (`title()`)
- File Export using `.to_csv()`
- Coordinate-Based Positioning

## Technologies Used

- Python 3
- Pandas
- Python Turtle Module
- VS Code

## Installation

Install Pandas if it is not already installed:

```bash
pip install pandas
```

## How to Run

1. Clone this repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Open the project folder:

```bash
cd Day-25-US-States-Game
```

3. Run the main file:

```bash
python main.py
```

4. Enter the names of U.S. states in the dialog box.

5. Type `Exit` when you want to finish and save the remaining states.

## What I Learned

Through this project, I learned how to combine Python Turtle Graphics with Pandas to build an interactive application.

I understood how to read CSV files, filter DataFrame rows, extract specific values, convert Pandas Series into Python lists, and export data into a CSV file.

I also learned how list comprehensions can be used to identify missing items efficiently.

---

**Day 25 of 100 Days of Code – Python Bootcamp**