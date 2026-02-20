from gamelogic import GameLogic
import random
class GameUI:
    def __init__(self):
        self.logic=GameLogic()

    def Print_Grid(self):
        print("----------------") 
        for i in range(0,3) :
            print(end="|")
            for j in range(0,3):
                if self.logic.Is_Empty_Cell(i,j):
                    print("    ",end="|")
                else:
                    print(f" {self.logic.Grid[i][j]}  ",end="|")
            print("\n----------------")


    def Get_input(self) :
        x=-1
        while True:
          x=int(input("Enter Row Number [1:3] : "))-1
          y=int(input("Enter Column Number [1:3] : "))-1
          if self.logic.Is_Empty_Cell(x,y):
              return (x,y)
             
          print("This Cell Is Not Empty")


    def FillCell(self,i,j,symbol):
        self.logic.Grid[i][j] =symbol

    def Computer_Choice(self,symbol):
        i,j=self.logic.Get_Random_Empty_Cell()
        self.logic.Grid[i][j]=symbol

    def Get_Winner(self):
        if(self.logic.Check_Winner("X")=="X"):
            return "X" 
        if(self.logic.Check_Winner("O")=="O"):
            return "O"
        return "#"
    

    def Is_There_aWinner(self):
        return self.Get_Winner()!="#"
    def Get_Symbols(self):
        user_input=input("Entre your Symbol [X/O]: ").upper()
        if user_input=="X":
            return("X","O") 
        elif user_input=="O":
            return ("O","X")
        else:
            print(f"Your Symbol : X")
            return("X","O") 
           
    def Get_Computer_Choice(self,computer):
        x,y=self.logic.Get_Random_Empty_Cell()
        self.FillCell(x,y,computer)


        
    def Start(self):
        user,computer=self.Get_Symbols()
        role=random.randint(0,1) # 1 for Player 0 for Computer
        while len(self.logic.Get_Empty_Cells())>0 :
            if role==0:
                self.Get_Computer_Choice(computer)
                if self.Is_There_aWinner() or len(self.logic.Get_Empty_Cells())==0 :
                    break       
            self.Print_Grid() 
            x,y=self.Get_input()
            self.FillCell(x,y,user)
            if self.Is_There_aWinner() or len(self.logic.Get_Empty_Cells())==0 :
                    break
            if role==1:
                self.Get_Computer_Choice(computer)
                if self.Is_There_aWinner() or len(self.logic.Get_Empty_Cells())==0 :
                    break    
        self.Print_Grid()    
        winner=self.Get_Winner()
        print("\n\n----------------") 
        if winner==user:
            print("      You Won")  
        elif winner==computer:
            print("      You Lost")  
        else:
            print("      Draw") 
        print("----------------")         






