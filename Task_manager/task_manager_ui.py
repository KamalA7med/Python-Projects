import os
import datetime
from task_manager import Task_Manager
from task import Task
from file_handler import File_Handler

class Task_Manger_UI:
    def __init__(self):
        self.Task_Manger = Task_Manager()

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')
       
    def print_Task(self, task):
      if task:
        
        print(f"{task.Id:<8} | {task.Details:<20} | {task.Date:<25} | {task.Deadline:<15}")

    def Print_Tasks(self):
      if not self.Task_Manger.Tasks:
         print("No tasks available.")
         return

      print("-" * 70)
    # Header with same widths
      print(f"{'ID':<8} | {'Details':<20} | {'Created Date':<25} | {'Deadline':<15}")
      print("-" * 70)

      for task in self.Task_Manger.Tasks:
        self.print_Task(task)
        print("-" * 70)

    def Implement_Choice(self, choice):
        if choice == 1:
            self.Print_Tasks()
        elif choice == 2:
            self.Compelete_Task_Screen()
        elif choice == 3:
            self.Update_Task_Screen()
        elif choice == 4:
            self.Delte_Task_Screen()
        elif choice == 5:
            self.Add_Task_Screen()

    def Print_Main_Screen(self):
        while True:
            print("----------------------------")
            print("[1] Print Tasks")
            print("[2] Complete Task")
            print("[3] Update Task")
            print("[4] Delete Task")
            print("[5] Add Task")
            print("[6] Exit")
            print("----------------------------")

            choice = int(input("Enter Your Choice : "))

            if choice == 6:
                break

            self.Implement_Choice(choice)
            input("Press Enter To Continue...")

    def Read_Task(self):
        Id = self.Task_Manger.Get_Valid_ID()
        Details = input("Enter Task Details : ")
        date = datetime.date.today()
        deadline = input("Enter The Deadline : ")
        return Task(Id, Details, date, deadline)

    def Print_Header(self, header):
        print("-------------------------")
        print(f"      {header}")
        print("-------------------------")

    def Add_Task_Screen(self):
        self.Print_Header("Add Task")
        task = self.Read_Task()
        self.Task_Manger.Add_Task(task)
        File_Handler.Add_Line_To_File(File_Handler.Tasks_Path, str(task))

    
    def Update_Task_Screen(self):
        self.Print_Header("Update Task")
        id = int(input("Enter Task Id : "))
        task = self.Task_Manger.Get_Task_by_Id(id)

        if not task:
            print("Task not found.")
            return

        self.print_Task(task)

        task.Details = input("Enter Details : ")
        task.Deadline = input("Enter Deadline : ")

        self.Task_Manger.Upadate_task(task)
        File_Handler.Rewrite_File(File_Handler.Tasks_Path, self.Task_Manger.Tasks)

    def Delete_Task(self):
        id = int(input("Enter Task Id : "))
        task = self.Task_Manger.Get_Task_by_Id(id)
        if not task:
            print("Task not found.")
            return
        self.print_Task(task)
        answer = input("Would you like to Continue ? [Y/N]: ").upper()
        if answer == "Y":
            self.Task_Manger.Delete_Task(id)
            File_Handler.Rewrite_File(File_Handler.Tasks_Path, self.Task_Manger.Tasks)
            print("The operation Was Completed ")
        else:
            print("The Operation Was Canceled")

    def Compelete_Task_Screen(self):
        self.Print_Header("Complete Task")
        self.Delete_Task()
    def Delte_Task_Screen(self):
        self.Print_Header("Deelte Task")
        self.Delete_Task()  