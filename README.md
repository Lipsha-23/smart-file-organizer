# Smart File Organizer (Python)

## Overview

Smart File Organizer is a Python automation script that automatically organizes files in a folder into categorized directories based on their file extensions.

For example, image files are moved to an **Images** folder, videos to **Videos**, documents to **Documents**, and so on. Files that do not match any predefined category are placed in an **Others** folder.

This helps keep folders like **Downloads** clean and organized.

---

## Features

* Automatically categorizes files based on file extensions
* Creates folders if they do not already exist
* Handles unknown file types using an **Others** folder
* Simple and lightweight Python automation script

---

## Technologies Used

* Python
* os module
* shutil module

---

## File Categories

| Category  | Extensions              |
| --------- | ----------------------- |
| Images    | .jpg, .jpeg, .png, .gif |
| Videos    | .mp4, .mkv, .mov        |
| Documents | .docx, .txt             |
| PDFs      | .pdf                    |
| Code      | .py, .java, .js, .cpp   |

---

## Project Structure

smart-file-organizer/
│
├── organizer.py
├── README.md
└── requirements.txt

---

## How to Run

1. Clone the repository

git clone https://github.com/YOUR_USERNAME/smart-file-organizer.git

2. Navigate to the project folder

cd smart-file-organizer

3. Run the script

python organizer.py

4. Enter the folder path you want to organize

Example:

Enter the folder path to organize:
C:\Users\YourName\Downloads

---

## Example

Before running the script:

Downloads/
photo.jpg
video.mp4
notes.pdf

After running the script:

Downloads/
Images/photo.jpg
Videos/video.mp4
PDFs/notes.pdf

---

## Future Improvements

* Real-time file monitoring using watchdog
* Command-line arguments for folder selection
* Logging system for tracking moved files

---

## Author

Lipsha
