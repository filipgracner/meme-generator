from flask import Flask, render_template, request
from PIL import Image, ImageDraw, ImageFont
import os

IS_DOCKER = os.environ.get("DOCKER_ENV", "false").lower() == "true"

app = Flask(__name__)

@app.route("/", methods=["GET"])

def form_page():
    return render_template("index.html", is_docker=IS_DOCKER)


@app.route("/generate-meme", methods=["POST"])

def generate_meme():
    image = request.files["image"]
    top_text = request.form["top_text"]
    bottom_text = request.form["bottom_text"]
    
    if not image or image.filename == "":
        return "Manjka slika", 400
    
    if not top_text and not bottom_text:
        return "Meme mora vsebovati vsaj en napis", 400
    
    
    img = Image.open(image.stream)
    draw = ImageDraw.Draw(img)
    font = ImageFont.truetype("dejavu-sans.bold.ttf", size=23)
    
    margin = 50

    if top_text:
        box = draw.textbbox((0, 0), top_text, font=font)
        text_width = box[2]     # desna koordinata
        x = (img.width - text_width) // 2
        draw.text((x, margin), top_text, fill="white", font=font, stroke_width=3, stroke_fill="black")

    if bottom_text:
        box = draw.textbbox((0, 0), bottom_text, font=font)
        text_width = box[2]
        text_height = box[3]    # spodnja koordinata
        x = (img.width - text_width) // 2
        y = img.height - text_height - margin
        draw.text((x, y), bottom_text, fill="white", font=font, stroke_width=3, stroke_fill="black")
    
    
    os.makedirs("static", exist_ok=True)
    img.save("static/meme.png")
    
    return render_template("result.html", meme_path="meme.png", is_docker=IS_DOCKER)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)