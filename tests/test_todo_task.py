from lib.todo_task import Todo
import pytest

"""
When a todo is created with a task
The task is shown in the task property
"""
def test_initally_sets_todo_task_property():
    todo_1 = Todo("Take the bins out")
    assert todo_1.task == "Take the bins out"

"""
When a todo is created with a task
The complete property is initially set to False (incomple)
"""
def test_initally_sets_todo_complete_property():
    todo_1 = Todo("Take the bins out")
    assert todo_1.complete == False

"""
When a todo is made with a task
And we mark it as complete
The complete propertty is changed to True
"""
def test_mark_todo_complete():
    todo_1 = Todo("Take the bins out")
    todo_1.mark_complete()
    assert todo_1.complete == True

"""
When the todo is constructed with an incorrect
argument type (not string).
An TypeError is thrown
"""
def test_todo_initialisation_error_thrown_when_passed_non_string_task():
    with pytest.raises(TypeError) as error:
        todo_1 = Todo(["Eat lunch"])
    assert str(error.value) == 'The todo task must be a string: "Eat lunch"'

"""
When ToDo is passed an empty string
It throws an error
"""
    
def test_todo_throws_error_with_empty_string_todo_task():
    with pytest.raises(ValueError) as error:
        Todo("")
    assert str(error.value) == "The todo task cannot be an empty string!"

"""
When ToDo is passed an empty string with white space
It throws an error

"""

def test_todo_throws_error_with_empty_string_and_whitespace_todo_task():
    with pytest.raises(ValueError) as error:
        Todo("    ")
    assert str(error.value) == "The todo task cannot be an empty string!"