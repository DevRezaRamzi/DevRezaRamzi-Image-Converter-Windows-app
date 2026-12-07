
# DevRezaRamzi Image Converter – Windows Edition

A modern desktop image converter built with Python, PySide6, and Pillow.

## Features

- Convert PNG, WEBP, JFIF, JPG, and JPEG images to JPG.
- Select multiple images.
- Drag and drop image files.
- Remove selected files or clear the list.
- Preserve image orientation using EXIF metadata.
- Handle transparent images with a white background.
- Save converted images in the user's Pictures folder.
- Modern Windows desktop interface.

## Technologies

- Python
- PySide6
- Pillow
- PyInstaller
- Inno Setup

## Installation

Download the latest Windows installer from the GitHub Releases page:

`DevRezaRamzi-Image-Converter-Setup.exe`

Run the installer and follow the setup instructions.

## Run from Source

Clone the repository:

```bash
git clone https://github.com/DevRezaRamzi/DevRezaRamzi-Image-Converter-Windows.git
cd DevRezaRamzi-Image-Converter-Windows
```

Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

## Build Windows Executable

```bash
pyinstaller --noconfirm --clean --windowed --name "DevRezaRamzi Image Converter" main.py
```

## Build Installer

Open `installer.iss` with Inno Setup and compile it using F9.

## Developer

**DevRezaRamzi**

GitHub: https://github.com/DevRezaRamzi

---

Built with Python.
"# DevRezaRamzi-Image-Converter-Windows-app" 
