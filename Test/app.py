from flask import Flask, render_template, request
import random

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    message = ""
    if request.method == "POST":
        try:
            secret_number = int(request.form["secret_number"])
            guess = int(request.form["guess"])

            if guess == secret_number:
                message = "Correct!"
            elif guess < secret_number:
                message = "Too low!"
            else:
                message = "Too high!"
        except ValueError:
            message = "Enter a valid number."

    else:
        secret_number = random.randint(1, 100)

    return render_template("index.html", message=message, secret_number=secret_number)

if __name__ == "__main__":
    app.run(debug=True)
