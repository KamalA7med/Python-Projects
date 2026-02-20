class Task:
    def __init__(self, id, details, date, deadline):
        self.Details = details
        self.Id = id
        self.Date = date
        self.Deadline = deadline

    def __str__(self):
        return f"{self.Id}#{self.Details}#{self.Date}#{self.Deadline}"