from file_handler import File_Handler

class Task_Manager:
    def __init__(self):
        self.Tasks = File_Handler.Load_Taak_Data_From_File(File_Handler.Tasks_Path)

    def Upadate_task(self, updated_task):
        for i in range(len(self.Tasks)):
            if self.Tasks[i].Id == updated_task.Id:
                self.Tasks[i] = updated_task
                break

    def Delete_Task(self, Id):
        for index in range(len(self.Tasks)):
            if self.Tasks[index].Id == Id:
                self.Tasks.pop(index)
                break

    def Get_Task_by_Id(self, Id):
        for task in self.Tasks:
            if task.Id == Id:
                return task
        return None

    def Add_Task(self, task):
        self.Tasks.append(task)

    def Get_Valid_ID(self):
        if not self.Tasks:
            return 1
        return self.Tasks[-1].Id + 1