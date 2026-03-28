from flask import Flask, render_template, url_for, request
from markupsafe import escape, Markup


app = Flask(__name__, template_folder="../templates")

## ~~  A BASIC FLASK APP! ~~
@app.route('/')
def hello_world():
    return '<p> Hello from Flask! </p>'

## We can do some more powerful things as well... 
@app.route('/<name>')
def hello_world_with_names(name):
    return f'<p> Hello, {escape(name)} from Flask! </p>' # escape preserves txt in exact same passed in format

# Double routing !? :0 
@app.route('/fancy') 
@app.route('/fancy/<name>')
def hello_fancy_world_with_names(name="Unknown"):
    return render_template("fancy.html", name=name)





if __name__ == "__main__":
    app.run(debug=True)