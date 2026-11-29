# HEIC Image Converter

A simple Windows-based HEIC image conversion launcher that automatically detects Python, installs the required image-processing libraries, and executes the HEIC conversion script.

## 🚀 Features

- **Automatic Python Detection:** Detects Python using the Windows `py -3` launcher or `python` command.
- **Automatic Dependency Installation:** Installs the required Python libraries if they are missing.
- **HEIC Support:** Uses Pillow and pillow-heif to process HEIC images.
- **Easy Execution:** Run the converter directly using a `.bat` file.
- **No Manual Setup:** Automatically handles the basic environment preparation.

## 📋 Requirements

- Windows 10 / Windows 11
- Python 3 installed
- Internet connection (required for the initial library installation)

## 📁 Project Structure

```text
HEIC-Image-Converter/
│
├── run.bat
│
└── tools/
    └── convert_heic.py
```

**File descriptions:**

| File | Purpose |
|---|---|
| `run.bat` | Detects Python, installs dependencies, and launches the converter. |
| `convert_heic.py` | Contains the actual HEIC conversion logic. |

## ⚙️ Installation

### Step 1: Install Python

Download Python from:

https://www.python.org/downloads/

Install Python and ensure it is accessible from the Windows command line.

### Step 2: Download the Project

Download or clone this repository to your computer.

### Step 3: Run the Converter

1. Open the project folder.
2. Double-click `run.bat`.
3. Wait while the required libraries are installed (if necessary).
4. The HEIC conversion script will start automatically.

## 📦 Python Dependencies

The project uses:

- **Pillow:** Python Imaging Library for image processing.
- **pillow-heif:** Adds HEIF/HEIC image support to Pillow.

Dependencies are automatically installed using:

```bash
python -m pip install --user pillow pillow-heif
```

## 🔍 How It Works

1. The batch file navigates to its own directory.
2. It searches for the Python launcher (`py -3`).
3. If unavailable, it searches for `python`.
4. If Python is missing, it displays an installation message.
5. It checks whether Pillow and pillow-heif are installed.
6. Missing libraries are installed automatically.
7. Finally, it executes `tools\convert_heic.py`.

## 🛠️ Troubleshooting

| Problem | Solution |
|---|---|
| Python not found | Install Python and add it to PATH. |
| Library installation failed | Check your internet connection and run again. |
| Conversion script not found | Ensure the `tools` folder contains `convert_heic.py`. |
| Conversion errors | Check whether the input HEIC files are valid and supported. |

## 💻 Platform Compatibility

Currently designed for **Windows 10 and Windows 11**.

## 📄 License

Specify your preferred open-source license before distributing this project.

---

**Developed with Python and Windows Batch Scripting.**
