# ElectroVision AI

**A Multimodal Product Understanding System for Electronics E-Commerce**

Prepared by: **Suman Das** — B.Tech CSE (AI & ML)
GEN AI Bootcamp — Day 1 Project (Multimodal AI)

---

## What it does

Upload a photo of an electronics product (phone, laptop, headphones, smartwatch,
etc.) and the system:

1. Predicts the **product category** using **CLIP** (zero-shot image-text matching)
2. Generates a **natural-language product description** using **BLIP**
3. Returns a **confidence score** and relevant **keywords/tags**
4. *(Optional)* Detects **brand, model, and visible specs** using **Gemini Vision**

> Brand/model detection needs a Gemini API key (see setup below). Without it,
> the app still works fully for category + description, just without brand info.

---

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | React + Vite + Tailwind CSS |
| Backend | Flask (Python) |
| AI Models | CLIP + BLIP (local, free) + Gemini Vision (optional, for brand detection) |
| Communication | REST API (multipart/form-data image upload) |

---

## Project Structure

```
ElectroVision-AI/
├── backend/
│   ├── app.py              # Flask API + CLIP/BLIP/Gemini inference
│   ├── requirements.txt
│   └── .env.example        # Copy to .env and add your Gemini key
├── frontend/
│   └── ...
└── README.md
```

---

## How to Run

### 1. Backend (Flask + CLIP + BLIP + optional Gemini)

```bash
cd backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

**To enable brand/model detection (optional but recommended):**

1. Get a free Gemini API key: https://aistudio.google.com/app/apikey
2. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```
3. Open `.env` and paste your key:
   ```
   GEMINI_API_KEY=your_real_key_here
   ```

If you skip this, the app still runs — it just won't show brand/model info.

**Start the backend:**
```bash
python app.py
```

The first run will **download the CLIP and BLIP model weights** (~1–2 GB total)
from Hugging Face — this can take a few minutes depending on your internet speed.

The backend will start at: `http://localhost:5000`

> 💡 **No GPU?** No problem — CLIP/BLIP work on CPU, just slower per request.
> Gemini Vision runs in the cloud, so it's fast regardless of your hardware.


### 2. Frontend (React)

In a **new terminal**:

```bash
cd frontend
npm install
npm run dev
```

Open the URL shown (usually `http://localhost:5173`) in your browser.

### 3. Use it

1. Upload or drag-and-drop a photo of an electronics product
2. Click **"Analyze Product Image"**
3. View the predicted category, AI-generated description, confidence score, and keywords

---

## API Reference

### `POST /analyze`

**Request:** `multipart/form-data` with field `image` (the product photo)

**Response:**
```json
{
  "product_category": "Electronics & Gadgets \u2192 Smartphone",
  "product_description": "A black smartphone with a triple camera setup.",
  "confidence_score": "94.2%",
  "keywords": ["Smartphone", "5G Phone", "Touchscreen", "Mobile Device"],
  "brand_detection": {
    "brand": "Samsung",
    "model": "Galaxy S23",
    "visible_specs": "Triple rear camera, black finish, glass back panel"
  }
}
```
If Gemini is not configured, `brand_detection` fields will say `"Not available"`.

### `GET /health`
Simple health check — returns `{"status": "ok", "device": "cpu" | "cuda"}`

---

## Extending the Project

- **Add more categories**: edit the `CATEGORIES` list in `backend/app.py`
- **Improve descriptions**: swap `Salesforce/blip-image-captioning-base` for
  `Salesforce/blip2-opt-2.7b` (BLIP-2, larger and more detailed, needs more RAM/VRAM)
- **Add a database**: store predictions in SQLite/PostgreSQL for a real catalog
- **Deploy**: host the backend on a GPU server (e.g. Render, Railway, or AWS EC2)
  and the frontend on Vercel/Netlify

---

## Evaluation Metrics (for report/documentation)

| Metric | Purpose | Target |
|---|---|---|
| Accuracy | Category prediction correctness | >90% |
| BLEU Score | Description quality vs. reference text | High |
| ROUGE Score | Text similarity | High |
| Human Evaluation | Readability & relevance | >4/5 |

---

## Business Value

- Automates electronics product cataloging for sellers
- Improves search relevance through accurate AI-generated tags
- Reduces mis-categorization errors
- Scales across thousands of new listings without manual review

---

## Conclusion

ElectroVision AI demonstrates how multimodal artificial intelligence can
automate product understanding for electronics e-commerce platforms. By
combining image understanding (CLIP) and language generation (BLIP), the
system transforms raw product images into structured business information —
reducing manual effort while improving scalability and customer experience.
