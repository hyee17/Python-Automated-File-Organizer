import logging
from pathlib import Path
import shutil

Path("logs").mkdir(exist_ok=True)

logging.basicConfig(
    filename="logs/organizer.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s:\n    %(message)s"
)

logging.info("File Organizer started")

folder = Path("Automation_Test")

if folder.exists() and folder.is_dir():

    print("Automation folder found!")

    for file in folder.iterdir():

        if file.is_file():

            extension = file.suffix.lower()

            if extension in [".jpg", ".jpeg", ".png"]:
                category = "Images"

            elif extension in [".pdf", ".txt", ".docx"]:
                category = "Documents"

            elif extension in [".mp4", ".mov"]:
                category = "Videos"

            elif extension in [".zip", ".rar"]:
                category = "Archives"

            elif extension in [".csv", ".xlsx", ".xls"]:
                category = "Spreadsheets"

            else:
                category = "Others"

            print(file.name, "->", category)

            destination = folder / category
            destination.mkdir(exist_ok=True)

            destination_file = destination / file.name

            counter = 1

            while destination_file.exists():

                logging.warning("Duplicate filename detected: %s", file.name)

                new_file = destination / f"{file.stem}_{counter}{file.suffix}"
                counter += 1
                destination_file = new_file

            shutil.move(file, destination_file)

            logging.info("Moved %s to %s", file.name, destination_file)

    logging.info("File Organizer completed")

else:
    print("Error: The specified folder does not exist or is not a directory.")