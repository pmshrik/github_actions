##Python program to check Leap Year using flask
import calendar

from flask import Flask, render_template_string, request

app = Flask(__name__)

HTML_TEMPLATE = """
<!doctype html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Leap Year Checker</title>
    <style>
        body { font-family: sans-serif; max-width: 400px; margin: 50px auto; text-align: center; }
        input, button { padding: 8px 12px; font-size: 16px; }
        .result { margin-top: 20px; font-weight: bold; }
    </style>
</head>
<body>
    <h2>Leap Year Checker</h2>
    <form method="POST">
        <input type="number" name="year" placeholder="Enter a year (e.g., 2024)" required>
        <button type="submit">Check</button>
    </form>

    {% if result is not none %}
        <p class="result">{{ result }}</p>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        try:
            year = int(request.form.get("year"))
            if calendar.isleap(year):
                result = f"{year} is a leap year."
            else:
                result = f"{year} is not a leap year."
        except (ValueError, TypeError):
            result = "Please enter a valid numeric year."

    return render_template_string(HTML_TEMPLATE, result=result)

if __name__ == "__main__":
    app.run(debug=True)
