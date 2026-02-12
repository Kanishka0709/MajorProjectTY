from flask import Flask, render_template, request, jsonify
import pytesseract
from PIL import Image
import os
from gtts import gTTS

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'

# Windows Tesseract path (fix if needed)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\tesseract-main\tesseract-main\tesseract.exe"
page_text_global = ""

# ---------------- HOME ROUTE ----------------
@app.route('/')
def index():
    return render_template('index.html')

# ---------------- UPLOAD ROUTE ----------------
@app.route('/upload', methods=['POST'])
def upload():
    global page_text_global
    
    file = request.files['image']
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(filepath)

    img = Image.open(filepath)
    text = pytesseract.image_to_string(img)

    page_text_global = text

    return jsonify({"message": "Image processed successfully!"})

# ---------------- EXPLAIN ROUTE ----------------
@app.route('/explain', methods=['POST'])
def explain():
    label = request.json['label']
    grade = request.json['grade']
    simplify = request.json['simplify']

    explanations = {
        "Evaporation": {
            "3": "Evaporation means water gets heated by the Sun and turns into gas that goes up in the sky.",
            "6": "Evaporation is the process where water changes into water vapor due to heat from the Sun.",
            "9": "Evaporation is a physical process in which liquid water absorbs heat energy and converts into gaseous water vapor."
        },
        "Condensation": {
            "3": "Condensation happens when water vapor gets cold and turns into tiny drops to form clouds.",
            "6": "Condensation is the process where water vapor cools and forms liquid droplets, creating clouds.",
            "9": "Condensation occurs when water vapor loses thermal energy and changes back into liquid droplets."
        },
        "Precipitation": {
            "3": "Precipitation is when water falls from clouds as rain.",
            "6": "Precipitation occurs when water droplets in clouds become heavy and fall as rain.",
            "9": "Precipitation is the process by which condensed water in clouds falls to Earth due to gravity."
        }
    }

    explanation = explanations[label][grade]

    if simplify:
        explanation = "In simple words: " + explanation

    return jsonify({"explanation": explanation})

# ---------------- SPEAK ROUTE ----------------
@app.route('/speak', methods=['POST'])
def speak():
    text = request.json['text']
    tts = gTTS(text)
    tts.save("static/output.mp3")
    return jsonify({"audio": "/static/output.mp3"})

# ---------------- RUN APP ----------------
if __name__ == '__main__':
    app.run(debug=True)
