from flask import Flask, render_template, request, redirect, url_for
import db

app = Flask(__name__)


@app.route("/")
def index():
    tasks = db.list_tasks()
    return render_template("index.html", tasks=tasks)


if __name__ == "__main__":
    app.run(debug=True)
