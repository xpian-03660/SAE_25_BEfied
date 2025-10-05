import os
import pkg_resources
from openpyxl import Workbook
from openpyxl.utils import get_column_letter
from datetime import datetime

# Known core and suspicious packages
CORE_PACKAGES = {"pip", "setuptools", "wheel", "distutils", "pkg_resources", "ensurepip"}
SUSPICIOUS_KEYWORDS = {"test", "demo", "hack", "sample", "unknown"}

def get_package_size_kb(package_name):
    """Estimate folder size in KB."""
    try:
        module = __import__(package_name)
        path = os.path.dirname(module.__file__)
        total_size = 0
        for dirpath, _, filenames in os.walk(path):
            for f in filenames:
                fp = os.path.join(dirpath, f)
                if os.path.isfile(fp):
                    total_size += os.path.getsize(fp)
        return round(total_size / 1024, 2)  # Convert bytes → KB
    except Exception:
        return 0

def get_python_packages():
    packages = sorted([(d.project_name, d.version) for d in pkg_resources.working_set])
    processed = []

    for name, version in packages:
        name_lower = name.lower()
        is_core = name_lower in CORE_PACKAGES
        size_kb = get_package_size_kb(name_lower)
        old_version = version.startswith("0.") or version.startswith("1.")
        suspicious = any(k in name_lower for k in SUSPICIOUS_KEYWORDS)
        large = size_kb > 10240  # 10 MB threshold in KB
        likely_user = not is_core

        # Notes column logic
        if is_core:
            note = "Core package bundled with Python"
        elif large:
            note = "Large package (>10 MB) – check if still needed"
        elif suspicious:
            note = "Unusual name – possibly unsafe"
        elif old_version:
            note = "Old version – consider updating"
        else:
            note = "No issues detected"

        processed.append({
            "Package": name,
            "Version": version,
            "Size (KB)": size_kb,
            "LikelyUserInstalled": "✅" if likely_user else "",
            "OldVersion": "✅" if old_version else "",
            "Suspicious": "✅" if suspicious else "",
            "LargePackage": "✅" if large else "",
            "Notes": note
        })

    processed.sort(key=lambda x: x["Package"].lower())
    return processed

def save_to_excel(python_packages):
    folder_name = "Installed_Software_Reports"
    os.makedirs(folder_name, exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M")
    filename = os.path.join(folder_name, f"Python_Packages_{timestamp}.xlsx")

    wb = Workbook()
    ws = wb.active
    ws.title = "Python Packages"

    headers = ["Package", "Version", "Size (KB)", "LikelyUserInstalled", "OldVersion", "Suspicious", "LargePackage", "Notes"]
    ws.append(headers)

    for pkg in python_packages:
        ws.append([pkg.get(h, "") for h in headers])

    for col in ws.columns:
        max_length = max(len(str(cell.value) if cell.value else "") for cell in col)
        ws.column_dimensions[get_column_letter(col[0].column)].width = max_length + 2

    wb.save(filename)
    print(f"\n✅ Excel file saved successfully:\n{os.path.abspath(filename)}")

# === MAIN EXECUTION ===
if __name__ == "__main__":
    print("🔍 Scanning installed Python packages...\n")
    python_packages = get_python_packages()
    save_to_excel(python_packages)
