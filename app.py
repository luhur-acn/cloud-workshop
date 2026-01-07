from flask import Flask, jsonify, request

app = Flask(__name__)

PROFILE = {
    "name": "Your Name",
    "role": "Cloud Beginner",
    "bio": "This is my first cloud project",
    "location": "Indonesia"
}

likes = 0
comments = []

@app.route("/")
def home():
    return open("index.html").read()

@app.route("/api/profile")
def profile():
    return jsonify(PROFILE)

@app.route("/api/likes", methods=["GET", "POST"])
def like():
    global likes
    if request.method == "POST":
        likes += 1
    return jsonify({"likes": likes})

@app.route("/api/comments", methods=["GET", "POST"])
def comment():
    if request.method == "POST":
        comments.append(request.json["comment"])
    return jsonify(comments)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)
