# 🎨 The Pitch Visualizer — AI Storyboard Generator

**FastAPI • Gemini LLM • Stable Diffusion • NLP Segmentation • AI Image Generation**

The Pitch Visualizer is an AI-powered storytelling tool that converts **narrative text into a visual storyboard**.

The system analyzes input text, splits it into meaningful narrative segments, enhances each segment into a **cinematic scene prompt using a Large Language Model**, and generates **AI images for each scene** using Stable Diffusion.

Unlike traditional storytelling tools that only process text, The Pitch Visualizer transforms written narratives into **visual panels that resemble a storyboard**, enabling rapid visualization of ideas, product pitches, and stories.

---

# Live Demo

#### You can check out the deployed project [here](https://the-pitch-visualiser-kpfi.onrender.com/).
---

# 🚀 Features

* 🧠 **Narrative segmentation using NLP**
* 🎨 **Prompt engineering with Google Gemini**
* 🖼 **AI image generation using Stable Diffusion**
* 🎭 **Multiple visual styles (digital art, watercolor, photorealistic, comic book)**
* ⚡ **FastAPI REST backend**
* 🖥 **Interactive web interface**
* 📚 **Storyboard-style panel visualization**
* 🧩 **Modular production-style architecture**

---

# 🏗 System Architecture

1. **Text Input**
2. **Narrative Segmentation (NLP)**
3. **Prompt Enhancement (LLM)**
4. **Image Generation (Stable Diffusion)**
5. **Storyboard Rendering**

---

# 🛠 Tech Stack

## Backend

* Python
* FastAPI
* Uvicorn

## AI / NLP

* Google Gemini API
* NLTK Sentence Tokenization

## Image Generation

* Hugging Face Inference API
* Stable Diffusion

## Frontend

* HTML
* CSS
* JavaScript

## Data Validation

* Pydantic

---

# 📂 Project Structure

```bash
pitch-visualizer/
│
├── app/
│ │
│ ├── main.py               # FastAPI application entry point
│ │
│ ├── segmenter.py          # Narrative segmentation logic
│ ├── prompt.py             # Prompt generation using Gemini
│ └── image_generator.py    # Stable Diffusion image generation
│
├── static/
│ └── images/               # Generated storyboard images
│
├── templates/
│ └── form.html             # Frontend interface
│
├── .env                    # API keys
├── requirements.txt
└── README.md
```

---

# ⚙️ How It Works

## 1️⃣ Text Input

Users enter a short narrative or product pitch through the web interface.

Example:

"Our startup struggled with customer support requests. We introduced an AI chatbot to automate responses. Within months, response times improved dramatically."

---

## 2️⃣ Narrative Segmentation

The input text is processed using **NLTK sentence tokenization**, which splits the story into individual scenes.

Example segments:

* Startup struggling with support
* AI chatbot implementation
* Improved customer satisfaction

Each segment becomes a **storyboard panel**.

---

## 3️⃣ Prompt Enhancement

Each scene is enhanced into a **cinematic image prompt** using the **Google Gemini LLM**.

Example transformation:

Input sentence:

"We introduced an AI chatbot to automate responses."

Generated prompt:

"A modern office environment where an AI chatbot assists customers on multiple screens, digital interface glowing, cinematic lighting, concept art."

---

## 4️⃣ Image Generation

The enhanced prompts are sent to **Stable Diffusion models via Hugging Face Inference API** to generate images.

Each generated image represents a **storyboard panel**.

Generated images are stored in:

```
static/images/
```

---

## 5️⃣ Storyboard Rendering

The frontend dynamically renders a **visual storyboard grid**, displaying:

* Generated AI image
* Scene description
* Prompt used for generation

Each panel represents a **scene from the narrative**.

---

# 🔌 API Endpoints

## 1. Load Application

### Endpoint

`GET /`

### Description

Loads the web interface for entering narrative text.

---

## 2. Generate Storyboard

### Endpoint

`POST /generate`

### Description

Processes narrative text and generates storyboard panels.

### Request

```json
{
  "text": "Our startup struggled with customer support. We introduced an AI chatbot. Customer satisfaction improved.",
  "style": "digital art"
}
```

### Response

```json
{
  "storyboard": [
    {
      "panel_number": 1,
      "text": "Our startup struggled with customer support.",
      "prompt": "A stressed startup founder surrounded by customer support emails, cinematic lighting",
      "image_path": "images/abc123.png"
    }
  ]
}
```

---

# 🖥 Installation

### 1️⃣ Clone Repository

```bash
git clone https://github.com/raktimava29/The-Pitch-Visualiser
cd The-Pitch-Visualiser-main
```

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
```

#### Activate Environment

```bash
venv\Scripts\activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Configure Environment Variables

Create a `.env` file in the project root:

```bash
GEMINI_API_KEY=your_gemini_api_key
HF_TOKEN=your_huggingface_token
```

---

### 5️⃣ Run Server

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

Once the server is running, open:

```
http://127.0.0.1:8000
```

Enter a narrative and generate your AI storyboard.

---


