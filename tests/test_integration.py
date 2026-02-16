from lib.todo_list import TodoList
from lib.todo_task import Todo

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
[4] When I add multiple todo's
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