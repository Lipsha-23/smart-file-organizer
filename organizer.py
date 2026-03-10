import os
import shutil

print("📂 Smart File Organizer Started\n")

# Ask user for folder path
folder_path = input("Enter the folder path to organize: ")

# Check if folder exists
if not os.path.exists(folder_path):
    print("❌ The folder path does not exist.")
    exit()

# File categories
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Videos": [".mp4", ".mkv", ".mov"],
    "Documents": [".docx", ".txt"],
    "PDFs": [".pdf"],
    "Code": [".py", ".java", ".js", ".cpp"]
}

files = os.listdir(folder_path)

for file in files:

    file_path = os.path.join(folder_path, file)

    # Skip directories
    if os.path.isdir(file_path):
        continue

    # Extract extension
    file_ext = os.path.splitext(file)[1].lower()

    moved = False

    for category, extensions in file_types.items():

        if file_ext in extensions:

            category_folder = os.path.join(folder_path, category)

            if not os.path.exists(category_folder):
                os.makedirs(category_folder)

            shutil.move(file_path, os.path.join(category_folder, file))

            print(f"✔ {file} moved to {category}")

            moved = True
            break

    # If no category matched
    if not moved:

        other_folder = os.path.join(folder_path, "Others")

        if not os.path.exists(other_folder):
            os.makedirs(other_folder)

        shutil.move(file_path, os.path.join(other_folder, file))

        print(f"✔ {file} moved to Others")

print("\n✅ File organization completed!")