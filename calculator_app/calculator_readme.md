# 🖩 Web Calculator

A modern, responsive calculator built using HTML, CSS (TailwindCSS), and JavaScript.

---

## **Features**

- Basic arithmetic operations: addition (+), subtraction (-), multiplication (×), division (÷)
- Percentage calculations and sign toggle (+/-)
- Decimal input support
- Clear (AC) and backspace (⌫) functionality
- Responsive design with dynamic font resizing for long numbers
- Dark and light themes using TailwindCSS `darkMode`
- Smooth transitions and interactive button effects

---

## **Setup & Usage**

1. Clone or download the repository.

```bash
git clone <your-repo-url>
cd calculator
```

2. Open `index.html` in your web browser.

No server or backend is required since it is a client-side web application.

---

## **Folder Structure**

```
calculator/
│
├─ index.html       # Main HTML file with embedded JS and TailwindCSS
└─ README.md        # Project documentation
```

---

## **Technologies Used**

- **HTML5** - Structure of the calculator
- **TailwindCSS** - Styling and responsive layout via CDN
- **JavaScript** - Handles button clicks, calculations, and dynamic display updates
- **Google Fonts (Roboto)** - Clean modern font
- **Google Material Icons** - Icons for buttons like backspace

---

## **Usage Notes**

- Supports both keyboard-like number input and interactive button clicks.
- Dynamically formats numbers with commas for better readability.
- Handles errors like division by zero gracefully by displaying "Error" or "Overflow".
- Designed for desktop and mobile use.

---

## **License**

MIT License