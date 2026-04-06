from fastapi import FastAPI, UploadFile, Form, File
import uvicorn
import fitz  # PyMuPDF tool
import pytesseract
from PIL import Image
from graph import app_graph
import io

# --- 🚨 IMPORTANT: Tell Python exactly where you installed the new scanner! ---
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

app = FastAPI(title="Superclaims Processor")

@app.post("/api/process")
async def process_claim(
    claim_id: str = Form(...),
    file: UploadFile = File(...)
):
    print("\n--- 📦 NEW PACKAGE ARRIVED! ---")
    contents = await file.read()

    # Open the heavy book
    pdf = fitz.open(stream=contents, filetype="pdf")
    pages_dict = {}

    print("🚀 Starting High-Speed Local Scanner...")
    # Let's run every page through the scanner instantly!
    for i, page in enumerate(pdf):

        # 1. Take a high-quality picture of the page
        pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))

        # 2. Convert it into a format the scanner understands
        img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)

        # 3. Read the text INSTANTLY (No internet, no waiting!)
        text = pytesseract.image_to_string(img)

        print(f"--> Page {i + 1}: Scanned {len(text)} characters!")
        pages_dict[i + 1] = text

    initial_state = {
        "claim_id": claim_id,
        "pages": pages_dict
    }

    print("\n--- 🏭 STARTING LANGGRAPH FACTORY ---")
    result = app_graph.invoke(initial_state)

    print("\n--- ✅ JOB COMPLETE! ---")
    return result.get("final_output", {})

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)