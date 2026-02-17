from flask import Flask, render_template, request, session
import joblib
import os
from therapy_modules import get_therapy_response

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "supersecretkey")

# ----------------------------
# Load Model
# ----------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "model", "emotion_model.pkl")

model = joblib.load(MODEL_PATH)

# ----------------------------
# Home Route
# ----------------------------
@app.route("/", methods=["GET", "POST"])
def home():

    if "chat" not in session:
        session["chat"] = []

    chat = session["chat"]

    if request.method == "POST":
        user_input = request.form.get("user_input", "").strip()

        if user_input:
            # Predict emotion
            prediction = model.predict([user_input])[0]

            therapy = get_therapy_response(prediction)

            # Format AI response as HTML
            ai_response = f"""
            <strong>{therapy['title']}</strong><br><br>
            {therapy['validate']}<br><br>
            {therapy['explain']}<br><br>
            <ul>
                {''.join([f"<li>{step}</li>" for step in therapy['steps']])}
            </ul>
            <br><strong>{therapy['prompt']}</strong>
            """

            chat.append({
                "user": user_input,
                "ai": ai_response
            })

            session["chat"] = chat

    return render_template("index.html", chat=chat)


# ----------------------------
# Clear Chat Route
# ----------------------------
@app.route("/clear")
def clear_chat():
    session.clear()
    return render_template("index.html", chat=[])


# ----------------------------
# Run
# ----------------------------
if __name__ == "__main__":
    app.run(debug=False)
