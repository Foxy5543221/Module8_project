from flask import Flask, render_template, request, make_response, url_for, redirect
import data

app = Flask(__name__)

@app.get("/")
def start():
    return render_template("register.html")

@app.get("/register.html")
def register():
    return render_template("register.html")

@app.get("/login.html")
def login():
    return render_template("login.html")

@app.get("/about.html")
def about():
    return render_template("about.html")

@app.get("/index.html")
def index():
    return render_template("index.html")

@app.get("/contacts.html")
def contacts():
    return render_template("contacts.html")

@app.get("/logout.html")
def logout():
    return render_template("logout.html")

if __name__ == '__main__':
    app.run(port=25000, debug=True)