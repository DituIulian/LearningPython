import FreeSimpleGUI as sG
from zip_extractor import extract_archive

sG.theme('DarkBlue')

label1 = sG.Text("Select archive: ")
input1 = sG.Input()
chose_button1 = sG.FileBrowse("Choose", key="archive")

label2 = sG.Text("Select folder:   ")
input2 = sG.Input()
chose_button2 = sG.FolderBrowse("Choose", key="folder")

extract_button = sG.Button("Extract")
output_label = sG.Text(key="output", text_color="green")

window = sG.Window("Archive extractor",
                   [[label1, input1, chose_button1],
                    [label2, input2, chose_button2],
                    [extract_button, output_label]])

while True:
    event, values = window.read()

    if event == sG.WIN_CLOSED:
        break

    print(event, values)
    archive_path = values["archive"]
    dest_dir = values["folder"]
    extract_archive(archive_path, dest_dir)
    window["output"].update(value="Extracted successfully")


window.close()