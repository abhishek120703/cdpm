from flask import Flask, render_template, request
import os
from src.predict import predict_disease
from src.recommendations import get_recommendation

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files["image"]
        image_path = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(image_path)

        disease, confidence = predict_disease(image_path)
        remedy = get_recommendation(disease)

        return render_template(
            "index.html",
            disease=disease,
            confidence=confidence,
            remedy=remedy
        )

    return render_template("index.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
