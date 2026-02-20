from game_logic import Game_Logic
from colorama import Fore, Style, init
class Game_Ui:
    def __init__(self):
        self.Game=Game_Logic()
    def Print_Word(self):
       
        for i in range(0,len(self.Game.Word)):
            if i in self.Game.Gussed_characters:
               print(Fore.GREEN+self.Game.Word[i],end=" ")
            else:
                print(Style.RESET_ALL+"_",end=" ")
        print(Style.RESET_ALL)       
    def Print_Hangman_stage(self,failed_trails):
        stage=stages = [
"""
  +---+
  |   |
      |
      |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
      |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========
""",
"""
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========
"""
]
        return stage[failed_trails]
    def Print_Wrong_Characters(self):
        for ch in self.Game.Wrong_Characters:
            print(Fore.RED+ch,end=" ")
        print(Style.RESET_ALL)
    def Print_Game_Header(self):
        print("-------------------------------------------------")
        print("Welcom To The Hang man Game ")
        print(self.Print_Hangman_stage(6))
        print("Save him before being Hanged  ")
        print("-------------------------------------------------")
    def Check_Character(self,ch):
         
         Suuceddfull_trial=self.Game.check_Character(ch)
         if Suuceddfull_trial:
             print("Good Pick ")
         else:
             print("Wrong Pick ")
             print(self.Print_Hangman_stage(self.Game.Failed_Trails_Counter))

    def Is_Succeddfully_Compeleted(self):
        if len(self.Game.Gussed_characters)==6:
            print("You Saved The Man :-)")
            return True
        return False
    def Game_Lost(self):
        if self.Game.Failed_Trails_Counter==6:
            print("You Lost \n End of the Game ")
           
            return True
        return False
                 
                 
             
             




            






            

    