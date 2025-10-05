import tkinter as tk
from tkinter import ttk, StringVar, messagebox
import smtplib
from email.mime.text import MIMEText

# ---------------------------
# Window Setup
# ---------------------------
root = tk.Tk()
root.title("Bulk Email Sender - Dark Mode")

# Get screen width and height
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

# Desired window size
win_width = 800
win_height = 700  # Taller to see buttons immediately

# Calculate position for centering
x_pos = (screen_width // 2) - (win_width // 2)
y_pos = (screen_height // 2) - (win_height // 2)

root.geometry(f"{win_width}x{win_height}+{x_pos}+{y_pos}")  # Centered window
root.minsize(600, 600)
root.configure(bg="#111827")  # dark background

root.rowconfigure(0, weight=1)
root.columnconfigure(0, weight=1)

# ---------------------------
# Dark Mode Styles
# ---------------------------
style = ttk.Style()
style.theme_use("clam")

BG_DARK = "#111827"
CARD_BG = "#1F2937"
TEXT_LIGHT = "#F9FAFB"
SUBTEXT = "#9CA3AF"
PRIMARY = "#4CAF50"
ENTRY_BG = "#1F2937"
PLACEHOLDER_COLOR = "#9CA3AF"  # Placeholder gray

# Frame styles
style.configure("Card.TFrame", background=CARD_BG)
style.configure("Dark.TLabel", background=CARD_BG, foreground=TEXT_LIGHT, font=("Inter", 12))
style.configure("Subtext.TLabel", background=CARD_BG, foreground=SUBTEXT, font=("Inter", 10))
style.configure("Header.TLabel", background=CARD_BG, foreground=TEXT_LIGHT, font=("Inter", 24, "bold"))

# Entry style
style.configure(
    "Dark.TEntry",
    fieldbackground=ENTRY_BG,
    background=ENTRY_BG,
    foreground=TEXT_LIGHT,
    insertcolor=TEXT_LIGHT,
    borderwidth=1,
    relief="flat",
)
style.map("Dark.TEntry", fieldbackground=[("active", "#374151")])

# Button style
style.configure(
    "Primary.TButton",
    background=PRIMARY,
    foreground="white",
    font=("Inter", 12, "bold"),
    borderwidth=0,
    padding=6,
)
style.map("Primary.TButton", background=[("active", "#45a049")])

# ---------------------------
# Card Container
# ---------------------------
card = ttk.Frame(root, style="Card.TFrame", padding=20)
card.grid(row=0, column=0, sticky="nsew", padx=30, pady=30)
card.rowconfigure(0, weight=0)
card.rowconfigure(1, weight=1)  # inputs + text area expand
card.columnconfigure(0, weight=1)

# ---------------------------
# Header
# ---------------------------
header_frame = ttk.Frame(card, style="Card.TFrame")
header_frame.pack(fill="x", pady=(0, 15))
header_icon = tk.Label(header_frame, text="✉️", bg=CARD_BG, fg=PRIMARY, font=("Inter", 40))
header_icon.pack(side="left", padx=(0, 15))
header_label = ttk.Label(header_frame, text="Bulk Email Sender", style="Header.TLabel")
header_label.pack(side="left")
subtext_label = ttk.Label(card, text="Send emails to multiple recipients using your Gmail account.", style="Subtext.TLabel")
subtext_label.pack(anchor="w", pady=(2, 20))

# ---------------------------
# Input + Textarea Container
# ---------------------------
inputs_frame = ttk.Frame(card, style="Card.TFrame")
inputs_frame.pack(fill="both", expand=True, pady=(0,10))
inputs_frame.columnconfigure(0, weight=1)

# Placeholder helper
def create_input(label_text, placeholder, icon=""):
    ttk.Label(inputs_frame, text=label_text, style="Dark.TLabel").pack(anchor="w", pady=(5,2))
    frame = ttk.Frame(inputs_frame, style="Card.TFrame")
    frame.pack(fill="x", pady=5)
    if icon:
        tk.Label(frame, text=icon, bg=CARD_BG, fg=PLACEHOLDER_COLOR, font=("Inter", 16)).pack(side="left", padx=5)
    var = StringVar()
    entry = ttk.Entry(frame, textvariable=var, style="Dark.TEntry", foreground=PLACEHOLDER_COLOR)
    entry.pack(side="left", fill="x", expand=True, ipady=6)
    var.set(placeholder)

    def on_focus_in(event):
        if var.get() == placeholder:
            entry.config(foreground=TEXT_LIGHT)
            var.set("")

    def on_focus_out(event):
        if not var.get():
            entry.config(foreground=PLACEHOLDER_COLOR)
            var.set(placeholder)

    entry.bind("<FocusIn>", on_focus_in)
    entry.bind("<FocusOut>", on_focus_out)
    return var, entry

gmail_var, gmail_entry = create_input("Your Gmail Address", "you@gmail.com", "📧")
app_pass_var, app_pass_entry = create_input("App Password (16 chars)", "****************", "🔒")
recipients_var, recipients_entry = create_input("Recipient Emails", "recipient1@example.com, recipient2@example.com", "👥")
subject_var, subject_entry = create_input("Email Subject", "Your amazing subject line", "📝")

# Email body with placeholder
ttk.Label(inputs_frame, text="Email Body (HTML allowed)", style="Dark.TLabel").pack(anchor="w", pady=(5,2))
body_text = tk.Text(inputs_frame, height=10, bg=ENTRY_BG, fg=PLACEHOLDER_COLOR, insertbackground=TEXT_LIGHT, borderwidth=1)
body_text.pack(fill="both", expand=True, pady=(0,10))
body_placeholder = "Write your email here..."
body_text.insert("1.0", body_placeholder)

def body_focus_in(event):
    if body_text.get("1.0", "end-1c") == body_placeholder:
        body_text.delete("1.0", tk.END)
        body_text.config(fg=TEXT_LIGHT)

def body_focus_out(event):
    if not body_text.get("1.0", "end-1c").strip():
        body_text.insert("1.0", body_placeholder)
        body_text.config(fg=PLACEHOLDER_COLOR)

body_text.bind("<FocusIn>", body_focus_in)
body_text.bind("<FocusOut>", body_focus_out)

# ---------------------------
# Buttons: Send + Reset
# ---------------------------
def send_email():
    import smtplib
    from email.mime.text import MIMEText

    gmail = gmail_var.get()
    password = app_pass_var.get()
    recipients_raw = recipients_var.get()
    subject = subject_var.get()
    body = body_text.get("1.0", tk.END).strip()

    # Ignore placeholders
    if gmail == "you@gmail.com": gmail = ""
    if password == "****************": password = ""
    if recipients_raw == "recipient1@example.com, recipient2@example.com": recipients_raw = ""
    if subject == "Your amazing subject line": subject = ""
    if body == body_placeholder: body = ""

    if not gmail or not password or not recipients_raw or not subject or not body:
        messagebox.showwarning("Missing Data", "Please fill in all fields.")
        return

    # Split multiple recipients
    recipients = [email.strip() for email in recipients_raw.replace(";", ",").split(",") if email.strip()]

    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(gmail, password)
        
        for to_email in recipients:
            msg = MIMEText(body, 'html')  # HTML content
            msg['From'] = gmail
            msg['To'] = to_email
            msg['Subject'] = subject
            server.send_message(msg)
        
        server.quit()
        messagebox.showinfo("Success", f"Email sent successfully to {len(recipients)} recipient(s)!")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to send email:\n{e}")

def reset_fields():
    for var, entry, placeholder in [
        (gmail_var, gmail_entry, "you@gmail.com"),
        (app_pass_var, app_pass_entry, "****************"),
        (recipients_var, recipients_entry, "recipient1@example.com, recipient2@example.com"),
        (subject_var, subject_entry, "Your amazing subject line")
    ]:
        var.set(placeholder)
        entry.config(foreground=PLACEHOLDER_COLOR)
    body_text.delete("1.0", tk.END)
    body_text.insert("1.0", body_placeholder)
    body_text.config(fg=PLACEHOLDER_COLOR)

# Button frame at bottom
button_frame = ttk.Frame(card, style="Card.TFrame")
button_frame.pack(fill="x")
send_btn = ttk.Button(button_frame, text="Send Email", style="Primary.TButton", command=send_email)
send_btn.pack(side="left", fill="x", expand=True, ipady=8, padx=(0,5))
reset_btn = ttk.Button(button_frame, text="Reset", style="Primary.TButton", command=reset_fields)
reset_btn.pack(side="left", fill="x", expand=True, ipady=8, padx=(5,0))

# ---------------------------
# Run App
# ---------------------------
root.mainloop()
