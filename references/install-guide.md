# Installation: Environment Setup for File-to-Markdown Conversion

## Description

This file contains all the instructions to prepare the environment needed to convert files (PDF, EPUB, DOCX, PPTX, XLSX, HTML, images, CSV, JSON, XML, ZIP, etc.) to Markdown format using:

- **MarkItDown** (Microsoft) — Converts files to Markdown.
- **OCRmyPDF** — For scanned PDFs: adds an OCR text layer to the PDF, generating a searchable/selectable PDF that is then converted to Markdown with MarkItDown.

Follow these steps in order to have everything ready before running any conversion.

---

## Step 1: Detect the Operating System

Before anything else, detect which operating system you're running on:

**Windows (PowerShell):**
```powershell
$env:OS
# or simply: [System.Environment]::OSVersion
```

**macOS / Linux (Bash):**
```bash
uname -s
```

Identify whether it's **Windows**, **macOS**, or **Linux** and adjust the following commands accordingly.

---

## Step 2: Verify Python is Installed

Run the following command to verify if Python 3.10+ is available:

**Windows:**
```powershell
python --version
```
If that doesn't work, try:
```powershell
python3 --version
```
If that doesn't work, try:
```powershell
py --version
```

**macOS / Linux:**
```bash
python3 --version
```

**If Python is NOT installed**, proceed to Step 2.1. If it's already installed (version 3.10 or higher), skip to Step 3.

---

## Step 2.1: Install Python (only if not installed)

### Windows

1. Download Python from https://www.python.org/downloads/
2. Run the installer. **IMPORTANT**: Check the **"Add Python to PATH"** box before installing.
3. Alternatively, if `winget` is available:
```powershell
winget install -e --id Python.Python.3.12
```
4. Or with Chocolatey:
```powershell
choco install python3
```
5. Close and reopen the terminal so the PATH updates.
6. Verify with:
```powershell
python --version
```

### macOS

```bash
# With Homebrew (recommended)
brew install python@3.12

# Verify
python3 --version
```

If Homebrew is not installed:
```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
brew install python@3.12
```

### Linux (Debian/Ubuntu 22.04 or newer)

```bash
sudo apt update
sudo apt install -y python3 python3-pip python3-venv

# Verify
python3 --version
```

### Linux (Fedora)

```bash
sudo dnf install -y python3 python3-pip

# Verify
python3 --version
```

### Linux (RHEL 9)

```bash
sudo dnf install python3.12 python3.12-pip

# Verify
python3.12 --version
```

### Linux (Arch Linux)

```bash
sudo pacman -S python python-pip

# Verify
python --version
```

### Linux (Alpine Linux)

```bash
apk add python3 py3-pip

# Verify
python3 --version
```

---

## Step 2.2: Verify Python is in the PATH

After installing, confirm Python is accessible from any terminal:

**Windows:**
```powershell
python --version
pip --version
```

If `python` is not recognized but was installed correctly, manually add it to PATH:
```powershell
# Find where Python was installed
where.exe python
# Or check typical locations:
# C:\Users\<USERNAME>\AppData\Local\Programs\Python\Python312\
# C:\Python312\

# Add to user PATH (adjust the path based on your installation):
$pythonPath = "$env:LOCALAPPDATA\Programs\Python\Python312"
$scriptsPath = "$pythonPath\Scripts"
[Environment]::SetEnvironmentVariable("Path", "$env:Path;$pythonPath;$scriptsPath", "User")
```
Restart the terminal after modifying PATH.

**macOS / Linux:**
```bash
which python3
python3 --version
pip3 --version
```

---

## Step 3: Install the MarkItDown Library

Once Python is confirmed and working, install MarkItDown with all dependencies:

**Windows:**
```powershell
pip install "markitdown[all]"
```

**macOS / Linux:**
```bash
pip3 install 'markitdown[all]'
```

> **Note:** If you have permission issues on Linux/macOS, use:
> ```bash
> pip3 install --user 'markitdown[all]'
> ```

Verify it was installed correctly:
```bash
python -c "from markitdown import MarkItDown; print('MarkItDown installed successfully')"
```

---

## Step 4: Install OCRmyPDF (for Scanned PDFs)

