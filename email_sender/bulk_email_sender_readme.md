# 📧 Bulk Email Sender (Dark Mode)

A Python desktop application built with Tkinter that allows sending bulk emails using Gmail. Supports dark mode UI, multiple recipients, and HTML email content.

---

## **Features**

- Send emails to multiple recipients at once.
- HTML email support.
- Gmail login with app-specific passwords.
- Dark mode design.
- Placeholder-friendly input fields.
- Reset button to clear all inputs.
- Responsive window with centered layout.

---

## **Setup & Installation**

1. **Clone the repository:**

```bash
git clone <your-repo-url>
cd bulk-email-sender
```

2. **Create a virtual environment (optional):**

```bash
python -m venv venv
source venv/bin/activate  # Linux / macOS
venv\Scripts\activate     # Windows
```

3. **Install required packages:**

```bash
pip install tk
```

> Note: Tkinter usually comes pre-installed with Python. Ensure your Python version includes Tkinter.

---

## **Usage**

1. Run the application:

```bash
python bulk_email_sender.py
```

2. Fill in the fields:
   - Your Gmail address
   - App password (16-character Gmail app password)
   - Recipient emails (comma or semicolon separated)
   - Subject
   - Email body (HTML allowed)

3. Click **Send Email** to send or **Reset** to clear fields.

---

## **Security Notes**

- Use Gmail **App Passwords** instead of your main password for security.
- Do not share your app password.
- Avoid sending emails to unverified or large recipient lists to prevent spam flags.

---

## **Folder Structure**

```
bulk-email-sender/
│
├─ bulk_email_sender.py  # Main Python script
└─ README.md            # Project documentation
```

---

## **Dependencies**

- Python 3.x
- Tkinter (built-in GUI library)
- smtplib (built-in email library)
- email.mime (for HTML email content)

---

## **License**

MIT License

