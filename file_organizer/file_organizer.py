import os
import shutil
import threading
import webbrowser
from pathlib import Path
from flask import Flask, request, jsonify, send_from_directory

# ----------------------------
# File type categories
# ----------------------------
# A dictionary that maps human-readable category names to file extensions.
# This is used to classify files into folders based on their type.
file_types = {
    'Images': [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff"],
    'Videos': [".mp4", ".avi", ".mov"],
    'Documents': [".pdf", ".doc", ".docx", ".ppt", ".pptx", ".xls", ".xlsx", ".txt"],
    'Audio': [".mp3", ".aac", ".flac", ".wav"],
    'Archives': [".zip", ".rar", ".tar", ".gz"],
    'Data': [".csv", ".json", ".xml"],
}

# ----------------------------
# Utility functions
# ----------------------------
def get_category(extension: str) -> str:
    """
    Determine the category of a file based on its extension.

    Parameters:
    - extension (str): File extension including the dot (e.g., ".jpg").

    Returns:
    - str: The corresponding category from file_types.
           Returns 'Others' if no match is found.
    """
    for category, extensions in file_types.items():
        if extension.lower() in extensions:
            return category
    return 'Others'  # Default category if no match

def move_file_safe(src: Path, dst_folder: Path, filename: str):
    """
    Move a file to a target folder safely without overwriting existing files.

    Parameters:
    - src (Path): Full path of the source file.
    - dst_folder (Path): Destination folder Path object.
    - filename (str): Name of the file being moved.

    Algorithm:
    1. Ensure the target folder exists (create if it doesn't).
    2. Check if a file with the same name exists in the destination.
    3. If it exists, append a counter (e.g., _1, _2) to the filename.
    4. Move the file to the destination folder.
    5. Print a console message showing the move action.
    """
    os.makedirs(dst_folder, exist_ok=True)  # Step 1

    base, ext = os.path.splitext(filename)  # Split filename and extension
    counter = 1
    new_filename = filename
    new_dst = dst_folder / new_filename

    # Step 2-3: Avoid overwriting by appending counter
    while new_dst.exists():
        new_filename = f"{base}_{counter}{ext}"
        new_dst = dst_folder / new_filename
        counter += 1

    # Step 4: Move the file
    shutil.move(src, new_dst)
    print(f"Moved '{filename}' → '{dst_folder.name}'")  # Step 5

def organize_files(directory: Path) -> dict:
    """
    Organize all files in the specified directory into categorized folders.

    Parameters:
    - directory (Path): Target folder where files reside.

    Returns:
    - dict: {
        "status": "completed",
        "summary": {category: count, ...}  # Number of files per category
      }

    Algorithm:
    1. Expand user (~) in the directory path.
    2. Initialize a summary dictionary to track file counts per category.
    3. Iterate over all items in the directory.
    4. For each file, determine its category using get_category().
    5. Move the file to the corresponding folder using move_file_safe().
    6. Increment the summary count for that category.
    """
    directory = Path(directory).expanduser()  # Step 1
    summary = {key: 0 for key in list(file_types.keys()) + ["Others"]}  # Step 2

    for file_path in directory.iterdir():  # Step 3
        if file_path.is_file():  # Only process files, skip folders
            category = get_category(file_path.suffix)  # Step 4
            target_folder = directory / category
            move_file_safe(file_path, target_folder, file_path.name)  # Step 5
            summary[category] += 1  # Step 6

    return {"status": "completed", "summary": summary}

# ----------------------------
# Flask Application Setup
# ----------------------------
# Create a Flask web app instance to serve frontend and handle API requests
app = Flask(__name__, static_folder=".", static_url_path="")

@app.route("/")
def serve_frontend():
    """
    Serve the main HTML frontend when accessing the root URL.
    The frontend allows the user to input a directory and trigger organization.
    """
    return send_from_directory(".", "file_organizer_main.html")

@app.route("/organize", methods=["POST"])
def organize_endpoint():
    """
    API endpoint to organize files in a specified directory.

    Expects JSON input:
    {
        "directory": "<path>"
    }

    Returns JSON output:
    {
        "status": "completed",
        "summary": {category: count, ...},
        "directory_used": "<absolute path used>"
    }

    Algorithm:
    1. Parse JSON request body for the 'directory' field.
    2. Validate and expand the directory path.
       - If invalid or missing, default to the user's Downloads folder.
    3. Call organize_files() to perform file organization.
    4. Add the 'directory_used' key to the result for frontend reference.
    5. Return the result as JSON.
    """
    data = request.json
    directory_input = data.get("directory") if data else None

    # Step 2: Resolve real folder path, default to Downloads if needed
    if directory_input:
        real_directory = Path(directory_input).expanduser()
        if not real_directory.is_dir():  # If invalid directory
            real_directory = Path.home() / "Downloads"
    else:
        real_directory = Path.home() / "Downloads"

    # Step 3-4: Organize files and attach directory info
    result = organize_files(real_directory)
    result["directory_used"] = str(real_directory)

    # Step 5: Return as JSON
    return jsonify(result)

# ----------------------------
# Auto-open frontend in browser
# ----------------------------
def open_browser():
    """
    Open the default web browser pointing to the Flask app URL.
    Useful for automatic UI launch when the server starts.
    """
    webbrowser.open("http://127.0.0.1:5000")

# ----------------------------
# Main entry point
# ----------------------------
if __name__ == "__main__":
    print("🚀 Starting File Organizer...")

    # Prevent double-opening browser when Flask reloads in debug mode
    if not os.environ.get("WERKZEUG_RUN_MAIN"):
        threading.Thread(target=open_browser).start()

    # Run Flask with debug=True for hot-reload during development
    app.run(debug=True)
