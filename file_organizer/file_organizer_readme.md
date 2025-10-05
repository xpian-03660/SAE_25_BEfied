# README.md

# File Organizer

A simple web-based File Organizer app built with Python and Flask for backend file management and HTML/CSS/JavaScript (with Tailwind CSS) for the frontend.

## Features

- Organizes files in a specified directory into categories:
  - Images
  - Videos
  - Documents
  - Audio
  - Archives
  - Data
  - Others
- Automatically creates folders for categories.
- Avoids overwriting files by appending a counter to duplicate file names.
- Provides progress feedback and a summary of files organized.
- Dark mode supported via Tailwind CSS.

## Setup Instructions

1. **Clone or download the repository.**
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the Flask app:**
   ```bash
   python file_organizer_backend.py
   ```
4. **Your default browser should open the File Organizer frontend.**

## Usage

1. Enter the full path of the directory you want to organize. If left blank, it defaults to your Downloads folder.
2. Click `Organize` to categorize files.
3. View progress and summary of files organized.
4. Click `Reset` to clear the interface.

## Notes

- Ensure you have permission to read and write files in the selected directory.
- Works on Windows, Mac, and Linux systems.

## Dependencies

- Flask

## File Structure

- `file_organizer_main.html` - Frontend HTML with Tailwind CSS and JavaScript interactivity.
- `file_organizer_backend.py` - Python Flask backend handling file organization and API requests.
- `README.md` - This documentation.
- `requirements.txt` - Python dependencies for easy installation.

