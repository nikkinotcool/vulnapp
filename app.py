from flask import Flask, request, render_template
import sqlite3

app = Flask(__name__)

# Home page
@app.route("/")
def home():
    return render_template("home.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        # Connect to database
        conn = sqlite3.connect("users.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
        user = cursor.fetchone()
        conn.close()

        if user:
            return render_template("success.html", message=f"Welcome, {username}!")
        else:
            return render_template("failure.html", message="Invalid username or password.")

    # GET request → render login template
    return render_template("login.html")

# Signup page
@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = sqlite3.connect("users.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
        conn.commit()
        conn.close()

        return render_template("success.html", message=f"User {username} created! You can now log in.")

    return render_template("signup.html")

if __name__ == "__main__":
    app.run(debug=True)
