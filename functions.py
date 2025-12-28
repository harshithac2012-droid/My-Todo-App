FILEPATH = "todos.txt"

def get_todos(filepath=FILEPATH):
    """Return the list of todos from filepath.

    If the file does not exist, return an empty list instead of raising.
    """
    try:
        with open(filepath, 'r') as file_local:
            todos_local = file_local.readlines()
    except FileNotFoundError:
        todos_local = []
    return todos_local

def write_todos(todos_arg,filepath=FILEPATH):
    with open(filepath,'w') as file:
        file.writelines(todos_arg)
