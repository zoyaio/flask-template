from flask import Flask, render_template, url_for, request
from markupsafe import escape, Markup


## ~~ INIT FLASK APP CODE ~~
app = Flask(__name__, template_folder="../templates", static_folder="../static")

@app.route("/")
def index():
    return "Hello, World!"

@app.route("/form")
def form():
    return render_template("form.html")


@app.route("/showData", methods=["POST", "GET"] )
def showData():
    if request.method == "POST":
        form_data = request.form
        # escape lets you preserve the text in the exact same format as it was passed in, without any formatting or html rendering
        return f"<p>You submitted: {escape(form_data["food"])}</p>"
    else:
        return "<p>Please submit some data using the form.</p>"

if __name__ == "__main__":
    app.run(debug=True)
