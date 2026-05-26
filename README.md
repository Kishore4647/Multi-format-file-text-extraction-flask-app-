📂 Universal File Text Extractor (Flask)

A Flask-based web application that allows users to upload files and extract text content from multiple document formats such as PDF, DOCX, CSV, Excel, Images (OCR), HTML, TXT, EPUB, RTF, and more.

🚀 Features
🔐 User Registration & Login Authentication
📄 Extract text from multiple file formats
🖼 OCR support for images using Tesseract
📊 Read CSV & Excel files
🌐 Extract content from HTML files
📚 Support for EPUB, ODT, and RTF using Pandoc
💾 SQLite database integration
📁 Secure file uploads with Flask
🛠 Supported File Formats
Format	Support
PDF	✅
DOCX	✅
TXT / LOG	✅
CSV	✅
XLSX	✅
HTML / HTM	✅
PNG / JPG / JPEG / TIFF / BMP	✅ (OCR)
ODT / RTF / EPUB	✅
📦 Technologies Used
Python
Flask
SQLite3
Pandas
PyPDF2
python-docx
BeautifulSoup4
Pillow (PIL)
pytesseract
pypandoc
📁 Project Structure
project/
│
├── app.py
├── user.db
├── uploads/
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   └── home.html
│
├── static/
│
└── requirements.txt
⚙️ Installation
1️⃣ Clone the Repository
git clone https://github.com/your-username/file-text-extractor.git

cd file-text-extractor
2️⃣ Create Virtual Environment
python -m venv venv

Activate virtual environment:

Windows
venv\Scripts\activate
Linux / macOS
source venv/bin/activate
3️⃣ Install Dependencies
pip install -r requirements.txt
4️⃣ Install Tesseract OCR
Windows

Download and install:

https://github.com/tesseract-ocr/tesseract
Ubuntu
sudo apt install tesseract-ocr
macOS
brew install tesseract
5️⃣ Install Pandoc
Ubuntu
sudo apt install pandoc
macOS
brew install pandoc
Windows

Download from:

https://pandoc.org/installing.html
▶️ Run the Application
python app.py

Open browser:

http://127.0.0.1:5000
🔑 Authentication

Users can:

Register new accounts
Login securely
Upload files after authentication
📄 How Text Extraction Works

The application automatically detects file type and uses the appropriate library:

File Type	Library Used
PDF	PyPDF2
DOCX	python-docx
CSV/XLSX	pandas
HTML	BeautifulSoup
Images	pytesseract
EPUB/RTF/ODT	pypandoc
📸 OCR Example

Image files are processed using:

pytesseract.image_to_string(img)

This enables extracting printed text from screenshots, scanned documents, and photos.

🔒 Security Notes
Uses secure_filename() for safe uploads
SQLite handles user storage
Sessions managed with Flask secret key

⚠️ Passwords are currently stored in plain text.
For production, use password hashing with:

from werkzeug.security import generate_password_hash, check_password_hash
🧠 Future Improvements
Password hashing
Drag & drop uploads
File size validation
Download extracted text
AI summarization of extracted content
Multi-language OCR support
REST API support
