import os
from flask import Flask, render_template, request
from google import genai

app = Flask(__name__)
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

@app.route("/", methods=["GET", "POST"])
def index():
    answer = ""
    question = ""
    if request.method == "POST":
        question = request.form.get("question", "").strip()
        if question:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=question,
            )
            answer = response.text
    return render_template("index.html", question=question, answer=answer)

if __name__ == "__main__":
    app.run(debug=True)