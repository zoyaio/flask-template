from flask import Flask, render_template, url_for, request
from markupsafe import escape, Markup


## ~~ INIT FLASK APP CODE ~~
app = Flask(__name__, template_folder="templates")

@app.route("/")
def index():
    # return "Hello, World!"
    return render_template("home.html")

if __name__ == "__main__":
    app.run(debug=True)
