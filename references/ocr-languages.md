# Reference: Adding OCR Languages for Tesseract

## Description

This reference explains how to install additional languages for Tesseract OCR **after** the initial installation. Use it when the user needs to process scanned documents in a language that is not yet installed.

> **Prerequisite:** Tesseract OCR must be installed. If it's not, follow the instructions in `references/install-guide.md` first.

---

## Instructions

### Step 1: Detect the Operating System

Identify whether it's **Windows**, **macOS**, or **Linux**.

**Windows (PowerShell):**
```powershell
$env:OS
```

**macOS / Linux (Bash):**
```bash
uname -s
```

---

### Step 2: Check which languages are installed

**Windows:**
```powershell
# Option 1: List .traineddata files
Get-ChildItem "C:\Program Files\Tesseract-OCR\tessdata" -Filter "*.traineddata" | Select-Object Name

# Option 2: If Tesseract is in PATH
& "C:\Program Files\Tesseract-OCR\tesseract.exe" --list-langs
```

**macOS / Linux:**
```bash
tesseract --list-langs
```

---

### Step 3: Ask the user which language they need

**MANDATORY PAUSE:** Before installing, ask the user:

> **What language(s) do you need to install for OCR?**
> You can tell me the language name (e.g., "Spanish", "French", "Simplified Chinese") and I'll look up the correct code in the reference table.

Wait for the user's response, interpret the requested languages, and look up the corresponding codes in the **Language Reference Table** (below).

---

### Step 4: Install the language based on Operating System

Once the language code is identified (e.g., `spa` for Spanish), run the installation:

#### Windows

Language files are downloaded from: https://github.com/tesseract-ocr/tessdata/

```powershell
# 1. Download the .traineddata file for the desired language
#    Replace <CODE> with the language code (e.g., spa, fra, deu)
curl.exe -L -o "$env:TEMP\<CODE>.traineddata" "https://github.com/tesseract-ocr/tessdata/raw/main/<CODE>.traineddata"

# 2. Copy to Tesseract's tessdata folder (requires Administrator)
#    If you don't have permissions, use Start-Process with -Verb RunAs
Start-Process powershell -Verb RunAs -ArgumentList "-Command Copy-Item '$env:TEMP\<CODE>.traineddata' 'C:\Program Files\Tesseract-OCR\tessdata\<CODE>.traineddata' -Force" -Wait

# 3. Clean up the temporary file
Remove-Item "$env:TEMP\<CODE>.traineddata" -Force

# 4. Verify it was installed
& "C:\Program Files\Tesseract-OCR\tesseract.exe" --list-langs
```

**Complete example for Spanish (`spa`):**
```powershell
curl.exe -L -o "$env:TEMP\spa.traineddata" "https://github.com/tesseract-ocr/tessdata/raw/main/spa.traineddata"
Start-Process powershell -Verb RunAs -ArgumentList "-Command Copy-Item '$env:TEMP\spa.traineddata' 'C:\Program Files\Tesseract-OCR\tessdata\spa.traineddata' -Force" -Wait
Remove-Item "$env:TEMP\spa.traineddata" -Force
```

**To install multiple languages at once on Windows:**
```powershell
# List of codes separated by comma
$languages = @("spa", "fra", "deu", "por", "ita")

foreach ($lang in $languages) {
    Write-Host "Downloading $lang..."
    curl.exe -L -o "$env:TEMP\$lang.traineddata" "https://github.com/tesseract-ocr/tessdata/raw/main/$lang.traineddata"
}

# Copy all (requires Administrator)
Start-Process powershell -Verb RunAs -ArgumentList "-Command Get-ChildItem '$env:TEMP\*.traineddata' | Copy-Item -Destination 'C:\Program Files\Tesseract-OCR\tessdata\' -Force" -Wait

# Clean up temp files
Remove-Item "$env:TEMP\*.traineddata" -Force
```

#### macOS (Homebrew)

