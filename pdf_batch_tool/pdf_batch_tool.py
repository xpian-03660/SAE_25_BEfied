import os
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, StringVar
from PyPDF2 import PdfMerger
from pptx import Presentation
from pptx.util import Inches
import fitz  # PyMuPDF
from datetime import datetime

# ---------------------------
# Utility Functions
# ---------------------------
def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

def timestamp():
    return datetime.now().strftime("%Y%m%d_%H%M%S")

# ---------------------------
# PDF Processing Functions
# ---------------------------
def merge_pdfs(folder):
    output_folder = os.path.join(folder, "merged")
    ensure_dir(output_folder)

    merger = PdfMerger()
    pdf_files = sorted([f for f in os.listdir(folder) if f.lower().endswith(".pdf")])

    if not pdf_files:
        messagebox.showerror("Error", "No PDF files found to merge.")
        return

    for pdf in pdf_files:
        try:
            merger.append(os.path.join(folder, pdf))
        except Exception as e:
            print(f"⚠️ Skipping {pdf}: {e}")

    output_file = os.path.join(output_folder, f"merged-files_{timestamp()}.pdf")
    merger.write(output_file)
    merger.close()

    messagebox.showinfo("Success", f"Merged PDF saved as:\n{output_file}")

def flatten_pdfs(folder, dpi=200):
    """
    Flatten PDFs by rendering each page to an image and embedding that image into a new PDF.
    This removes interactive elements (forms/annotations).
    """
    output_folder = os.path.join(folder, "flattened")
    ensure_dir(output_folder)

    pdf_files = sorted([f for f in os.listdir(folder) if f.lower().endswith(".pdf")])
    if not pdf_files:
        messagebox.showerror("Error", "No PDF files found to flatten.")
        return

    successes = []
    failures = []

    for pdf_file in pdf_files:
        input_path = os.path.join(folder, pdf_file)
        output_filename = f"flattened-file_{timestamp()}_{pdf_file}"
        output_path = os.path.join(output_folder, output_filename)

        try:
            doc = fitz.open(input_path)
        except Exception as e:
            failures.append((pdf_file, f"open error: {e}"))
            print(f"[ERROR] Could not open {pdf_file}: {e}")
            continue

        # If encrypted and cannot be opened, skip
        if doc.is_encrypted:
            try:
                if not doc.authenticate(""):
                    failures.append((pdf_file, "encrypted / password-protected"))
                    print(f"[SKIP] {pdf_file} is encrypted or password-protected.")
                    doc.close()
                    continue
            except Exception:
                failures.append((pdf_file, "encrypted / password-protected"))
                print(f"[SKIP] {pdf_file} is encrypted or password-protected.")
                doc.close()
                continue

        try:
            new_doc = fitz.open()  # empty PDF to fill
            for page_num in range(len(doc)):
                page = doc.load_page(page_num)
                rect = page.rect
                pix = page.get_pixmap(dpi=dpi, alpha=False)

                # Preferred: obtain PNG bytes directly
                try:
                    png_bytes = pix.tobytes("png")
                    new_page = new_doc.new_page(width=rect.width, height=rect.height)
                    new_page.insert_image(rect, stream=png_bytes)
                except Exception as e_bytes:
                    # Fallback: write a temp PNG file and insert by filename
                    tmp_img = os.path.join(output_folder, f"_tmp_{timestamp()}_{page_num}.png")
                    try:
                        pix.save(tmp_img)
                        new_page = new_doc.new_page(width=rect.width, height=rect.height)
                        new_page.insert_image(rect, filename=tmp_img)
                    finally:
                        if os.path.exists(tmp_img):
                            try:
                                os.remove(tmp_img)
                            except Exception:
                                pass

            # save flattened PDF
            new_doc.save(output_path)
            new_doc.close()
            doc.close()
            successes.append(pdf_file)
            print(f"[OK] Flattened {pdf_file} -> {output_path}")

        except Exception as e:
            try:
                new_doc.close()
            except Exception:
                pass
            try:
                doc.close()
            except Exception:
                pass
            failures.append((pdf_file, str(e)))
            print(f"[ERROR] Failed to flatten {pdf_file}: {e}")
            continue

    # Report summary to user
    summary_lines = [f"Flattened: {len(successes)} file(s)."]
    if failures:
        summary_lines.append(f"Failed: {len(failures)} file(s).")
        summary_lines.append("Details (first 10 failures):")
        for name, reason in failures[:10]:
            summary_lines.append(f"{name}: {reason}")

    messagebox.showinfo("Flatten complete", "\n".join(summary_lines))

