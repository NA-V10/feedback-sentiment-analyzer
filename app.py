from flask import Flask, render_template, request, jsonify
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

app = Flask(__name__)
analyzer = SentimentIntensityAnalyzer()

feedback_history = []


# ------------------- SUGGESTION ENGINE -------------------
def generate_suggestion(feedback_text, label):
    text = feedback_text.lower()

    if label == "Positive":
        return (
            "Great feedback! 🎉\n"
            "Suggestion: Maintain the same quality and continue improving small UX components."
        )

    if label == "Neutral":
        return (
            "User feels neutral 😐\n"
            "Suggestion: Ask what could make their experience more satisfying."
        )

    # Specific negative categories
    if "slow" in text or "lag" in text:
        return (
            "User reports slow performance 🐌\n"
            "Suggestion: Optimize server response, compress images, enable caching, and minify scripts."
        )

    if "crash" in text or "crashing" in text or "bug" in text or "error" in text:
        return (
            "User reports crashes or bugs ⚠️\n"
            "Suggestion: Check your backend logs, reproduce the error, and fix runtime issues."
        )

    if "confusing" in text or "design" in text or "layout" in text or "ui" in text:
        return (
            "User finds UI confusing 🎨\n"
            "Suggestion: Improve navigation clarity, redesign cluttered components, and run usability tests."
        )

    # Default negative suggestion
    if label == "Negative":
        return (
            "User is unhappy 😟\n"
            "Suggestion: Carefully review the feedback and prioritize improvements."
        )

    return "No suggestion available."


# ------------------- ROUTES -------------------
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json()
    feedback = data.get("feedback", "").strip()
    text = feedback.lower()

    if not feedback:
        return jsonify({"error": "Feedback cannot be empty"}), 400

    # RULE-BASED NEGATIVE KEYWORD DETECTION
    negative_keywords = [
        "slow", "lag", "laggy",
        "crash", "crashing",
        "bug", "bugs",
        "error", "errors",
        "issue", "issues",
        "problem", "problems",
        "fail", "failed", "failing",
        "not working", "broken", "stuck"
    ]

    # Override if strong negative words present
    if any(word in text for word in negative_keywords):
        label = "Negative"
        confidence = 0.95
    else:
        # VADER fallback
        scores = analyzer.polarity_scores(feedback)
        comp = scores["compound"]

        if comp >= 0.5:
            label = "Positive"
        elif comp <= -0.05:
            label = "Negative"
        else:
            label = "Neutral"

        confidence = round(abs(comp), 3)

    suggestion = generate_suggestion(feedback, label)

    # Prevent empty suggestion
    if not suggestion:
        suggestion = "No suggestion available."

    feedback_history.append({"feedback": feedback, "sentiment": label})

    return jsonify({
        "sentiment": label,
        "confidence": confidence,
        "suggestion": suggestion
    })


# Dashboard chart data
@app.route("/chart-data")
def chart_data():
    positive = sum(1 for f in feedback_history if f["sentiment"] == "Positive")
    negative = sum(1 for f in feedback_history if f["sentiment"] == "Negative")
    neutral = sum(1 for f in feedback_history if f["sentiment"] == "Neutral")

    return jsonify({
        "labels": ["Positive", "Negative", "Neutral"],
        "counts": [positive, negative, neutral]
    })

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


if __name__ == "__main__":
    app.run(debug=True)