```bash
# Install ALL languages at once (recommended)
brew install tesseract-lang
```

> **Note:** On macOS with Homebrew, individual languages cannot be installed separately. It's all or nothing. `brew install tesseract-lang` installs all 120+ languages.

#### macOS (MacPorts)

```bash
# Search available packages
port search tesseract

# Install a specific language (replace <CODE> with the code)
sudo port install tesseract-<CODE>

# Example: Spanish
sudo port install tesseract-spa
```

#### Linux (Debian/Ubuntu)

```bash
# Install a specific language
# Format: tesseract-ocr-<CODE>
sudo apt install tesseract-ocr-<CODE>

# Example: Spanish
sudo apt install tesseract-ocr-spa

# Example: Simplified Chinese
sudo apt install tesseract-ocr-chi-sim

# Install ALL languages at once
sudo apt install tesseract-ocr-all
```

#### Linux (Fedora)

```bash
# Install a specific language
# Format: tesseract-langpack-<CODE>
sudo dnf install tesseract-langpack-<CODE>

# Example: Spanish
sudo dnf install tesseract-langpack-spa

# Install ALL languages
sudo dnf install tesseract-langpack-*
```

#### Linux (Arch Linux)

```bash
# Install a specific language
# Format: tesseract-data-<CODE>
sudo pacman -S tesseract-data-<CODE>

# Example: Spanish
sudo pacman -S tesseract-data-spa

# Install ALL languages
sudo pacman -S $(pacman -Ssq tesseract-data)
```

---

### Step 5: Verify the installation

After installing, confirm that the language appears in the list:

**Windows:**
```powershell
& "C:\Program Files\Tesseract-OCR\tesseract.exe" --list-langs
```

**macOS / Linux:**
```bash
tesseract --list-langs
```

The newly installed language should appear in the list.

---

## Language Reference Table

> **How to use this table:** When the user specifies a language (e.g., "I want to install French"), find the name in the "Language" column and use the value from the "Code" column for installation.

### Western Europe

| Language | Code | Variants |
|----------|------|----------|
| English | `eng` | `enm` (Middle English) |
| Spanish | `spa` | `spa_old` (Old Spanish) |
| French | `fra` | `frm` (Middle French) |
| German | `deu` | `deu_frak` (Fraktur), `deu_latf` (Latin script) |
| Italian | `ita` | `ita_old` (Old Italian) |
| Portuguese | `por` | — |
| Catalan | `cat` | — |
| Galician | `glg` | — |
| Basque | `eus` | — |
| Dutch | `nld` | — |
| West Frisian | `fry` | — |
| Luxembourgish | `ltz` | — |
| Occitan | `oci` | — |
| Breton | `bre` | — |
| Welsh | `cym` | — |
| Irish | `gle` | — |
| Scottish Gaelic | `gla` | — |
| Corsican | `cos` | — |

### Northern Europe

| Language | Code | Variants |
|----------|------|----------|
| Danish | `dan` | `dan_frak` (Fraktur) |
| Swedish | `swe` | — |
| Norwegian | `nor` | — |
| Finnish | `fin` | — |
| Icelandic | `isl` | — |
| Faroese | `fao` | — |
| Estonian | `est` | — |
| Latvian | `lav` | — |
| Lithuanian | `lit` | — |

### Eastern and Central Europe

| Language | Code | Variants |
|----------|------|----------|
| Russian | `rus` | — |
| Polish | `pol` | — |
| Czech | `ces` | — |
| Slovak | `slk` | `slk_frak` (Fraktur) |
| Hungarian | `hun` | — |
| Romanian | `ron` | — |
| Bulgarian | `bul` | — |
| Serbian | `srp` | `srp_latn` (Latin script) |
| Croatian | `hrv` | — |
| Bosnian | `bos` | — |
| Slovenian | `slv` | — |
| Macedonian | `mkd` | — |
| Ukrainian | `ukr` | — |
| Belarusian | `bel` | — |
| Albanian | `sqi` | — |
| Maltese | `mlt` | — |

