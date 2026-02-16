# {{PROBLEM}} Multi-Class Planned Design Recipe

## 1. Describe the Problem

_Put or write the user story here. Add any clarifying notes you might have._

As a user
So that I can keep track of my tasks
I want to be able to add todo tasks and see a list of them

As a user
So that I can view tasks to complete
I want to be able to mark tasks as complete and be able to view tasks to be completed

As a user
so that I can dismiss all incomplete tasks
I want to be able to mark all tasks as complete

#nouns
task
list of tasks



#verbs
add todo tasks
see a list todos
mark as complete
mark all tasks complete


## 2. Design the Class System

_Consider diagramming out the classes and their relationships. Take care to
focus on the details you see as important, not everything. The diagram below
uses asciiflow.com but you could also use excalidraw.com, draw.io, or miro.com_

```
                                                   
                                                  
                                                  
         ┌───────────────────────┐                
         │                       │                
         │  ToDoList             │                
         │                       │                
         │  - add(task)          │                
         │  - incomplete()       │                
         │  - complete()         │                
         │  - give_up()          │                
         │                       │                
         └─────────┬─────────────┘                
                   │                              
                   │                              
                   │                              
                   ▼                              
         ┌─────────────────────────┐              
         │ ToDo                    │              
         │                         │              
         │ - Initialise(task)      │              
         │   public properties:    │              
         │    - task               │              
         │    - complete           │              
         │ - mark_complete()       │              
         └─────────────────────────┘              
                                                  
                                                  
                                                  
                                                  
                                                   
                                    
                                    
                                    
                                    
```

_Also design the interface of each class in more detail._

```python
class TodoList:
    def __init__(self):
        pass

    def add(self, todo):
        # Parameters:
        #   todo: an instance of Todo
        # Returns:
        #   Nothing
        # Side-effects:
        #   Adds the todo to the list of todos
        pass

    def incomplete(self):
        # Returns:
        #   A list of Todo instances representing the todos that are not complete
        pass

    def complete(self):
        # Returns:
        #   A list of Todo instances representing the todos that are complete
        pass

    def give_up(self):
        # Returns:
        #   Nothing
        # Side-effects:
        #   Marks all todos as complete
        pass


class Todo:
    # Public Properties:
    #   task: a string representing the task to be done
    #   complete: a boolean representing whether the task is complete

    def __init__(self, task):
        # Parameters:
        #   task: a string representing the task to be done
        # Side-effects:
        #   Sets the task property
        #   Sets the complete property to False
        pass

    def mark_complete(self):
        # Returns:
        #   Nothing
        # Side-effects:
        #   Sets the complete property to True
        pass

```

## 3. Create Examples as Integration Tests

_Create examples of the classes being used together in different situations and
combinations that reflect the ways in which the system will be used._

```python
# Integration tests


"""
[1] When I add a todo task
It will be reflected in the todo list
"""
todo_list = TodoList()
todo_1 = Todo("Call tht dentist")
todo_list.add(todo_1)
todo_list.incomplete() #=> [todo_1]

"""
[2] When I add multiple todo tasks
It will be reflected in the todo list
"""
todo_list = TodoList()
todo_1 = Todo("Call tht dentist")
todo_2 = Todo("Take the bins out")
todo_3 = Todo("Water the plants")
todo_list.add(todo_1)
todo_list.add(todo_2)
todo_list.add(todo_3)
todo_list.incomplete() #=> [todo_1, todo_2, todo_3]

"""
[3] When I add a todo task
It will not be included in the completed todo list
"""
todo_list = TodoList()
todo_1 = Todo("Call tht dentist")
todo_list.add(todo_1)
todo_list.complete() == []

"""
[4] When I add multiple todo's
And mark one as complete
It is not listed in the incomplete list
"""
todo_list = TodoList()
todo_1 = Todo("Call tht dentist")
todo_2 = Todo("Take the bins out")
todo_3 = Todo("Water the plants")
todo_list.add(todo_1)
todo_list.add(todo_2)
todo_list.add(todo_3)

todo_1.complete
todo_list.incomplete() #=> [todo_2, todo_3]

"""
When I add multiple todo's
And mark one as complete
It is listed in the complete list
"""
todo_list = ToDoList()
todo_1 = ToDo("Call tht dentist")
todo_2 = ToDo("Take the bins out")
todo_3 = ToDo("Water the plants")
todo_list.add(todo_1)
todo_list.add(todo_2)
todo_list.add(todo_3)

todo_list_1.complete
todo_list.list_complete() #=> [todo_1]

"""
When I mark all todo tasks as complete
The incomplete tasks list is empty 

"""
todo_list = ToDoList()
todo_1 = ToDo("Call tht dentist")
todo_2 = ToDo("Take the bins out")
todo_3 = ToDo("Water the plants")
todo_list.add(todo_1)
todo_list.add(todo_2)
todo_list.add(todo_3)

todo_list.give_up()
todo_list.list_incomplete() #=> []

"""
When I mark all todo tasks as complete
All todo tasks are in the completed list 

"""
todo_list = ToDoList()
todo_1 = ToDo("Call tht dentist")
todo_2 = ToDo("Take the bins out")
todo_3 = ToDo("Water the plants")
todo_list.add(todo_1)
todo_list.add(todo_2)
todo_list.add(todo_3)

todo_list_1.complete
todo_list.list_completed() #=> []

"""
Given an empty todo list 
Calling #give_up() to mark all entries as complete
does not cause an error for complete or incomplete lists
"""

todo_list = TodoList()
todo_list.give_up()
todo_list.incomplete() #=> []
todo_list.complete() #=> []

#Validation tests

"""
When #add(todo) is passed
a todo that is not a todo object
it throws an error
"""

todo_list = todoList()
todo_list.add("non todo object")
#=> Error: "todo must be a todo instance"


```

## 4. Create Examples as Unit Tests

_Create examples, where appropriate, of the behaviour of each relevant class at
a more granular level of detail._

```python
# ToDoList unit Tests
"""
The incompelete todo list is intialised to empty
"""

todo_list = ToDoList()
todo_list.incomplete() #=> []

"""
The compelete todo list is intialised to empty
"""

todo_list = TodoList()
todo_list.complete() #=> []

# ToDo task Unit Test

"""
When a todo is created with a task
The task is shown in the task property
"""
todo_1 = Todo add("Take the bins out")
todo_1.task == "Take the bins out"

"""
When a todo is created with a task
The complete property is initally set to False 
"""

todo_1 = Todo("Take the bins out")
todo_1.complete == False


"""
When a todo is made with a task
And we mark it as complete
It is complete
"""
todo_1 = Todo("Take the bins out")
todo_1.mark_complete()
todo_1.complete #=> True

"""
When the todo is constructed with an incorrect
argument type (not string).
An TypeError is thrown
"""
todo_1 = Todo(Eat_lunch)
#=> error: 'The todo task must be a string: "Eat lunch"

"""
When ToDo is passed an empty string
It throws an error
"""
Todo("")
#=>error: "The todo task cannot be an empty string!"

"""
When ToDo is passed an empty string with whitespace
It throws an error
"""
Todo("   ")
#=>error: "The todo task cannot be an empty string!"


_Encode each example as a test. You can add to the above list as you go._

## 5. Implement the Behaviour

_After each test you write, follow the test-driving process of red, green,
refactor to implement the behaviour._

