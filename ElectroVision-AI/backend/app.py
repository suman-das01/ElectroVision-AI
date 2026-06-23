"""
ElectroVision AI - Backend
A multimodal product understanding system for electronics e-commerce.

Uses:
- CLIP (openai/clip-vit-base-patch32)  -> product category prediction
- BLIP  (Salesforce/blip-image-captioning-base) -> product description generation

Run:
    pip install -r requirements.txt
    python app.py

Then POST an image to http://localhost:5000/analyze
"""

import io
import os
import json
import torch
from flask import Flask, request, jsonify
from flask_cors import CORS
from PIL import Image
from transformers import (
    CLIPProcessor,
    CLIPModel,
    BlipProcessor,
    BlipForConditionalGeneration,
)

# ---------- Optional: Gemini Vision (for brand/model detection) ----------
try:
    from dotenv import load_dotenv
    from pathlib import Path
    dotenv_path = Path(__file__).parent / ".env"
    load_dotenv(dotenv_path=dotenv_path)
except ImportError:
    pass

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")
gemini_enabled = False

if GEMINI_API_KEY:
    import google.generativeai as genai
    genai.configure(api_key=GEMINI_API_KEY)
    gemini_model = genai.GenerativeModel("gemini-1.5-flash")
    gemini_enabled = True
    print("[ElectroVision AI] Gemini Vision enabled (brand/model detection ON).")
else:
    print("[ElectroVision AI] No GEMINI_API_KEY found — brand/model detection OFF. "
          "Set GEMINI_API_KEY in a .env file to enable it.")

app = Flask(__name__)
CORS(app)

device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"[ElectroVision AI] Loading models on device: {device} ...")

# ---------- Load CLIP (category classification) ----------
clip_model = CLIPModel.from_pretrained("openai/clip-vit-base-patch32").to(device)
clip_processor = CLIPProcessor.from_pretrained("openai/clip-vit-base-patch32")

# ---------- Load BLIP (description generation) ----------
blip_processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
blip_model = BlipForConditionalGeneration.from_pretrained(
    "Salesforce/blip-image-captioning-base"
).to(device)

print("[ElectroVision AI] Models loaded successfully.")

# Candidate electronics categories for CLIP zero-shot classification.
# Extend this list to widen product coverage.
CATEGORIES = [
    "smartphone", "laptop", "headphones", "smartwatch", "tablet",
    "bluetooth speaker", "camera", "gaming console", "television",
    "wireless earbuds", "keyboard", "computer mouse", "power bank",
    "router", "smart home device",
]

KEYWORD_BANK = {
    "smartphone": ["Smartphone", "5G Phone", "Touchscreen", "Mobile Device"],
    "laptop": ["Laptop", "Notebook", "Portable Computer", "Ultrabook"],
    "headphones": ["Headphones", "Over-Ear Audio", "Wireless Headphones"],
    "smartwatch": ["Smartwatch", "Wearable Tech", "Fitness Tracker"],
    "tablet": ["Tablet", "Touchscreen Device", "Portable Tablet"],
    "bluetooth speaker": ["Bluetooth Speaker", "Portable Speaker", "Wireless Audio"],
    "camera": ["Digital Camera", "Photography", "Lens"],
    "gaming console": ["Gaming Console", "Video Game System"],
    "television": ["Television", "Smart TV", "Display Panel"],
    "wireless earbuds": ["Earbuds", "TWS", "Wireless Audio"],
    "keyboard": ["Keyboard", "Mechanical Keyboard", "Peripheral"],
    "computer mouse": ["Mouse", "Computer Peripheral"],
    "power bank": ["Power Bank", "Portable Charger", "Battery Pack"],
    "router": ["Router", "Wi-Fi Device", "Networking"],
    "smart home device": ["Smart Home", "IoT Device", "Smart Assistant"],
}


def predict_category(image: Image.Image):
    """Zero-shot category classification using CLIP."""
    inputs = clip_processor(
        text=CATEGORIES, images=image, return_tensors="pt", padding=True
    ).to(device)

    with torch.no_grad():
        outputs = clip_model(**inputs)
        logits_per_image = outputs.logits_per_image
        probs = logits_per_image.softmax(dim=1)[0]

    best_idx = int(torch.argmax(probs).item())
    category = CATEGORIES[best_idx]
    confidence = float(probs[best_idx].item()) * 100
    return category, round(confidence, 2)


def generate_description(image: Image.Image):
    """Natural-language caption generation using BLIP."""
    inputs = blip_processor(image, return_tensors="pt").to(device)
    with torch.no_grad():
        out = blip_model.generate(**inputs, max_new_tokens=40)
    caption = blip_processor.decode(out[0], skip_special_tokens=True)
    return caption


def detect_brand_and_specs(image: Image.Image):
    """
    Uses Gemini Vision to identify brand, model, and visible specs.
    Only runs if GEMINI_API_KEY is configured. Returns None if disabled
    or if the call fails, so the rest of the app keeps working without it.
    """
    if not gemini_enabled:
        return None

    prompt = (
        "You are looking at a photo of an electronics product for an "
        "e-commerce listing. Identify, if visible: the brand name, the "
        "specific model name/number, and any notable visible specs "
        "(e.g. screen size, color, ports). If you are not confident about "
        "the brand or model, say \"Not clearly identifiable\" instead of "
        "guessing. Respond ONLY in this strict JSON format, no extra text:\n"
        '{"brand": "...", "model": "...", "visible_specs": "..."}'
    )
    try:
        response = gemini_model.generate_content([prompt, image])
        text = response.text.strip()
        text = text.replace("```json", "").replace("```", "").strip()
        data = json.loads(text)
        return data
    except Exception as e:
        print(f"[ElectroVision AI] Gemini brand detection failed: {e}")
        return None


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "device": device, "gemini_enabled": gemini_enabled})


@app.route("/analyze", methods=["POST"])
def analyze():
    if "image" not in request.files:
        return jsonify({"error": "No image file provided. Use form field 'image'."}), 400

    file = request.files["image"]
    try:
        image = Image.open(io.BytesIO(file.read())).convert("RGB")
    except Exception as e:
        return jsonify({"error": f"Invalid image file: {e}"}), 400

    category, confidence = predict_category(image)
    description = generate_description(image)
    keywords = KEYWORD_BANK.get(category, [category.title()])
    brand_info = detect_brand_and_specs(image)  # None if Gemini not configured

    result = {
        "product_category": f"Electronics & Gadgets \u2192 {category.title()}",
        "product_description": description.capitalize() + ".",
        "confidence_score": f"{confidence}%",
        "keywords": keywords,
        "brand_detection": brand_info if brand_info else {
            "brand": "Not available (Gemini API key not configured)",
            "model": "Not available",
            "visible_specs": "Not available",
        },
    }
    return jsonify(result)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
