import random
class GameLogic:
    def __init__(self):
        self.Grid=[[""]*3 for _ in range(3)]
    def Is_Empty_Cell(self,i,j):
        return self.Grid[i][j]=="" 
    
    def Get_Empty_Cells(self):
        Empty_Cells=[] 
        for i in range(0,3):
            for j in range(0,3):
                if self.Is_Empty_Cell(i,j):
                    Empty_Cells.append((i,j))
        return Empty_Cells        

    def Get_Random_Empty_Cell(self):
        return random.choice(self.Get_Empty_Cells())
    
    def Check_Winner(self,Character):
        F=bool()
       
        for i in range(0,3):
            F=True  
            for j in range(0,3):
                if self.Grid[i][j]!=Character:
                    F=False
                    break
            if F:
                return Character
        for i in range(0,3):
            F=True  
            for j in range(0,3):
                if self.Grid[j][i]!=Character:
                    F=False
                    break
            if F:
                return Character    
        F=True    
        for i,j in [(0,0),(1,1),(2,2)]:
            if self.Grid[i][j]!=Character:
                F=False
                break
        if F:
            return Character
                
        F=True
        for i,j in [(0,2),(1,1),(2,0)]:
            if self.Grid[i][j]!=Character:
                F=False
                break
        if F:
            return Character
                
        return "#"    


           

            





           

    
