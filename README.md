# FuckingFast Link Extractor

A lightweight, dependency-free Python tool to automate the extraction of direct download links from `fuckingfast.co` landing pages. Ideal for batch processing large lists of URLs (e.g., game repacks).

## 🚀 Features
- **Batch Processing:** Reads multiple URLs from a text file.
- **Direct Link Extraction:** Automatically finds the hidden `https://dl.fuckingfast.co/...` URL.
- **No External Libraries:** Uses standard Python libraries and `curl` to bypass basic bot protection.
- **Output Export:** Saves all direct links to a clean text file for use in download managers like JDownloader 2.

## 🛠️ Installation

### 1. Install Python (If not already installed)
This tool requires **Python 3.x**. Follow the steps for your OS:

#### Windows
1. Download the latest installer from [python.org](https://www.python.org/downloads/windows/).
2. **IMPORTANT:** Check the box that says **"Add Python to PATH"** before clicking "Install Now".
3. Open a Command Prompt and type `python --version` to verify.

#### Linux (Ubuntu/Debian)
```bash
sudo apt update
sudo apt install python3 python3-pip curl
```

#### macOS
```bash
brew install python
```

### 2. Setup the Project
#### Using Bash (Git Bash, Linux, Mac)
```bash
git clone https://github.com/md-ward/fuckingfast-extractor.git
cd fuckingfast-extractor
chmod +x install.sh run.sh
./install.sh
```

#### Windows (Command Prompt / PowerShell)
1. Download or clone this repository.
2. No further setup is required as the script uses standard Python libraries.

## 📖 How to Use

### 1. Prepare your links
Create a file named `links.txt` in the project folder and paste your `fuckingfast.co` URLs (one per line).

Example `links.txt`:
```text
https://fuckingfast.co/tu498dk1d7ab#Part1
https://fuckingfast.co/o4hij09fmd3g#Part2
```

### 2. Run the Extractor

**Using Bash:**
```bash
./run.sh
```

**Using Windows (Double-click):**
Run the `run.bat` file.

**Using Python directly:**
```bash
python extract_links.py
```

### 3. Get your results
All successfully extracted direct links will be saved in `direct_links.txt`. You can copy these directly into JDownloader 2 or any other downloader.

## 🧪 Requirements
- **Python 3.x**
- **curl** (Standard on Windows 10/11 and most Linux distros)

## ⚖️ License
MIT License - See [LICENSE](LICENSE) for details.

## ⚠️ Disclaimer
This tool is for educational purposes only. Always respect the Terms of Service of the websites you interact with.