OCRmyPDF adds an OCR text layer to scanned PDFs (images), generating a PDF where text is selectable and searchable. This resulting PDF is then converted to Markdown with MarkItDown.

**System requirements:** OCRmyPDF needs **Tesseract OCR** and **Ghostscript** as external system dependencies. These CANNOT be installed with pip.

### Windows (Native)

> **Note:** Administrator privileges are required for some steps. Only 64-bit Windows is supported.

#### Option A: With winget (recommended)
```powershell
# Install Tesseract OCR
# IMPORTANT: During installation, select "Additional language data"
# and check ALL languages for universal OCR support.
winget install -e --id UB-Mannheim.TesseractOCR

# If you already installed Tesseract without all languages, download ALL
# .traineddata files from:
# https://github.com/tesseract-ocr/tessdata/
# and place them in: C:\Program Files\Tesseract-OCR\tessdata\
# You can download them all at once by cloning the repository:
# git clone https://github.com/tesseract-ocr/tessdata.git
# and copying the .traineddata files to Tesseract's tessdata folder.

# Ghostscript: Must be installed manually from:
# https://ghostscript.com/releases/gsdnld.html
# (Ghostscript no longer supports silent installation since version 10.01.0)

# Install OCRmyPDF with pip
pip install ocrmypdf
```

#### Option B: With Chocolatey
```powershell
choco install python3
choco install --pre tesseract
choco install pngquant  # optional, for image optimization

# Ghostscript: Download manually from https://ghostscript.com/releases/gsdnld.html

# Install ALL Tesseract languages:
# Download all .traineddata from https://github.com/tesseract-ocr/tessdata/
# and copy them to your Tesseract installation's tessdata folder.

pip install ocrmypdf
```

> **Note:** OCRmyPDF on Windows checks the Windows Registry and standard Program Files locations to find Tesseract and Ghostscript. To override the detected versions, you can modify the PATH environment variable.

#### Option C: With WSL (Windows Subsystem for Linux)
```powershell
# If you prefer WSL, install Ubuntu and follow the Linux instructions:
wsl sudo apt install ocrmypdf

# Create symlink for Windows access
wsl sudo ln -s /home/$USER/.local/bin/ocrmypdf /usr/local/bin/ocrmypdf

# Verify
wsl ocrmypdf --version
```

### macOS

#### With Homebrew (recommended)
```bash
brew install ocrmypdf

# This automatically installs Tesseract, Ghostscript, and all dependencies.
# English is included by default.
# Language packs will be installed in Step 4.1.

# Verify
ocrmypdf --version
```

#### With MacPorts
```bash
sudo port install ocrmypdf

# Note: You'll need to install Tesseract language packs separately
# See: https://ports.macports.org/ and search for "tesseract"

# Verify
ocrmypdf --version
```

#### Manual installation on macOS
```bash
# If you need a more recent version than Homebrew's:
brew update
# Install base dependencies
brew install tesseract ghostscript

# Language packs will be installed in Step 4.1.

# Install OCRmyPDF via pip
pip3 install ocrmypdf

# Verify
ocrmypdf --version
```

### Linux (Debian/Ubuntu 22.04 or newer)

```bash
sudo apt install ocrmypdf

# Language packs will be installed in Step 4.1.

# Verify
ocrmypdf --version
```

To install the latest version on Ubuntu 22.04/24.04 LTS:
```bash
# Install system dependencies first
sudo apt-get update
sudo apt-get -y install ocrmypdf

# Language packs will be installed in Step 4.1.

# Update to the latest version with pip
pip3 install --user --upgrade ocrmypdf
```

### Linux (Fedora)

```bash
sudo dnf install ocrmypdf tesseract-osd

# Language packs will be installed in Step 4.1.

# Verify
ocrmypdf --version
```

### Linux (RHEL 9)

```bash
# Install system dependencies
sudo dnf install ghostscript tesseract

# Language packs will be installed in Step 4.1.

# Install OCRmyPDF in a virtual environment
python3.12 -m venv .venv
source .venv/bin/activate
pip install ocrmypdf

# Verify
ocrmypdf --version
```

### Linux (Arch Linux)

```bash
# Download and install from AUR
curl -O https://aur.archlinux.org/cgit/aur.git/snapshot/ocrmypdf.tar.gz
tar xvzf ocrmypdf.tar.gz
cd ocrmypdf
makepkg -sri

# Language packs will be installed in Step 4.1.

# Verify
ocrmypdf --version
```

