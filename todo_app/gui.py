import functions
import FreeSimpleGUI as sG
import time
import os

if not os.path.exists("todos.txt"):
    with open("todos.txt", "w") as f:
        pass

sG.theme("Dark")

clock = sG.Text("", key="clock")
label = sG.Text("Type in a to-do item")
input_box = sG.InputText(tooltip="Enter a to-do", key="todo")
add_button = sG.Button("Add")
list_box = sG.Listbox(values=functions.get_todos(), key="todos",
                      enable_events=True, size=(45,10))
edit_button = sG.Button("Edit")
complete_button = sG.Button("Complete")
exit_button = sG.Button("Exit")

window = sG.Window("My To-Do App",
                   layout=[[clock],
                        [label],
                        [input_box, add_button],
                        [list_box, edit_button, complete_button],
                        [exit_button]],
                   font=("Helvetica", 18))
while True:
    event, values = window.read(timeout=100)
    window["clock"].update(value=time.strftime("%d-%b-%Y ,%H:%M:%S"))
    match event:
        case "Add":
            todos = functions.get_todos()
            new_todo = values["todo"] + "\n"
            todos.append(new_todo)
            functions.write_todos(todos)
            window["todos"].update(values=todos)
            window["todo"].update(value="")
        case "Edit":
            try:
                todo_to_edit = values["todos"][0]
                new_todo = values["todo"]

                todos = functions.get_todos()
                index = todos.index(todo_to_edit)
                todos[index] = new_todo + "\n"
                functions.write_todos(todos)
                window["todos"].update(values=todos)
            except IndexError:
                sG.popup("Please select a to-do item", font=("Helvetica", 18))
            except ValueError:
                sG.popup("To-do item not found", font=("Helvetica", 18))
        case "Complete":
            try:
                todo_to_complete = values["todos"][0]
                todos = functions.get_todos()
                todos.remove(todo_to_complete)
                functions.write_todos(todos)
                window["todos"].update(values=todos)
                window["todo"].update(value="")
            except IndexError:
                sG.popup("Please select a to-do item", font=("Helvetica", 18))
        case "Exit":
            break
        case "todos":
            window["todo"].update(value=values["todos"][0].strip())
        case sG.WIN_CLOSED:
            break

window.close()
