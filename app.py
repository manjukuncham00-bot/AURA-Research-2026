import os
from flask import Flask, request, render_template_string
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Read OpenAI API key securely
API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

# AURA website design
HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>AURA AI - Research Agent</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">

   
<style>
    body {
        margin: 0;
        font-family: Arial, sans-serif;
        background: linear-gradient(135deg, #0b1026, #182848, #312e81);
        color: #ffffff;
        text-align: center;
    }

    header {
        padding: 25px;
        background: #191f38;
        font-size: 26px;
        font-weight: bold;
        color: #a78bfa;
    }

    .container {
        max-width: 750px;
        margin: 80px auto;
        padding: 25px;
    }

    h1 {
        color: #c4b5fd;
        text-shadow: 0 0 15px rgba(168, 85, 247, 0.5);
    }

    p {
        color: #cbd5e1;
        line-height: 1.6;
    }

    textarea {
        height: 120px;
        padding: 15px;
        border-radius: 14px;
        border: 2px solid #8b5cf6;
        background: #1e293b;
        color: white;
        font-size: 16px;
        resize: vertical;
    }

    button {
        transition: 0.3s;
        padding: 14px 28px;
        border: none;
        border-radius: 10px;
        background: linear-gradient(90deg, #9333ea, #3b82f6);
        color: white;
        font-size: 18px;
        cursor: pointer;
    }

    button:hover {
        background: linear-gradient(90deg, #7e22ce, #2563eb);
        transform: scale(1.05);
        box-shadow: 0 0 18px #8b5cf6;
    }

    .result {
        margin-top: 35px;
        padding: 25px;
        background: rgba(30, 41, 59, 0.95);
        border-radius: 18px;
        text-align: left;
        white-space: pre-wrap;
        overflow-wrap: anywhere;
    }

    .error {
        color: #fca5a5;
    }
</style>
 
</head>

<body>

<header> AURA AI </header>

<div class="container">

    <h1>Autonomous Universal Research Agent</h1>

    <p>
        Welcome to AURA AI.
        Enter your research question and let AURA
        help you explore the topic.
    </p>

    <form method="POST">
        <textarea
            name="question"
            placeholder="Enter your research question here..."
            required
        ></textarea>

        <br>

        <button type="submit">Start Research</button>
    </form>

    {% if result %}
        <div class="result">
            <h2>Research Results</h2>
            <p>{{ result }}</p>
        </div>
    {% endif %}

</div>

</body>
</html>
"""



@app.route("/", methods=["GET", "POST"])
def home():
    result = ""

    if request.method == "POST":
        question = request.form.get("question", "").strip()

        if not question:
            result = "Please enter a research question."

        else:
            try:
                client = genai.Client(api_key=API_KEY)

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=(
                        "You are AURA, an AI research assistant. "
                        "Give detailed, accurate and well-organized "
                        "research answers with headings, explanations, "
                        "examples and a conclusion.\n\n"
                        "Research question: " + question
                    )
                )

                result = response.text or "No response generated."

            except Exception as error:
                import traceback
                print("AURA GEMINI ERROR:", repr(error))
                traceback.print_exc()
                result = "Gemini Error: " + str(error)

    return render_template_string(HTML, result=result)


if __name__ == "__main__":
    app.run(debug=True)

