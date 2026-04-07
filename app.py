import gradio as gr
import json

# Sample data load karo
with open("examples/sample_emails.json") as f:
    emails = json.load(f)

categories = ["billing", "account", "sales", "technical", "spam"]

def triage_email(email_text, predicted_category):
    # Matching email dhundo
    for e in emails:
        if e["email"] == email_text:
            correct = e["label"]
            reward = 1.00 if predicted_category == correct else 0.00
            return correct, reward, "✅ Sahi!" if reward == 1.00 else "❌ Galat"
    return ("Nahi mila", 0.00, "Email dataset mein nahi hai")

# Simple demo UI
demo = gr.Interface(
    fn=triage_email,
    inputs=[
        gr.Textbox(label="Email", value=emails[0]["email"]),
        gr.Dropdown(choices=categories, label="Category Predict Karo")
    ],
    outputs=[
        gr.Textbox(label="Sahi Jawab"),
        gr.Number(label="Reward"),
        gr.Textbox(label="Result")
    ],
    title="📧 Email Triage Demo",
    description="Email select karo, category predict karo, reward dekho"
)

demo.launch()