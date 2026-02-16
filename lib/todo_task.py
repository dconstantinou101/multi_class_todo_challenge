class Todo:

    def __init__(self, task):
        if not isinstance(task,str):
            raise TypeError('The todo task must be a string: "Eat lunch"')
        
        if task == "":
            raise ValueError('The todo task cannot be an empty string!')
        
        if task == "    ":
            raise ValueError('The todo task cannot be an empty string!')
        
        self.task = task
        self.complete = False
        

    def mark_complete(self):
        self.complete = True
        