"""
app.py
======
Yeh "dukaan ka counter" hai — sirf UI. Iska kaam bas itna:
  - User se term aur complexity level lena.
  - "Samjhao" button dabne par ai_engine.py ko sab bhejna.
  - Jo 4 sections wapas aayein, unhe 4 saaf boxes mein dikhana.
 
Chalane ke liye:  python app.py
"""
 
import gradio as gr
 
from ai_engine import get_finance_explanation
 
 
# ---------------------------------------------------------------------------
# Yeh function button dabne par chalega.
# ---------------------------------------------------------------------------
def explain(term, level):
    # ai_engine se 4 strings milengi.
    meaning, example, pros_cons, mistake = get_finance_explanation(term, level)
    return meaning, example, pros_cons, mistake
 
 
# ---------------------------------------------------------------------------
# UI banao — Gradio "Blocks" se (jaise Lego blocks jodkar screen banana).
# ---------------------------------------------------------------------------
with gr.Blocks(title="Finance Chacha 🧉", theme=gr.themes.Soft()) as app:
 
    # --- Heading ---
    gr.Markdown(
        """
        # 🧉 Finance Chacha
        Koi bhi finance term daalo, apna level chuno, aur ekdum simple bhasha
        mein samjho — jaise chai-tapri pe gyaani chacha samjhate hain.
        """
    )
 
    # --- Input row: term box + level dropdown ---
    with gr.Row():
        term_box = gr.Textbox(
            label="Finance Term",
            placeholder="e.g. EMI, Mutual Fund, Compound Interest, Inflation...",
            scale=3,
        )
        level_dropdown = gr.Dropdown(
            label="Complexity Level",
            choices=["Beginner", "Intermediate", "Expert"],
            value="Beginner",
            scale=1,
        )
 
    # --- Submit button ---
    submit_btn = gr.Button("Samjhao ✨", variant="primary")
 
    # --- Output: 4 alag boxes ---
    gr.Markdown("### 📘 Jawab")
    with gr.Row():
        meaning_out = gr.Textbox(label="1) Meaning (Matlab)", lines=6)
        example_out = gr.Textbox(label="2) Example (Udaharan)", lines=6)
    with gr.Row():
        pros_cons_out = gr.Textbox(label="3) Pros & Cons (Fayde/Nuksaan)", lines=6)
        mistake_out = gr.Textbox(label="4) Common Mistake (Aam Galti)", lines=6)
 
    # --- Kuch ready-made examples (user ek click mein try kar sake) ---
    gr.Examples(
        examples=[
            ["EMI", "Beginner"],
            ["Mutual Fund", "Beginner"],
            ["Compound Interest", "Intermediate"],
            ["Inflation", "Intermediate"],
            ["Sharpe Ratio", "Expert"],
        ],
        inputs=[term_box, level_dropdown],
    )
 
    # --- Wiring: button dabega -> explain() chalega -> 4 boxes bharenge ---
    submit_btn.click(
        fn=explain,
        inputs=[term_box, level_dropdown],
        outputs=[meaning_out, example_out, pros_cons_out, mistake_out],
    )
    # Enter dabane par bhi chal jaaye (term box mein).
    term_box.submit(
        fn=explain,
        inputs=[term_box, level_dropdown],
        outputs=[meaning_out, example_out, pros_cons_out, mistake_out],
    )
 
 
# ---------------------------------------------------------------------------
# App chalao
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    # share=False => sirf tumhare computer pe (localhost) chalega.
    # share=True kar do toh ek public link bhi milega (72 ghante ke liye).
    app.launch(share=False)