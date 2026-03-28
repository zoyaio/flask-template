from flask import Flask, render_template, request, jsonify, redirect, url_for

app = Flask(__name__, template_folder="../templates", static_folder="../static")

# -------------------------
# Webpage endpoints
# -------------------------

@app.route("/")
def home():
    return render_template("home.html")  # HTML for the homepage

@app.route("/profile/<username>")
def profile(username):
    return render_template("profile.html", username=username)  # HTML page for a user

# HTML page for user: form to submit username, then redirect to profile page
@app.route("/form", methods=["GET", "POST"])
def form():
    if request.method == "POST":
        username = request.form.get("username")
        return redirect(url_for("profile", username=username))
    return render_template("form.html")  # page with a form

# -------------------------
# API endpoints
# -------------------------

@app.route("/api/users/<username>", methods=["GET"])
def get_user_data(username):
    # Pretend we have a database
    user_db = {"alice": {"age": 25}, "bob": {"age": 30}}
    user = user_db.get(username)
    if user:
        return jsonify({"username": username, "age": user["age"]})
    return jsonify({"error": "User not found"}), 404

@app.route("/api/users", methods=["POST"])
def create_user():
    data = request.json
    # Normally you’d save this to a database
    return jsonify({"message": "User created", "user": data}), 201

if __name__ == "__main__":
    app.run(debug=True)