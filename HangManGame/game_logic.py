import random

class Game_Logic:
    def __init__(self):
        self.Word=random.choice(["python","object","laptop","system"])
       
        self.Failed_Trails_Counter=0
        self.Wrong_Characters=[]
        self.Gussed_characters=[]
    def check_Character(self,ch):
        f=True
        for i in range(0,len(self.Word)) :
            if ch==self.Word[i]:
                f=False
                self.Gussed_characters.append(i)
        if f: 
            self.Failed_Trails_Counter+=1
            self.Wrong_Characters.append(ch)
            return False
        return  True
    def Is_Succeddfully_Compeleted(self):
        return len(self.Gussed_characters)==6
    def Game_Lost(self):
        return self.Failed_Trails_Counter==6
    
                  




