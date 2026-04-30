import os
import shutil

target_dir = os.path.expanduser("~/Downloads")

FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx"],
    "Videos": [".mp4", ".mov", ".avi"],
    "Archives": [".zip", ".rar", ".7z"]
}

# 1. Ensure folders exist
for category in FILE_CATEGORIES:
    os.makedirs(os.path.join(target_dir, category), exist_ok=True)

# 2. Look through the folder and move files
for filename in os.listdir(target_dir):
    filepath = os.path.join(target_dir, filename)
    
    # Skip if it's a folder (we only want to move files)
    if os.path.isdir(filepath):
        continue
        
    # Check the extension and move to the right home
    extension = os.path.splitext(filename)[1].lower()
    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            dest_path = os.path.join(target_dir, category, filename)
            shutil.move(filepath, dest_path)
            print(f"Moved: {filename} -> {category}")

print("\n--- Done! Your folder is now organized. ---")

