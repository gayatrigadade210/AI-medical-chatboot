# 🏥 AI Medical Chatbot 2.0
### Multi-modal AI Health Assistant | by Aparaitech

---

## 🧰 Tech Stack
| Layer | Technology |
|-------|-----------|
| Frontend | HTML + CSS + JavaScript (Web Speech API) |
| Backend | Python + Flask |
| AI (LLM + Vision) | LLaMA-3 Vision via Groq API |
| Speech-to-Text | Whisper (large-v3) via Groq API |
| Text-to-Speech | Web Speech API (browser built-in) |

---

## ⚡ HOW TO EXECUTE (Step-by-Step)

### STEP 1 — Get a FREE Groq API Key
1. Go to: https://console.groq.com/keys
2. Sign up (free) → Create API Key
3. Copy the key (starts with `gsk_...`)

---

### STEP 2 — Install Python (if not installed)
- Download from: https://www.python.org/downloads/
- During install: ✅ Check "Add Python to PATH"
- Verify: open terminal → type `python --version`

---

### STEP 3 — Download / Place Project Files
Make sure your folder looks like this:
```
ai_medical_chatbot/
├── app.py
├── requirements.txt
├── .env.example
└── templates/
    └── index.html
```

---

### STEP 4 — Open Terminal in Project Folder
- **Windows**: Right-click folder → "Open in Terminal" OR
  - Press Win+R → type `cmd` → cd to your folder
- **Mac/Linux**: Open Terminal → cd to your folder

```bash
cd path/to/ai_medical_chatbot
```

---

### STEP 5 — Install Dependencies
```bash
pip install -r requirements.txt
```
This installs: Flask, Groq SDK, python-dotenv

---

### STEP 6 — Set Your API Key

**Option A — Environment Variable (Recommended)**

Windows (CMD):
```cmd
set GROQ_API_KEY=gsk_your_key_here
```

Windows (PowerShell):
```powershell
$env:GROQ_API_KEY="gsk_your_key_here"
```

Mac/Linux:
```bash
export GROQ_API_KEY=gsk_your_key_here
```

**Option B — .env file**
1. Copy `.env.example` → rename to `.env`
2. Open `.env` and replace `your_groq_api_key_here` with your actual key
3. Add this to top of `app.py`:
   ```python
   from dotenv import load_dotenv
   load_dotenv()
   ```

**Option C — In Browser UI**
Just paste your key in the "Groq API Key" field in the web interface!

---

### STEP 7 — Run the Application
```bash
python app.py
```

You should see:
```
=======================================================
  🏥  AI Medical Chatbot 2.0  |  aparaitech
=======================================================
  ➜  http://localhost:5000
  ➜  Set GROQ_API_KEY env variable before running
=======================================================
 * Running on http://127.0.0.1:5000
```

---

### STEP 8 — Open in Browser
Go to: **http://localhost:5000**

---

## 🎮 HOW TO USE

### 💬 Text Chat
- Type any health question → Press Enter or click ➤

### 🎙️ Voice Input
- Click 🎙️ button → Speak your question → Click ⏹️ to stop
- Whisper AI will transcribe and send automatically

### 🖼️ Image Upload
- Click 🖼️ → Select a medical image (skin rash, X-ray, etc.)
- Type your question + click Send

### 🔊 Text-to-Speech
- Click **"Listen"** on any response to hear it spoken
- Click 🔊 toggle (top) to auto-speak all responses

---

## ⚠️ IMPORTANT NOTES
- This chatbot provides **GENERAL HEALTH INFORMATION ONLY**
- It **cannot diagnose** diseases or prescribe medication
- For emergencies, always call **112 / 911**
- Never replace a qualified doctor with AI

---

## 🐛 Troubleshooting

| Problem | Solution |
|---------|----------|
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` |
| `GROQ_API_KEY not set` | Set env variable or paste key in browser UI |
| Microphone not working | Allow microphone in browser permissions |
| Port 5000 busy | Change `port=5000` to `port=5001` in app.py |
| Image upload fails | Use JPG/PNG/WEBP, max 16MB |

---

## 📁 Project Structure
```
ai_medical_chatbot/
├── app.py              ← Flask backend (AI logic, API calls)
├── requirements.txt    ← Python dependencies
├── .env.example        ← API key template
└── templates/
    └── index.html      ← Full frontend UI
```

---

*Made with ❤️ by Aparaitech | www.aparaitech.com*
