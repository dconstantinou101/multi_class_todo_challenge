from lib.todo_list import TodoList
from lib.todo_task import Todo
import pytest

"""
When I add a todo task
It will be reflected in the incomplete todo list
"""
def test_adds_todo_and_lists_incomplete_todos():
    todo_list = TodoList()
    todo_1 = Todo("Call tht dentist")
    todo_list.add(todo_1)
    assert todo_list.incomplete() == [todo_1]


"""
When I add multiple todo tasks
It will be reflected in the todo incomplete list
"""
def test_add_multiple_todos_and_lists_all_as_incomplete():
    todo_list = TodoList()
    todo_1 = Todo("Call tht dentist")
    todo_2 = Todo("Take the bins out")
    todo_3 = Todo("Water the plants")
    todo_list.add(todo_1)
    todo_list.add(todo_2)
    todo_list.add(todo_3)
    assert todo_list.incomplete() == [todo_1, todo_2, todo_3]

"""
When I add a todo task
It will not be included in the completed todo list
"""

def test_adds_a_todo_and_lists_completed_todos():
    todo_list = TodoList()
    todo_1 = Todo("Call tht dentist")
    todo_list.add(todo_1)
    assert todo_list.complete() == []

"""
When I add multiple todo's
And mark one as complete
It is not included in the incomplete list
"""
def test_changing_a_todo_to_completed_not_in_incomplete_list():
    todo_list = TodoList()
    todo_1 = Todo("Call tht dentist")
    todo_2 = Todo("Take the bins out")
    todo_3 = Todo("Water the plants")
    todo_list.add(todo_1)
    todo_list.add(todo_2)
    todo_list.add(todo_3)

    todo_1.mark_complete()
    assert todo_list.incomplete() == [todo_2, todo_3]
"""
When I add multiple todo's
And mark one as complete
It is included in the complete list
"""
def test_changing_a_todo_to_completed_shows_in_complete_list():
    todo_list = TodoList()
    todo_1 = Todo("Call tht dentist")
    todo_2 = Todo("Take the bins out")
    todo_3 = Todo("Water the plants")
    todo_list.add(todo_1)
    todo_list.add(todo_2)
    todo_list.add(todo_3)

    todo_1.mark_complete()
    assert todo_list.complete() == [todo_1]

"""
When I mark all todo tasks as complete
The incomplete tasks list is empty 

"""
def test_mark_all_todos_as_complete_returns_empty_incomplete_list():
    todo_list = TodoList()
    todo_1 = Todo("Call tht dentist")
    todo_2 = Todo("Take the bins out")
    todo_3 = Todo("Water the plants")
    todo_list.add(todo_1)
    todo_list.add(todo_2)
    todo_list.add(todo_3)

    todo_list.give_up()
    assert todo_list.incomplete() == []

"""
When I mark all todo tasks as complete
All todo tasks are shown in the completed list 

"""
def test_mark_all_todos_as_complete_all_in_complete_list():
    todo_list = TodoList()
    todo_1 = Todo("Call tht dentist")
    todo_2 = Todo("Take the bins out")
    todo_3 = Todo("Water the plants")
    todo_list.add(todo_1)
    todo_list.add(todo_2)
    todo_list.add(todo_3)

    todo_list.give_up()
    assert todo_list.complete() == [todo_1, todo_2, todo_3]

"""
Given an empty todo list 
Calling #give_up() to mark all entries as complete
does not cause an error for complete or incomplete lists
"""
def test_give_up_on_empty_todo_list():
    todo_list = TodoList()
    todo_list.give_up()
    assert todo_list.incomplete() == []
    assert todo_list.complete() == []

###Validation tests

"""
When #add(todo) is passed
a todo that is not a todo object
it throws an error
"""
def test_add_errors_for_non_todo_type_0bject():
    todo_list = TodoList()
    with pytest.raises(TypeError) as error:
        todo_list.add("non todo object")
    assert str(error.value) == "todo must be a todo instance"
