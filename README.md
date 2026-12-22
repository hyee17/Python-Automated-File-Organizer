# Python Automated File Organizer

A beginner Python automation project that automatically organises files into folders based on their file extensions.

## Features

- Automatically detects file extensions.
- Categorises images, documents, videos, archives, and spreadsheets.
- Creates category folders automatically.
- Moves files into their respective folders.
- Handles duplicate filenames by renaming files.
- Records activities using Python logging.
- Validates the target folder before processing.

## Technologies Used

- Python 3
- pathlib
- shutil
- logging

## Project Structure

```text
Python-Automation-Project/
├── Automation_Test/
├── src/
│   └── organizer.py
├── logs/
├── .gitignore
└── README.md
```

## How to Run

1. Clone this repository.
2. Open the project folder.
3. Place files inside `Automation_Test`.
4. Run the program:

```bash
python src/organizer.py
```

5. Check the automatically organised folders and the generated log file in `logs/`.

## Example Output and Logs

Attached screenshots in folder `outputs/`.

## Learning Objectives

This project demonstrates practical Python skills, including file handling, directory management, conditional statements, duplicate detection, and logging.
