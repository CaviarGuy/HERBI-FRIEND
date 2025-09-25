import os
from flask import Flask, request, render_template, redirect, url_for, session
import ollama

app = Flask(__name__)
app.secret_key = "your_secret_key_here"  # Required for session support

# Folders
UPLOAD_FOLDER = "static/uploads"
EXISTING_IMAGES_FOLDER = "images"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(EXISTING_IMAGES_FOLDER, exist_ok=True)

# Model and prompt
model = "llava:7b"
prompt_template = """ You are an agricultural expert.
Look at the plant photo and give a **short, simple answer** a farmer can understand.

Tell:
1. Crop name (if known)
2. Problem in 1 short line
3. How serious (Low / Medium / High)
4. Likely cause (pest, disease, etc.)
5. Exact name of herbicide, pesticide, or product to buy if it will help
6. Simple action if no chemical is needed

Use very simple words. No long explanation.
Format:
Crop:
Problem:
Seriousness:
Cause:
Product to use:
Action:

Rules:
- Under "Products to Use", give at least 2–3 different options (brand + active chemical) if possible.
- Keep words very simple.
- Suggest both chemical and natural/organic options if possible.
- give the quantity to use per acre
- Dosage/quantity is mandatory for each product.
- Use very simple words; easy for less-educated farmers.
- Each line should be short and clear.
- Avoid long paragraphs.

If the problem is weeds, give a herbicide name like:
- Glyphosate
- Atrazine
- 2,4-D

🧪 Summary of Active product used and Uses

Glyphosate: A non-selective herbicide effective against a wide range of weeds. 
cropscience.bayer.in

2,4-D Amine Salt: Selective herbicide used for controlling broadleaf weeds in cereals. 
UPL-LTD

Bispyribac Sodium: Used for controlling grass and broadleaf weeds in rice. 
UPL-LTD

Oxyflourfen: Pre-emergent herbicide effective against a broad spectrum of weeds. 
UPL-LTD

Glufosinate Ammonium: Non-selective herbicide used for broad-spectrum weed control. 
UPL-LTD

Isoflex® active + Metribuzin: A dual-mode herbicide effective against various weeds. 
FMC Ag US

Pretilachlor: Selective herbicide used for controlling grasses and some sedges in paddy. 
NACL Industries Limited

Anilofos: Used for controlling weeds in rice and soybean. 
Wikipedia

Butachlor: Selective herbicide for controlling annual grasses and some broad-leaved weeds in rice.


...
"""
# Routes
@app.route("/", methods=["GET"])
def index():
    existing_images = os.listdir(EXISTING_IMAGES_FOLDER)
    result = session.pop("result", None)  # Show result only once
    return render_template("index.html", existing_images=existing_images, result=result)

@app.route("/upload", methods=["POST"])
def upload():
    if "image" not in request.files or request.files["image"].filename == "":
        return "No image uploaded", 400

    file = request.files["image"]
    filename = file.filename
    filepath = os.path.join(UPLOAD_FOLDER, filename)
    file.save(filepath)

    # Optional: copy to EXISTING_IMAGES_FOLDER to persist in gallery
    import shutil
    shutil.copy(filepath, os.path.join(EXISTING_IMAGES_FOLDER, filename))

    try:
        response = ollama.generate(
            model=model,
            prompt=prompt_template,
            images=[filepath]
        )
        session["result"] = response["response"].strip()
    except Exception as e:
        session["result"] = f"Error: {str(e)}"

    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