### Linux (Alpine Linux)

```bash
apk add ocrmypdf

# Language packs will be installed in Step 4.1.

# Verify
ocrmypdf --version
```

### Linux (Gentoo)

```bash
eselect repository enable guru
emaint sync --repo guru
emerge --ask app-text/OCRmyPDF
```

### Installation with Homebrew (macOS AND Linux)

Homebrew works on both macOS and Linux. It's an excellent option when your distribution's package version is outdated:

```bash
brew install ocrmypdf

# Includes Tesseract, Ghostscript, and all dependencies.
# Language packs will be installed in Step 4.1.
```

---

## Step 4.1: Install Language Packs for Tesseract (OCR)

Tesseract needs language packs to recognize text in scanned documents. English (`eng`) is generally included by default, but **you need to install the languages you'll use**.

### ⏸️ MANDATORY PAUSE — Ask the User

**Before installing any language, STOP and ask the user:**

> **What language(s) do you want to install for OCR transcription of scanned documents?**
>
> You can tell me the languages by name (e.g., "Spanish", "French", "Simplified Chinese") and I'll look up the correct codes.
>
> Examples:
> - "Spanish and English"
> - "just English"
> - "Spanish, French, and Portuguese"
> - "all" (installs all 120+ available languages)

**Wait for the user's response.** Once they respond:

1. Interpret the requested languages.
2. Look up the corresponding codes in the **Language Reference Table** in `references/ocr-languages.md`.
3. Run the installation for the operating system (see below).

> **Note:** If the user says "all", install all languages using the corresponding batch install commands.

### Installation by Operating System

#### Windows

Language files are downloaded from: https://github.com/tesseract-ocr/tessdata/

```powershell
# For EACH requested language, replace <CODE> with the code (e.g., spa, fra, deu):

# 1. Download
curl.exe -L -o "$env:TEMP\<CODE>.traineddata" "https://github.com/tesseract-ocr/tessdata/raw/main/<CODE>.traineddata"

# 2. Copy to Tesseract (requires Administrator)
Start-Process powershell -Verb RunAs -ArgumentList "-Command Copy-Item '$env:TEMP\<CODE>.traineddata' 'C:\Program Files\Tesseract-OCR\tessdata\<CODE>.traineddata' -Force" -Wait

# 3. Clean up temp file
Remove-Item "$env:TEMP\<CODE>.traineddata" -Force
```

**To install multiple languages at once:**
```powershell
$languages = @("spa", "fra", "deu")  # Adjust based on user's request

foreach ($lang in $languages) {
    Write-Host "Downloading $lang..."
    curl.exe -L -o "$env:TEMP\$lang.traineddata" "https://github.com/tesseract-ocr/tessdata/raw/main/$lang.traineddata"
}

Start-Process powershell -Verb RunAs -ArgumentList "-Command Get-ChildItem '$env:TEMP\*.traineddata' | Copy-Item -Destination 'C:\Program Files\Tesseract-OCR\tessdata\' -Force" -Wait
Remove-Item "$env:TEMP\*.traineddata" -Force
```

**If the user asks for "all":**
```powershell
# Option 1: Reinstall Tesseract with winget and select all languages
winget install -e --id UB-Mannheim.TesseractOCR
# During installation, expand "Additional language data" and select ALL.

# Option 2: Clone the complete tessdata repository
git clone https://github.com/tesseract-ocr/tessdata.git
Start-Process powershell -Verb RunAs -ArgumentList "-Command Copy-Item 'tessdata\*.traineddata' 'C:\Program Files\Tesseract-OCR\tessdata\' -Force" -Wait
Remove-Item -Recurse -Force tessdata
```

#### macOS (Homebrew)

```bash
# Homebrew only allows installing ALL languages at once (not individual ones)
brew install tesseract-lang
```

#### macOS (MacPorts)

```bash
# Install a specific language (replace <CODE>):
sudo port install tesseract-<CODE>

# Example: Spanish
sudo port install tesseract-spa
```

#### Linux (Debian/Ubuntu)

```bash
# Install a specific language:
sudo apt install tesseract-ocr-<CODE>

# Example: Spanish
sudo apt install tesseract-ocr-spa

# If the user asks for "all":
sudo apt install tesseract-ocr-all
```

