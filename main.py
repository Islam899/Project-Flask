from flask import Flask, session, redirect, url_for, request

app = Flask(__name__)
app.config["SECRET_KEY"] = 'ASDFGHJKL;40XCVBNM'

with open('index.html', "r", encoding="utf-8") as f:
    f =  f.read()

@app.route("/")
def index():
    return f
    

@app.route("/login", methods=["POST", "GET"])
def login():
    with open("login.html", 'r', encoding='utf-8') as f:
        return f.read()


@app.route("/singin", methods=["POST", "GET"])
def singin():
    with open("logon.html", "r", encoding='utf-8') as f:
        return f.read()

# @app.route("/logon", method=["POST", "GET"])
# def logon():
    

    
if __name__ == "__main__":
    app.run(debug=False)