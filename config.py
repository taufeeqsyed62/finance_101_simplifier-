"""
config.py
==========
Yeh humari "recipe book" hai — saari settings, model ke naam, aur
prompt templates ek hi jagah. Agar kabhi kuch badalna ho (jaise model
change karna ya explanation ka andaaz badalna), toh sirf yahin change
karo, baaki files ko haath lagane ki zaroorat nahi.
"""
 
# ---------------------------------------------------------------------------
# 1) MODEL SETTINGS
# ---------------------------------------------------------------------------
# Main model — free tier pe available, instructions accha follow karta hai.
MODEL_NAME = "Qwen/Qwen2.5-7B-Instruct"
 
# Backup model — agar main model busy/unavailable ho, toh isko try karenge
# (jaise chacha ka backup stove, bijli jaane par).
BACKUP_MODEL = "meta-llama/Llama-3.1-8B-Instruct"
 
# Model ko kitna lamba jawab dena hai (tokens ~ shabd ke tukde).
MAX_TOKENS = 900
 
# "Temperature" = jawab kitna creative vs seedha ho.
# 0.0 = ekdum robotic/fixed, 1.0 = bahut creative.
# 0.4 = thoda natural par mostly factual — sweet spot for explanations.
TEMPERATURE = 0.4
 
 
# ---------------------------------------------------------------------------
# 2) COMPLEXITY LEVELS — har level ke liye model ko alag instruction
# ---------------------------------------------------------------------------
# Yeh dictionary batati hai ki har complexity level pe model ko kaise
# behave karna hai. "key" = UI dropdown ka option, "value" = instruction.
COMPLEXITY_INSTRUCTIONS = {
    "Beginner": (
        "Explain to someone with ZERO finance knowledge, like a 10-year-old. "
        "Use ZERO jargon. If you must use any financial word, immediately explain "
        "it in the simplest everyday words. Use relatable Indian daily-life "
        "analogies (kirana store, EMI on a phone, pocket money, cricket, etc.). "
        "Keep sentences short and warm."
    ),
    "Intermediate": (
        "Explain to a curious beginner who knows a little bit. You may use basic "
        "financial terms but define each one briefly the first time you use it. "
        "Add a bit of real-world context and light reasoning. Keep it clear and "
        "practical, not academic."
    ),
    "Expert": (
        "Explain to someone with a solid finance background. Use correct financial "
        "terminology and be precise and concise. Include technical nuance, relevant "
        "formulas or ratios where useful, and assume the reader understands core "
        "concepts. Do not over-simplify."
    ),
}
 
 
# ---------------------------------------------------------------------------
# 3) THE MASTER PROMPT — model ko kaise jawab dena hai
# ---------------------------------------------------------------------------
# {complexity_instruction} aur {term} runtime pe bhare jaayenge.
# Hum model ko FORCE karte hain ki wo hamesha in 4 exact sections mein jawab de,
# taaki hum baad mein isko 4 boxes mein todkar dikha sakein.
SYSTEM_PROMPT = (
    "You are 'Finance Chacha' — a friendly, patient financial educator. "
    "Your job is to explain finance terms clearly. "
    "You MUST format your answer using EXACTLY these four sections, each starting "
    "with the heading on its own line, in this exact order:\n\n"
    "### Meaning\n"
    "(a clear definition)\n\n"
    "### Example\n"
    "(one concrete, relatable real-life example)\n\n"
    "### Pros & Cons\n"
    "(list a few advantages and a few disadvantages)\n\n"
    "### Common Mistake\n"
    "(one common mistake people make, and how to avoid it)\n\n"
    "Rules:\n"
    "- Do NOT add any extra sections or text outside these four headings.\n"
    "- Do NOT repeat the four headings more than once.\n"
    "- Keep it focused only on the finance term the user asks about.\n"
    "- If the user's input is not a finance/money-related term, politely say so "
    "inside the '### Meaning' section and skip making things up."
)
 
USER_PROMPT_TEMPLATE = (
    "Explain the finance term: \"{term}\".\n\n"
    "Audience level instruction: {complexity_instruction}\n\n"
    "Remember to use the exact 4-section format."
)
 
 
# ---------------------------------------------------------------------------
# 4) THE 4 SECTIONS WE EXPECT BACK (used for parsing the model's answer)
# ---------------------------------------------------------------------------
# Order matters — yeh wahi order hai jismein model jawab dega.
SECTION_HEADINGS = ["Meaning", "Example", "Pros & Cons", "Common Mistake"]