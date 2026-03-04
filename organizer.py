import os
import shutil

def organize_folder(folder_path):

    categories = {
        "Images": [".jpg", ".png", ".jpeg"],
        "Documents": [".pdf", ".txt", ".docx"],
        "Videos": [".mp4", ".mkv"],
        "Audio": [".mp3", ".wav"]
    }

    counts = {
        "Images": 0,
        "Documents": 0,
        "Videos": 0,
        "Audio": 0,
        "Others": 0
    }

    for file in os.listdir(folder_path):

        file_path = os.path.join(folder_path, file)

        # Skip if it's a folder
        if os.path.isdir(file_path):
            continue

        moved = False

        for folder_name, extensions in categories.items():
            if file.lower().endswith(tuple(extensions)):

                destination_folder = os.path.join(folder_path, folder_name)
                os.makedirs(destination_folder, exist_ok=True)

                shutil.move(file_path, os.path.join(destination_folder, file))

                print(f"Moved: {file} → {folder_name}")
                counts[folder_name] += 1

                moved = True
                break

        if not moved:
            others_folder = os.path.join(folder_path, "Others")
            os.makedirs(others_folder, exist_ok=True)

            shutil.move(file_path, os.path.join(others_folder, file))

            print(f"Moved: {file} → Others")
            counts["Others"] += 1

    print("\nSummary:")
    for category, count in counts.items():
        print(f"{category}: {count}")