# 🧉 Finance Chacha
 
A simple fintech AI app that explains any finance term in the simplest possible
way — like a patient teacher explaining to a complete beginner.
 
Type a finance term, pick a complexity level (**Beginner / Intermediate / Expert**),
and get a clean, structured answer in **4 sections**:
 
1. **Meaning** – what it actually is
2. **Example** – a relatable real-life example
3. **Pros & Cons** – the good and the bad
4. **Common Mistake** – what people usually get wrong
Built with **Gradio** (UI) + **Hugging Face** free Inference API (the AI brain).
No heavy framework.
 
---
 
## 🧩 Tech Stack
- **Python**
- **Gradio** – for the web UI
- **Hugging Face Inference API** (free tier) – model: `Qwen/Qwen2.5-7B-Instruct`
- **python-dotenv** – to keep the API token safe
---
 
## 🚀 Setup & Run (step-by-step)
 
### 1. Get a free Hugging Face token
1. Sign up at https://huggingface.co
2. Go to **Settings → Access Tokens → New Token**
3. Give it a name, pick type **Read**, and create it
4. Copy the token (looks like `hf_xxxxxxxx`)
### 2. Create your `.env` file
Copy `.env.example` to `.env` and paste your token:
```
HF_TOKEN=hf_your_real_token_here
```
 
### 3. Create a virtual environment
```bash
python -m venv venv
```
Activate it:
- **Windows:** `venv\Scripts\activate`
- **Mac/Linux:** `source venv/bin/activate`
### 4. Install the requirements
```bash
pip install -r requirements.txt
```
 
### 5. Run the app
```bash
python app.py
```
Open the link shown in the terminal (usually http://127.0.0.1:7860).
 
---
 
## 📁 Project Structure
```
finance_ai_app/
├── app.py            # Gradio UI (the shop counter)
├── ai_engine.py      # HF API call + prompt + answer parsing (the brain)
├── config.py         # Model names + prompts + settings (the recipe book)
├── .env.example      # Template for your secret token
├── .gitignore        # Files git should never upload
├── requirements.txt  # Python packages needed
└── README.md         # This file
```
 
---
 
## 📝 Notes
- The free Hugging Face tier has **rate limits** (a few hundred requests/hour),
  so if it says "limit reached", just wait a few minutes.
- The **first request** on a cold model can take 10–20 seconds to "warm up".
---
 
## 📄 License
Free to use for learning purposes.