from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    username = ""

    if request.method == "POST":
        username = request.form["username"]

    return render_template(
        "home.html",
        username=username
    )

if __name__ == "__main__":
    app.run(debug=True)