### Eastern Europe / Central Asia

| Language | Code | Variants |
|----------|------|----------|
| Turkish | `tur` | — |
| Azerbaijani | `aze` | `aze_cyrl` (Cyrillic) |
| Kazakh | `kaz` | — |
| Kyrgyz | `kir` | — |
| Uzbek | `uzb` | `uzb_cyrl` (Cyrillic) |
| Tajik | `tgk` | — |
| Turkmen | `tuk` | — |
| Georgian | `kat` | `kat_old` (Old Georgian) |
| Armenian | `hye` | — |

### East Asia

| Language | Code | Variants |
|----------|------|----------|
| Simplified Chinese | `chi_sim` | `chi_sim_vert` (vertical) |
| Traditional Chinese | `chi_tra` | `chi_tra_vert` (vertical) |
| Japanese | `jpn` | `jpn_vert` (vertical) |
| Korean | `kor` | `kor_vert` (vertical) |
| Mongolian | `mon` | — |
| Tibetan | `bod` | — |

### South Asia

| Language | Code |
|----------|------|
| Hindi | `hin` |
| Bengali | `ben` |
| Tamil | `tam` |
| Telugu | `tel` |
| Kannada | `kan` |
| Malayalam | `mal` |
| Gujarati | `guj` |
| Marathi | `mar` |
| Punjabi | `pan` |
| Oriya | `ori` |
| Assamese | `asm` |
| Nepali | `nep` |
| Sanskrit | `san` |
| Sinhala | `sin` |
| Dhivehi (Maldivian) | `div` |
| Dzongkha | `dzo` |

### Southeast Asia

| Language | Code |
|----------|------|
| Thai | `tha` |
| Vietnamese | `vie` |
| Indonesian | `ind` |
| Malay | `msa` |
| Filipino (Tagalog) | `fil` |
| Javanese | `jav` |
| Cebuano | `ceb` |
| Khmer (Cambodian) | `khm` |
| Lao | `lao` |
| Burmese | `mya` |

### Middle East

| Language | Code |
|----------|------|
| Arabic | `ara` |
| Hebrew | `heb` |
| Persian (Farsi) | `fas` |
| Kurdish (Kurmanji) | `kmr` |
| Pashto | `pus` |
| Syriac | `syr` |
| Uyghur | `uig` |
| Yiddish | `yid` |

### Africa

| Language | Code |
|----------|------|
| Afrikaans | `afr` |
| Amharic | `amh` |
| Swahili | `swa` |
| Yoruba | `yor` |

### Oceania and Others

| Language | Code |
|----------|------|
| Maori | `mri` |
| Inuktitut | `iku` |
| Cherokee | `chr` |
| Haitian Creole | `hat` |
| Esperanto | `epo` |
| Latin | `lat` |
| Ancient Greek | `grc` |
| Modern Greek | `ell` |

### Special / Scripts

| Code | Description |
|------|-------------|
| `osd` | Orientation and script detection (required by some functions) |
| `equ` | Mathematical equations |

---

## Language file source

All `.traineddata` files are downloaded from Tesseract's official repository:

**URL:** https://github.com/tesseract-ocr/tessdata/

Each file has the format `<CODE>.traineddata` (e.g., `spa.traineddata`, `fra.traineddata`).

To download a specific file directly, the URL is:
```
https://github.com/tesseract-ocr/tessdata/raw/main/<CODE>.traineddata
```

---

## How to use multiple languages in conversion

For documents with more than one language, combine codes with `+` when using the conversion script:

```bash
# Bilingual Spanish-English document
python convert_to_markdown.py "doc.pdf" --ocr --lang spa+eng

# Trilingual French-German-English document
python convert_to_markdown.py "doc.pdf" --ocr --lang fra+deu+eng
```

> **Note:** Adding too many languages can reduce OCR accuracy and increase processing time. Only use the languages actually present in the document.
