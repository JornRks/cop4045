# Problem 5 with coding agent help
#using codex
import json
import re
import secrets
from datetime import datetime
from pathlib import Path
from threading import Lock

from flask import Flask, redirect, render_template, request, session, url_for

app = Flask(__name__)
app.secret_key = secrets.token_hex(32)
comments_file = Path(__file__).with_name("comments.json")
comments_lock = Lock()


def load_comments():
    try:
        with comments_file.open(encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_comments(comments):
    temp_file = comments_file.with_suffix(".tmp")
    with temp_file.open("w", encoding="utf-8") as file:
        json.dump(comments, file, indent=4)
    temp_file.replace(comments_file)


# Part (a): post and display comments.
@app.route("/", methods=["GET", "POST"])
def index():
    username = session.get("username", "")
    hashtags = ""
    comment = ""
    error = ""

    if request.method == "POST":
        username = request.form.get("username", username).strip()
        hashtags = request.form.get("hashtags", "").strip()
        comment = request.form.get("comment", "").strip()

        if username and comment:
            session["username"] = username
            with comments_lock:
                comments = load_comments()
                comments.append({
                    "author": session["username"],
                    "date_time": datetime.now().strftime("%m/%d/%Y %I:%M %p"),
                    "hashtags": hashtags,
                    "comment": comment,
                })
                save_comments(comments)
            return redirect(url_for("index"))

        error = "Enter your name and a comment."

    with comments_lock:
        comments = load_comments()
    return render_template(
        "comments.html",
        username=username,
        hashtags=hashtags,
        comment=comment,
        comments=reversed(comments),
        error=error,
    )


# Part (b): search saved comments.
@app.route("/search", methods=["GET", "POST"])
def search():
    search_text = request.form.get("search_text", "").strip()
    search_author = request.form.get("search_author", "").strip()
    terms = set(re.findall(r"#?\w+", search_text.casefold()))

    with comments_lock:
        comments = load_comments()

    matches = []
    for post in reversed(comments):
        if search_author and post["author"].casefold() != search_author.casefold():
            continue
        post_text = post["comment"] + " " + post["hashtags"]
        post_terms = set(re.findall(r"#?\w+", post_text.casefold()))
        if terms.issubset(post_terms):
            matches.append(post)

    return render_template(
        "search.html",
        comments=matches,
        search_text=search_text,
        search_author=search_author,
        empty_message="No matching comments.",
    )


if __name__ == "__main__":
    app.run()
