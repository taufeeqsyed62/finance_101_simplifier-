"""
ai_engine.py
=============
Yeh "chacha ka dimaag" hai. Iska kaam:
  1. User ka input (term + level) leke ek accha prompt banana.
  2. Hugging Face ke free model ko wo prompt bhejna.
  3. Jo jawab aaye, usko 4 tukdon (Meaning/Example/Pros-Cons/Mistake) mein todna.
  4. Errors ko friendly tarike se handle karna (crash nahi hone dena).
 
UI (app.py) sirf ek function call karega: get_finance_explanation(term, level)
"""
 
import os
import re
 
from dotenv import load_dotenv
from huggingface_hub import InferenceClient
 
import config
 
# .env file se HF_TOKEN load karo (jaise cash box se chaabi nikaalna).
load_dotenv()
HF_TOKEN = os.getenv("HF_TOKEN")
 
 
# ---------------------------------------------------------------------------
# Ek chhota helper: model ko call karna (main ya backup)
# ---------------------------------------------------------------------------
def _call_model(model_name, messages):
    """
    Hugging Face API ko call karta hai aur plain text jawab wapas karta hai.
    Agar kuch bhi gadbad hui toh Exception raise karega, jise upar handle karenge.
    """
    client = InferenceClient(api_key=HF_TOKEN)
 
    response = client.chat.completions.create(
        model=model_name,
        messages=messages,
        max_tokens=config.MAX_TOKENS,
        temperature=config.TEMPERATURE,
    )
    return response.choices[0].message.content.strip()
 
 
# ---------------------------------------------------------------------------
# Jawab ko 4 sections mein todne wala parser
# ---------------------------------------------------------------------------
def _parse_sections(raw_text):
    """
    Model ka jawab aisa dikhta hai:
        ### Meaning
        ...text...
        ### Example
        ...text...
        ### Pros & Cons
        ...text...
        ### Common Mistake
        ...text...
 
    Hum ise ek dictionary mein todte hain:
        {"Meaning": "...", "Example": "...", ...}
 
    Yeh function thoda "forgiving" hai — chahe model '###', '##', ya
    '**Meaning**' likhe, hum phir bhi pakad lenge.
    """
    result = {h: "" for h in config.SECTION_HEADINGS}
 
    # Har heading ke liye ek pattern banao jo us heading ke baad ka text
    # agli heading (ya text ke end) tak uthaye.
    for i, heading in enumerate(config.SECTION_HEADINGS):
        # Agli heading kaunsi hai (taaki wahin ruk jaayein)?
        next_headings = config.SECTION_HEADINGS[i + 1:]
        # 'Pros & Cons' mein '&' regex mein special hai, isliye escape karo.
        stop_words = "|".join(re.escape(h) for h in next_headings)
 
        # Pattern: optional '#'/'*' markers, phir heading, phir uska content.
        stop_part = rf"(?=\n\s*[#*]*\s*(?:{stop_words})\b)" if stop_words else r"(?=$)"
        pattern = (
            rf"[#*]*\s*{re.escape(heading)}\s*[#*:]*\s*\n?"  # heading line
            rf"(.*?)"                                        # captured content
            rf"{stop_part}"                                  # stop at next heading/end
        )
 
        match = re.search(pattern, raw_text, re.IGNORECASE | re.DOTALL)
        if match:
            result[heading] = match.group(1).strip()
 
    # Agar parsing poori tarah fail ho gayi (ek bhi section na mila),
    # toh poora raw text 'Meaning' box mein daal do taaki user ko kuch toh dikhe.
    if not any(result.values()):
        result["Meaning"] = raw_text.strip()
 
    return result
 
 
# ---------------------------------------------------------------------------
# MAIN FUNCTION — yeh app.py call karega
# ---------------------------------------------------------------------------
def get_finance_explanation(term, level):
    """
    term  : user ne jo finance word type kiya (e.g. "EMI")
    level : "Beginner" / "Intermediate" / "Expert"
 
    Returns: (meaning, example, pros_cons, common_mistake) — 4 strings.
    UI in 4 strings ko 4 boxes mein daal degi.
    """
 
    # --- Check 0: Token hai bhi ya nahi? ---
    if not HF_TOKEN:
        msg = (
            "⚠️ HF_TOKEN nahi mila. '.env' file banao aur usme yeh line daalo:\n"
            "HF_TOKEN=hf_yaha_apna_token_paste_karo"
        )
        return msg, "", "", ""
 
    # --- Check 1: User ne kuch likha bhi hai ya khali chhod diya? ---
    if not term or not term.strip():
        return "⚠️ Bhai, pehle koi finance term toh likho! (jaise: EMI, Mutual Fund)", "", "", ""
 
    term = term.strip()
 
    # --- Prompt banao (recipe book se instruction uthakar) ---
    complexity_instruction = config.COMPLEXITY_INSTRUCTIONS.get(
        level, config.COMPLEXITY_INSTRUCTIONS["Beginner"]
    )
    user_prompt = config.USER_PROMPT_TEMPLATE.format(
        term=term, complexity_instruction=complexity_instruction
    )
    messages = [
        {"role": "system", "content": config.SYSTEM_PROMPT},
        {"role": "user", "content": user_prompt},
    ]
 
    # --- Model ko call karo: pehle main, phir backup ---
    raw_text = None
    try:
        raw_text = _call_model(config.MODEL_NAME, messages)
    except Exception as first_error:
        # Main model fail hua — backup try karo.
        try:
            raw_text = _call_model(config.BACKUP_MODEL, messages)
        except Exception as second_error:
            # Dono fail — user ko friendly message do, crash mat karo.
            friendly = _friendly_error(str(first_error), str(second_error))
            return friendly, "", "", ""
 
    # --- Jawab ko 4 sections mein todo ---
    sections = _parse_sections(raw_text)
    return (
        sections["Meaning"],
        sections["Example"],
        sections["Pros & Cons"],
        sections["Common Mistake"],
    )
 
 
# ---------------------------------------------------------------------------
# Error messages ko aam bhasha mein badalne wala helper
# ---------------------------------------------------------------------------
def _friendly_error(err1, err2):
    combined = (err1 + " " + err2).lower()
 
    if "rate" in combined or "429" in combined or "quota" in combined:
        return (
            "🕒 Free limit thodi der ke liye khatam ho gayi lagti hai. "
            "5-10 minute ruk ke phir try karo (free tier mein har ghante "
            "kuch hi requests milti hain)."
        )
    if "503" in combined or "loading" in combined or "currently" in combined:
        return (
            "🔥 Model abhi 'warm up' ho raha hai (pehli baar chalne mein "
            "10-20 second lagte hain). Thoda ruk kar dobara submit karo."
        )
    if "401" in combined or "authorization" in combined or "token" in combined:
        return (
            "🔑 Token galat ya missing lag raha hai. Check karo '.env' file mein "
            "HF_TOKEN sahi paste kiya hai (hf_ se shuru hota hai)."
        )
    # Baaki koi bhi anjaan error
    return (
        "😕 Kuch technical dikkat aa gayi. Internet connection check karo aur "
        "thodi der baad phir try karo.\n\n(Detail: " + err1[:200] + ")"
    )
 