# PDF Batch Processor

## Project Overview
PDF Batch Processor is a desktop application built with Python and Tkinter that enables users to perform batch operations on PDF files, including merging PDFs, flattening PDFs (removing interactive elements), and converting PDFs to PowerPoint presentations (PPTX). The application features a dark-themed interface for ease of use.

## Features
- Merge multiple PDF files into a single PDF.
- Flatten PDFs to remove forms and annotations.
- Convert PDF pages into PowerPoint slides.
- Dark-themed GUI built with Tkinter.
- Drag-and-drop folder selection or browse functionality.

## Installation and Usage
1. **Clone or download** the repository.
2. Ensure you have Python 3.9+ installed.
3. Install required packages using pip:

```bash
pip install -r requirements.txt
```

4. Run the application:

```bash
python pdf_batch_processor.py
```

5. In the application:
   - Select the folder containing your PDF files.
   - Choose a task: Merge, Flatten, or Convert to PPTX.
   - Click **Run Task**.

## File Structure
```
PDF-Batch-Processor/
├── pdf_batch_processor.py    # Main application file
├── requirements.txt         # Python dependencies
```

## Technologies Used
- Python 3
- Tkinter for GUI
- PyPDF2 for PDF merging
- PyMuPDF (fitz) for PDF flattening and rendering
- python-pptx for PPTX creation

## License
Open-source project available for personal and commercial use.

