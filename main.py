import os
from organizer import organize_folder

folder_path = input("Enter the folder path you want to organize: ")

if os.path.exists(folder_path) and os.path.isdir(folder_path):
    organize_folder(folder_path)
    print("Files organized successfully!")
else:
    print("The specified path does not exist or is not a folder.")