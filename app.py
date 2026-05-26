import os
import sqlite3
from flask import Flask, redirect, render_template, request, Response, url_for, session, flash
import os
import mimetypes
import pandas as pd
from pathlib import Path
from werkzeug.utils import secure_filename
# Libraries for specific formats
from PyPDF2 import PdfReader
from docx import Document
from bs4 import BeautifulSoup
from PIL import Image
import pytesseract
import pypandoc

UPLOAD_FOLDER = "uploads"

app = Flask(__name__)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
app.secret_key ='hello'

# --------------------------db---------------------------

def get_conn_db():
    conn = sqlite3.connect('user.db')
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with app.app_context():
        conn = get_conn_db()
        cursor = conn.cursor()
        
        cursor.execute(
            '''
            CREATE TABLE IF NOT EXISTS user(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                fullname TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            '''
        )
        
        conn.commit()
        conn.close()
        
        
init_db()

# ------------------Routes-------------------------

@app.route('/register',methods=['GET','POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        fullname = request.form['fullname']
        email = request.form['email']
        
        conn = get_conn_db()
        cursor = conn.cursor()
        
        try:
            cursor.execute('INSERT INTO user (username, password, email, fullname) VALUES(?,?,?,?)',
                           (username, password, email, fullname))
            conn.commit()
            flash('Registeration successfull')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash('Username or email already exists')
        finally:
            conn.close()
    return render_template('register.html')

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        conn = get_conn_db()
        cursor = conn.cursor()
        
        try: 
            cursor.execute('SELECT * FROM user WHERE username = ?',(username,))
            user = cursor.fetchone()
            conn.close()
            
            if user and password == user['password']:
                session['id'] = user['id']
                return redirect(url_for('home'))

            else:
                flash('Invalid username and password')
                
        except:
            flash('Database not available')
            return redirect(url_for('register'))
    return render_template('login.html')
    
    
@app.route("/")
def index():
    return render_template('index.html')


@app.route("/home",methods=['POST','GET'])
def home():
    if 'id' not in session:
        return redirect(url_for('login'))
    output=""
    file_type=""
    if request.method == 'POST':
        
        file = request.files['uploaded_file']
        
        if file.filename == "":
            flash('no file is uploaded')
            
        filename = secure_filename(file.filename)
        file_path = os.path.join(app.config['UPLOAD_FOLDER'],filename)
        print(file_path, 'file path -------')
        file_split = file_path.rsplit('.',1)
        file_type = file_split[-1]
        print(file_type, 'this is file_type')
        file.save(file_path)
        flash('file is uploaded')
        output = extract_text(file_path=file_path)
        if str(output) == "":
            flash('nothing is extracted')

    return render_template('home.html',name=output,file_format=file_type)

def extract_text(file_path: str) -> str:
    """
    Extract text from various document formats automatically.
    """
    file_path = Path(file_path)
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    # Guess file type
    mime_type, _ = mimetypes.guess_type(file_path)
    ext = file_path.suffix.lower()
    text = ""

    try:
        # ----------- PDF -----------
        if ext == ".pdf":
            reader = PdfReader(file_path)
            text = "\n".join(page.extract_text() or "" for page in reader.pages)

        # ----------- DOCX -----------
        elif ext == ".docx":
            doc = Document(file_path)
            text = "\n".join(p.text for p in doc.paragraphs)

        # ----------- TXT -----------
        elif ext in [".txt", ".log"]:
            text = file_path.read_text(encoding="utf-8", errors="ignore")

        # ----------- CSV / XLSX -----------
        elif ext in [".csv", ".xlsx"]:
            df = pd.read_excel(file_path) if ext == ".xlsx" else pd.read_csv(file_path)
            text = df.to_string(index=False)

        # ----------- HTML -----------
        elif ext in [".html", ".htm"]:
            with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                soup = BeautifulSoup(f, "html.parser")
            text = soup.get_text(separator="\n")

        # ----------- Image (OCR) -----------
        elif ext in [".png", ".jpg", ".jpeg", ".tiff", ".bmp"]:
            img = Image.open(file_path)
            text = pytesseract.image_to_string(img)

        # ----------- ODT, RTF, EPUB, etc. (via Pandoc) -----------
        elif ext in [".odt", ".rtf", ".epub"]:
            text = pypandoc.convert_text(str(file_path), "plain", format="auto")

        else:
            raise ValueError(f"Unsupported file type: {ext}")

    except Exception as e:
        raise RuntimeError(f"Failed to extract text from {file_path}: {e}")

    return text.strip()


if __name__ == '__main__':
    app.run(debug=True)
    