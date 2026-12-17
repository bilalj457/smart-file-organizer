# Smart File Organizer & Duplicate Finder

A beginner-friendly Python project that organizes files into folders and finds duplicate files using SHA-256 hashing.

## About the Project

I created this project during my 18th week of learning Python.

The purpose of this project is to organize cluttered folders, identify duplicate files, and manage files more efficiently using Python.

## Features

- Organizes files by their extensions.
- Creates folders automatically.
- Sorts images, documents, videos, audio and archives.
- Finds duplicate files using SHA-256 hashing.
- Detects duplicates even when filenames are different.
- Shows a preview before organizing files.
- Moves duplicate copies into a separate folder.
- Provides a simple terminal menu.

## Technologies Used

- Python
- os
- shutil
- hashlib

## Requirements

- Python 3
- No external libraries required.

## How to Run

**1. Clone the repository**

```bash
git clone https://github.com/YOUR-USERNAME/smart-file-organizer.git
```

**2. Open the project folder**

```bash
cd smart-file-organizer
```

**3. Run the program**

```bash
python organizer.py
```

## Example Menu

```text
===== Smart File Organizer =====
Enter folder path: C:\Users\YourName\Downloads

===== Main Menu =====
1. Organize Files
2. Find Duplicate Files
3. Move Duplicate Files
4. Exit

Enter your choice:
```

## Example Organized Folders

```text
Downloads/
│
├── Images/
├── Documents/
├── Videos/
├── Audio/
├── Archives/
├── Others/
└── _Duplicates/
```

## Python Concepts Practiced

- Variables
- Functions
- Dictionaries
- Lists
- While loops
- For loops
- If-else statements
- File handling
- Working with folders
- SHA-256 hashing
- Exception-free basic file operations

## Important Safety Note

Always test this program on a sample folder containing copied files before using it on important personal folders.

The program previews file organization before moving files. Duplicate copies are moved into `_Duplicates` instead of being permanently deleted.

## Future Improvements

- I will try to add an undo option.
- I will add file size information.
- I will try to create a duplicate storage report.
- I will add more file categories.
- I will try to add a graphical user interface.

## Author

Created as part of my Python learning journey — Week 18.