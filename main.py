import os

def clear_clutter(folder_path, extension):
    if not extension.startswith("."):
        extension = "." + extension

    files = sorted(os.listdir(folder_path))
    count = 1
    for file in files:
        old_path = os.path.join(folder_path, file)

        if not os.path.isfile(old_path):
            continue
            
        if file.lower().endswith(extension.lower()):
            new_name = f"{count}{extension}"
            new_path = os.path.join(folder_path, new_name)

            while os.path.exists(new_path):
                count += 1
                new_name = f"{count}{extension}"
                new_path = os.path.join(folder_path, new_name)

            print(f"Renaming {file} --> {new_name}")
            os.rename(old_path, new_path)
            count += 1



clear_clutter("C:/Users/mrakh/documents/pdf", ".pdf")