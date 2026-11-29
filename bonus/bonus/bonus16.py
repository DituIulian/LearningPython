import FreeSimpleGUI as sg
from zip_creator import make_archive

label1 = sg.Text("Select file to compress: ")
input1 = sg.Input()
chose_button1 = sg.FilesBrowse("Choose", key="files")

label2 = sg.Text("Select destination folder:")
input2 = sg.Input()
chose_button2 = sg.FolderBrowse("Choose", key="folder")

compress_button = sg.Button("Compress")
output_label = sg.Text(key="output", text_color="green")

window = sg.Window("Compress Files",
                   [[label1, input1, chose_button1],
                    [label2, input2, chose_button2],
                    [compress_button, output_label]])

while True:
    events, values = window.read()

    if events == sg.WIN_CLOSED:
        break

    if events == "Compress":
        print(events, values)
        filepaths = values["files"].split(";")
        folder = values["folder"]
        make_archive(filepaths, folder)
        window["output"].update(value="Files Compressed!")


print("Loop finished!")
window.close()
print("Window closed!")