def pdf_to_pptx(folder):
    output_folder = os.path.join(folder, "pptx")
    ensure_dir(output_folder)

    pdf_files = [f for f in os.listdir(folder) if f.lower().endswith(".pdf")]
    if not pdf_files:
        messagebox.showerror("Error", "No PDF files found to convert.")
        return

    for pdf_file in pdf_files:
        try:
            pdf_path = os.path.join(folder, pdf_file)
            doc = fitz.open(pdf_path)

            prs = Presentation()
            blank_slide_layout = prs.slide_layouts[6]  # blank layout

            for page in doc:
                # Render page to image
                pix = page.get_pixmap(dpi=200)
                temp_img = os.path.join(output_folder, "temp.png")
                pix.save(temp_img)

                slide = prs.slides.add_slide(blank_slide_layout)

                # Calculate proper scaling to avoid distortion
                page_width_inch = page.rect.width / 72
                page_height_inch = page.rect.height / 72
                slide_width_inch = prs.slide_width / 914400
                slide_height_inch = prs.slide_height / 914400

                scale = min(
                    slide_width_inch / page_width_inch,
                    slide_height_inch / page_height_inch,
                )

                new_width = page_width_inch * scale
                new_height = page_height_inch * scale
                left = (slide_width_inch - new_width) / 2
                top = (slide_height_inch - new_height) / 2

                slide.shapes.add_picture(
                    temp_img,
                    Inches(left),
                    Inches(top),
                    width=Inches(new_width),
                    height=Inches(new_height),
                )

                os.remove(temp_img)

            pptx_filename = os.path.join(
                output_folder,
                f"pptx-file_{timestamp()}_{pdf_file.replace('.pdf', '.pptx')}",
            )
            prs.save(pptx_filename)
            doc.close()
            print(f"✅ Converted: {pptx_filename}")

        except Exception as e:
            print(f"⚠️ Failed to convert {pdf_file} to PPTX: {e}")

    messagebox.showinfo("Success", "All PDFs converted to PPTX!")

# ---------------------------
# Tkinter Dark Mode UI
# ---------------------------
root = tk.Tk()
root.title("PDF Batch Processing")
root.geometry("480x560")
root.configure(bg="#111827")  # Tailwind 'gray-900'

# ---------------------------
# Custom Dark Theme
# ---------------------------
style = ttk.Style()
style.theme_use("clam")

BG_DARK = "#111827"
CARD_BG = "#1F2937"
TEXT_LIGHT = "#F9FAFB"
TEXT_MID = "#D1D5DB"
ENTRY_BG = "#374151"
BTN_BG = "#2563EB"
BTN_HOVER = "#1D4ED8"

style.configure("Dark.TFrame", background=BG_DARK)
style.configure("Card.TFrame", background=CARD_BG)
style.configure("Dark.TLabel", background=CARD_BG, foreground=TEXT_MID, font=("Inter", 10))
style.configure("Header.TLabel", background=CARD_BG, foreground=TEXT_LIGHT, font=("Inter", 18, "bold"))
style.configure("Dark.TEntry", fieldbackground=ENTRY_BG, foreground=TEXT_LIGHT, relief="flat", insertcolor=TEXT_LIGHT)
style.configure("Dark.TButton", background=BTN_BG, foreground="white", font=("Inter", 10, "bold"), borderwidth=0, padding=6)
style.map("Dark.TButton", background=[("active", BTN_HOVER)])
style.configure("Dark.TRadiobutton", background=CARD_BG, foreground=TEXT_MID, font=("Inter", 10))

# ---------------------------
# Layout
# ---------------------------
card = ttk.Frame(root, style="Card.TFrame", padding=25)
card.place(relx=0.5, rely=0.5, anchor="center")

header = ttk.Label(card, text="PDF Batch Processing", style="Header.TLabel")
header.pack(pady=(5, 25))

folder_label = ttk.Label(card, text="Select a folder containing your PDF files:", style="Dark.TLabel")
folder_label.pack(anchor="w")

folder_path = StringVar()
folder_frame = ttk.Frame(card, style="Card.TFrame")
folder_frame.pack(fill="x", pady=8)

folder_entry = ttk.Entry(folder_frame, textvariable=folder_path, style="Dark.TEntry")
folder_entry.pack(side="left", expand=True, fill="x", ipady=6)

def browse_folder():
    path = filedialog.askdirectory()
    if path:
        folder_path.set(path)

browse_btn = ttk.Button(folder_frame, text="📁 Browse", style="Dark.TButton", command=browse_folder)
browse_btn.pack(side="right", padx=(6, 0))

task_label = ttk.Label(card, text="Choose a task to perform:", style="Dark.TLabel")
task_label.pack(anchor="w", pady=(20, 10))

task_var = StringVar(value="merge")
tasks = [("Merge PDFs", "merge"), ("Flatten PDFs", "flatten"), ("Convert PDFs to PPTX", "pptx")]
for text, value in tasks:
    ttk.Radiobutton(card, text=text, value=value, variable=task_var, style="Dark.TRadiobutton").pack(anchor="w", pady=3)

def run_task():
    path = folder_path.get()
    task = task_var.get()

    if not path:
        messagebox.showwarning("No Folder Selected", "Please select a folder containing PDF files.")
        return

    if task == "merge":
        merge_pdfs(path)
    elif task == "flatten":
        flatten_pdfs(path)
    elif task == "pptx":
        pdf_to_pptx(path)

run_btn = ttk.Button(card, text="▶ Run Task", style="Dark.TButton", command=run_task)
run_btn.pack(fill="x", pady=(30, 10), ipady=6)

footer = ttk.Label(card, text="© 2025 PDF Batch Processor", style="Dark.TLabel", font=("Inter", 8))
footer.pack(side="bottom", pady=(20, 0))

root.mainloop()
