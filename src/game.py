import random


class RockPaperScissors:
     """
     Main class for the game Rock, Paper, Scissors
     """
     def __init__(self, name):
          self.choices = ['rock', 'paper', 'scissors']
          self.name = name
          
     def get_player_choice(self) -> str:
          """Method to get the user's choice.

          :return: User's choice as a string
          """
          user_choice = input(f"Enter your choice ({self.choices}): ")
          if user_choice.lower() in self.choices:
               return user_choice.lower()
          
          print(f"Invalid choice, you must select from {self.choices}.")
          return self.get_player_choice()
     
     def get_computer_choice(self) -> str:
          """Method to select the computer's choice.

          :return: Computer's choice as a string
          """
          return random.choice(self.choices)
     
     def decide_winner(self, user_choice: str, computer_choice: str) -> str:
          """Method to decide game winner based on the rules.

          :param user_choice: The user's choice
          :param computer_choice: The computer's choice
          :return: Game outcome as a string
          """
          if user_choice == computer_choice:
               return "It's a Tie!"
          
          win_combinations = [('rock', 'scissors'), ('paper', 'rock'), ('scissors', 'paper')]
          for win_comb in win_combinations:
               if (user_choice == win_comb[0]) & (computer_choice == win_comb[1]):
                    return "Congratulations! You won🏆"
               
          return "Oh no! The computar won! 😩"
     
     def play(self):
          """Main method to play Rock, Paper, Scissors
          """
          user_choice = self.get_player_choice()
          computer_choice = self.get_computer_choice()
          print(f'Computer choice: {computer_choice}')
          print(self.decide_winner(user_choice, computer_choice))
         

if __name__ == "__main__":
     game = RockPaperScissors("Vida")

     while True:
          game.play()
          
          continue_game = input("Do you want to play again? (enter any key to play, enter q to exit!)")
          if continue_game.lower() == 'q':
               break