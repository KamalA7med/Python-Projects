from game_ui import Game_Ui
ui=Game_Ui()
ui.Print_Game_Header()
while True:
    print("-------------------------------")
    print("Word : ",end ="")
    ui.Print_Word()
    print("\nFailed trails : ",end ="")
    ui.Print_Wrong_Characters()
    print("-------------------------------")
    if ui.Is_Succeddfully_Compeleted():
        break
    if ui.Game_Lost():
        break
    ch=input("Enter Character : ")
    ui.Check_Character(ch.lower())
    
   

