# Superclaims AI Medical Claim Processor

Welcome to the Superclaims AI pipeline! This project is a high-speed, fully local artificial intelligence system built to process messy, scanned medical documents (like PDFs made of pictures) and turn them into clean, structured data.

### How It Works
1. A Local OCR Scanner instantly reads the text from the scanned pictures.
2. An AI Sorter analyzes every page and tags it by document type.
3. Three Parallel AI Experts (ID, Discharge, and Billing) extract the specific data.
4. A Premium Web Dashboard displays the results in a beautiful, easy-to-read format.

---

## Part 1: Mandatory Software Setup
Before running the code, you must install the local scanner and get your AI key.

### 1. Install Tesseract OCR (The Scanner)
Because medical PDFs are often scanned pictures instead of digital text, this project requires a physical scanner installed on your Windows computer.
- Download the official Windows installer here: [https://github.com/UB-Mannheim/tesseract/releases/download/v5.3.3/tesseract-ocr-w64-setup-5.3.3.20231005.exe](https://github.com/UB-Mannheim/tesseract/releases/download/v5.3.3/tesseract-ocr-w64-setup-5.3.3.20231005.exe)
- Run the downloaded file and click Next through the setup.
- Do not change the installation folder. Leave it as C:\Program Files\Tesseract-OCR

### 2. Get Your Free Groq API Key (The Brain)
This project uses Groq's high-speed AI models to understand the text.
- Go to [https://console.groq.com](https://console.groq.com) and log in.
- Click on API Keys on the left menu.
- Click Create API Key and copy your new secret password.

---

## Part 2: Project Setup

### 1. Organize Your Folder
Create a folder for this project and make sure all 5 of these files are inside it:
- main.py (The backend server and OCR scanner)
- graph.py (The LangGraph workflow manager)
- agents.py (The AI worker instructions)
- models.py (The strict data templates)
- app.py (The beautiful Streamlit website)

### 2. Install the Python Tools
Open a terminal inside your project folder and run this exact command to download all the required tools:

```bash
python -m pip install fastapi uvicorn langgraph langchain-groq python-multipart pydantic pymupdf pytesseract pillow streamlit requests
3. Add Your Secret Key
Open the agents.py file in your code editor. At the very top of the file, find the line that says os.environ["GROQ_API_KEY"]. Replace the placeholder text with your actual Groq API key that you copied earlier. Save the file.

Part 3: How To Run The Application
This is a full-stack application, which means you need to run the Backend Server and the Frontend Website at the same time. You will need TWO terminal windows open.

Terminal 1: Start the Backend Factory
Open your first terminal, make sure you are inside your project folder, and run:

Bash
python main.py
Wait until the terminal says "Application startup complete". Leave this window open and running! This is the engine of the application.

Terminal 2: Start the Frontend Website
Open a brand new, second terminal window. Make sure you are inside your project folder, and run:

Bash
python -m streamlit run app.py
This command will automatically open a beautiful, premium web dashboard in your internet browser.

Part 4: Using the Dashboard
Open the web browser window that Streamlit just created.

Type in a Claim ID if you wish.

Upload a scanned PDF file containing medical records, IDs, or itemized bills.

Click the Process Claim button.

A live status box will appear, showing you exactly what the AI pipeline is doing in real-time.

Once finished, the dashboard will display the patient's identity, discharge summary, and an itemized breakdown of the hospital bill!