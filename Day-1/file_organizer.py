import os
import shutil 

folder_path = r"C:\Users\XYZ"

file_types = {
    ".pdf": "PDFs",
    ".jpg": "Images",
    ".png": "Images",
    ".mp3": "Audio",
    ".mp4": "Videos",
    ".txt": "Text Files",
    ".docx": "Documents",
    ".zip": "Archives",
}

for file_name in os.listdir(folder_path):
    file_path = os.path.join(folder_path, file_name)


    if os.path.isfile(file_path):
        ext = os.path.splitext(file_name)[1].lower()

        if ext in file_types:
            target_folder = os.path.join(folder_path, file_types[ext])

            os.makedirs(target_folder, exist_ok=True)

            shutil.move(file_path, os.path.join(target_folder, file_name))
            print(f"Moved: {file_name} to {file_types [ext]}")

print("Done Organizing Files!")
