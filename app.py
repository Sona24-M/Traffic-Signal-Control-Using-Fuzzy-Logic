from flask import Flask, render_template, request
from fuzzy_engine import calculate_signal

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None

    if request.method == "POST":
        try:
            waiting = int(request.form.get("waiting_cars", ""))
            incoming = int(request.form.get("incoming_cars", ""))
            if waiting < 0 or incoming < 0:
                raise ValueError("Enter zero or a positive number of cars.")
            if waiting > 200 or incoming > 200:
                raise ValueError("For this demonstration, enter values from 0 to 200.")
            result = calculate_signal(waiting, incoming)
        except (TypeError, ValueError) as exc:
            error = str(exc) or "Please enter valid whole numbers."

    return render_template("index.html", result=result, error=error)


if __name__ == "__main__":
    app.run(debug=True)