#### Linux (Fedora)

```bash
# Install a specific language:
sudo dnf install tesseract-langpack-<CODE>

# Example: Spanish
sudo dnf install tesseract-langpack-spa

# If the user asks for "all":
sudo dnf install tesseract-langpack-*
```

#### Linux (Arch Linux)

```bash
# Install a specific language:
sudo pacman -S tesseract-data-<CODE>

# Example: Spanish
sudo pacman -S tesseract-data-spa

# If the user asks for "all":
sudo pacman -S $(pacman -Ssq tesseract-data)
```

### Verify Installed Languages

After installing, verify the languages appear:

**Windows:**
```powershell
& "C:\Program Files\Tesseract-OCR\tesseract.exe" --list-langs
```

**macOS / Linux:**
```bash
tesseract --list-langs
```

> **Need to add more languages later?** See `references/ocr-languages.md` for detailed instructions on how to add languages at any time.

---

## Step 4.2: Verify the OCRmyPDF Installation

```bash
# Verify OCRmyPDF works
ocrmypdf --version

# Verify Tesseract is available
tesseract --version

# Verify Ghostscript is available
gs --version          # macOS/Linux
gswin64c --version    # Windows
```

If everything works, you should see version numbers for each program.

---

## Filename Normalization

The `convert_to_markdown.py` script includes a normalization function that is automatically applied to files. The rules are:

- Removes accents (`é` → `e`, `ñ` → `n`, `ü` → `u`)
- Replaces spaces with underscores (`_`)
- Removes special characters (parentheses, commas, extra periods, etc.)
- Converts to lowercase
- Only allows: `a-z`, `0-9`, `_`, `-`

**Example:**
```
Before:  My Book (2024 Edition) - Chapter.pdf
After:   my_book_2024_edition_-_chapter.pdf
```

---

## Supported Formats

| Format | Extensions | Tool |
|--------|-----------|------|
| PDF (with text) | `.pdf` | MarkItDown directly |
| PDF (scanned/images) | `.pdf` | OCRmyPDF → MarkItDown |
| Word | `.docx` | MarkItDown |
| PowerPoint | `.pptx` | MarkItDown |
| Excel | `.xlsx`, `.xls` | MarkItDown |
| EPUB | `.epub` | MarkItDown |
| HTML | `.html`, `.htm` | MarkItDown |
| Text | `.csv`, `.json`, `.xml`, `.txt` | MarkItDown |
| Images | `.jpg`, `.png`, `.gif`, `.bmp`, `.tiff` | MarkItDown |
| Audio | `.wav`, `.mp3` | MarkItDown |
| ZIP | `.zip` (processes internal contents) | MarkItDown |

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| `python` not recognized | Verify Python is in PATH (Step 2.2) |
| `ModuleNotFoundError: markitdown` | Run `pip install "markitdown[all]"` |
| `ModuleNotFoundError: ocrmypdf` | Run `pip install ocrmypdf` |
| `tesseract` not recognized | Install Tesseract OCR for your OS (Step 4) |
| `gs` / `gswin64c` not recognized | Install Ghostscript for your OS (Step 4) |
| Permission error during install | Use `pip install --user` or run as administrator |
| PDF doesn't convert well (garbled text) | It's a scanned PDF. Use the `--ocr` flag to process it with OCRmyPDF first |
| OCR produces text in wrong language | Install the correct language pack for Tesseract (Step 4.1) and use `-l` when running |
| Empty file after converting | The file may be protected, corrupt, or an unsupported format |
| 32-bit Windows not supported | OCRmyPDF and Tesseract only support 64-bit Windows |

---

## Quick Installation Summary

```
1. Detect OS          → Windows / macOS / Linux
2. Verify Python      → python --version (3.10+)
3. Install Python     → (only if missing) winget / brew / apt / dnf
4. Verify PATH        → python accessible from terminal
5. Install MarkItDown → pip install "markitdown[all]"
6. Install OCRmyPDF   → Per OS (includes Tesseract + Ghostscript)
7. Tesseract Langs    → Install needed language packs
8. Verify everything  → python -c "from markitdown import MarkItDown; print('OK')"
                        → ocrmypdf --version
```
