class TodoList:
    def __init__(self):
        self._todos = []

    def add(self, todo):
        return self._todos.append(todo)

    def incomplete(self):
        return [entry for entry in self._todos if entry.complete == False]

    def complete(self):
        return [entry for entry in self._todos if entry.complete == True]
        

    def give_up(self):
        for entry in self._todos:
            if not entry.complete: entry.complete = True
                

        
