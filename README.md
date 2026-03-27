# School Management System (Offline Desktop App)

A fully offline, Python-based desktop application for managing school records. Built with Flask, SQLite, Vanilla JS/CSS, and PyWebView.

## Prerequisites
- **Python 3.11** or newer installed on your Windows machine.
- Your terminal/command prompt open.

## 1. Setup & Installation
Open your terminal and make sure you navigate inside the actual `school_sms` project directory (not just `d:\school cms`!):
```bash
cd "d:\school cms\school_sms"
```

Create a Python virtual environment to isolate the packages:
```bash
# Create the virtual environment
python -m venv venv

# Activate it (Windows PowerShell)
.\venv\Scripts\Activate.ps1

# OR Activate it (Command Prompt)
.\venv\Scripts\activate.bat
```
*(You should see `(venv)` appear at the start of your terminal prompt line.)*

Install all the required dependencies:
```bash
pip install -r requirements.txt
```

---

## 2. Running the App (Development Mode)
Once the dependencies are installed and the virtual environment is active, you can launch the application:
```bash
python main.py
```
*This will start the local Flask backend in the background and automatically open the PyWebView desktop window UI.*

---

## 3. Building the Standalone `.exe` file
To share the app with other computers that **do not have Python installed**, you can compile it into a standalone executable using PyInstaller. 

Make sure your virtual environment is still activated and you are in the `d:\school cms\school_sms` directory. Then run:

```bash
# Run PyInstaller using the pre-configured spec file
pyinstaller school_sms.spec --noconfirm --clean
```

### Where to find the `.exe`:
Once the build completes successfully, PyInstaller will create a `dist` folder inside your project. 
Navigate to `d:\school cms\school_sms\dist\school_sms\`, and you will find your compiled `school_sms.exe` file. You can zip that entire folder and distribute it to your school administration users!

---

### Troubleshooting
- **`pyinstaller is not recognized`**: This happens if you forgot to activate the virtual environment (`.\venv\Scripts\Activate.ps1`) or forgot to run `pip install -r requirements.txt`. 
- **`cannot be loaded because running scripts is disabled`**: If PowerShell blocks environment activation, open PowerShell as Administrator and run `Set-ExecutionPolicy Unrestricted -Scope CurrentUser`, then try again.
