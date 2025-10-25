# 🪨 Rock Paper Scissors Game

A simple Python-based implementation of the classic **Rock, Paper, Scissors** game.  
You can play against the computer, which makes random choices each round.  
The game continues until you decide to quit.

---

## 🧩 Project Structure

```
rock-paper-scissors/
│
├── src/
│   ├── game.py - The main game class
│
├── README.md - This file
```

---

## ⚙️ Requirements

-   Python **3.6+**  
    (Uses f-strings and type hints)

---

## ▶️ Running the Project

-   Clone this repository:

    ```bash
    git clone git@github.com:Neurolla/rock_paper_scissors.git
    cd rock_paper_scissors

     Run the game:

     python game.py

     Follow the on-screen instructions:

         Choose between rock, paper, or scissors

         Type q anytime to quit the game
    ```

## 🧠 Code Overview

Class: RockPaperScissors
Implements:

-   `get_player_choice()` → gets validated input from the user

-   `get_computer_choice()` → random computer choice

-   `decide_winner()` → determines the result

-   `play()` → runs one full game round

💡 Example Output

```text
Enter your choice (['rock', 'paper', 'scissors']): rock
Computer choice: paper
Oh no! The computer won! 😩
Do you want to play again? (enter any key to play, enter q to exit!) q
```

## 👩🏼‍💻 Author

Vida🍀
