from datetime import datetime
from task import Task

class File_Handler:
    Tasks_Path = "Files/Tasks.txt"

    @staticmethod
    def Load_Taak_Data_From_File(path):
        Task_Data = []

        try:
            with open(path, "r") as f:
                for line in f:
                    line = line.strip()
                    if not line:
                        continue

                    data = line.split("#")
                    if len(data) < 4:
                        continue

                    Task_Data.append(
                        Task(
                            int(data[0]),
                            data[1],
                            datetime.strptime(data[2], "%Y-%m-%d").date(),
                            data[3]
                        )
                    )
        except FileNotFoundError:
            pass

        return Task_Data

    @staticmethod
    def Add_Line_To_File(path, Line):
        with open(path, "a") as f:
            f.write(Line + "\n")

    @staticmethod
    def Rewrite_File(path, Data):
        with open(path, "w") as f:
            for element in Data:
                f.write(str(element) + "\n")