from lib.todo_list import TodoList

"""
The incompelete todo list is intialised to empty
"""
def test_todo_incomplete_list_initially_empty():
    todo_list = TodoList()
    assert todo_list.incomplete() == []

"""
The compelete todo list is intialised to empty
"""
def test_todo_complete_list_initially_empty():
    todo_list = TodoList()
    assert todo_list.complete() == []