from mymath import MyMath
from UI import Calculator_UI

def Implement_Opertion(op):
    m=MyMath()
    ui=Calculator_UI()
     
    if op==1:
        x,y=ui.Read_Two_Numbers()
        Res=m.Sum(x,y)
    elif op==2:
         x,y=ui.Read_Two_Numbers()
         Res=m.Subtract(x,y)
    elif op==4:
         x,y=ui.Read_Two_Numbers()
         Res=m. Divison(x,y)
    elif op==3:
         x,y=ui.Read_Two_Numbers()
         Res=m.Multiplication(x,y)
    elif op==5:
         x,y=ui.Read_Two_Numbers()
         Res=m.moduls1(x,y)
    elif op==6:
         x=int(input("Entre The Base "))
         y=int(input("Entre The Power "))
         Res=m.Power(x,y)
    elif op==7:
         x=ui.Read_Number("Entre The Number : ")
         Res=m.squareroot(x)
    return Res          
         

                   


        
        

ui=Calculator_UI() 

cont=1
while cont:
     option=ui.Show_Options()
     print(f" Result : {Implement_Opertion(option)}")
     print("-----------------------")
     cont=int(input("Would you Like to do another Operation [0/1]:"))
print("End Of the Program")     



     


                  
            
            




            
      

