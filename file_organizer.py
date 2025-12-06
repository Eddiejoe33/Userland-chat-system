import os
from pathlib import Path
from shutil import move

# Folder to organize (change this if your files are in another folder)
source_folder = Path("/home/userland/Downloads")

# File categories
categories = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx"],
    "Audio": [".mp3", ".wav"],
}

# Create category folders if they don’t exist
for category in categories:
    (source_folder / category).mkdir(exist_ok=True)

# Create "Others" folder
(source_folder / "Others").mkdir(exist_ok=True)

# Organize files
for file in source_folder.iterdir():
    if file.is_file():
        moved = False
        file_ext = file.suffix.lower()

        for category, extensions in categories.items():
            if file_ext in extensions:
                move(str(file), str(source_folder / category / file.name))
                print(f"Moved {file.name} → {category}")
                moved = True
                break

        if not moved:
            move(str(file), str(source_folder / "Others" / file.name))
            print(f"Moved {file.name} → Others")

print("✅ File organization completed successfully!")
