from flask import Flask, render_template, request
from detector import check_url

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    score = 0
    reasons = []

    if request.method == "POST":
        url = request.form.get("url")

        if url:
            result, score, reasons = check_url(url)

    return render_template(
        "index.html",
        result=result,
        score=score,
        reasons=reasons
    )

if __name__ == "__main__":
    app.run(debug=False)