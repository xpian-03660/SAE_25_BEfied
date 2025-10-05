# Python Package Report Generator

## Project Overview
Python Package Report Generator is a Python utility that scans all installed Python packages in your environment, analyzes their details (size, version, suspicious naming, and other metrics), and generates a well-formatted Excel report for auditing and review purposes.

## Features
- Lists all installed Python packages along with their version.
- Calculates the approximate disk size of each package.
- Flags core packages, large packages (>10 MB), old versions, and suspiciously named packages.
- Generates an Excel (.xlsx) report with sorted and formatted columns.
- Saves reports with timestamped filenames in a dedicated folder.

## Installation and Usage
1. **Clone or download** the repository.
2. Ensure Python 3.9+ is installed.
3. Install required libraries:

```bash
pip install openpyxl
```

4. Run the script:

```bash
python python_package_report.py
```

5. The Excel report will be saved in the `Installed_Software_Reports` folder with a timestamped filename.

## File Structure
```
Python-Package-Report/
├── python_package_report.py   # Main script to generate the report
├── requirements.txt           # Python dependencies
```

## Technologies Used
- Python 3
- pkg_resources (for enumerating installed packages)
- openpyxl (for Excel report generation)
- os (file system operations)
- datetime (timestamping reports)

## License
Open-source project, free to use and modify.

