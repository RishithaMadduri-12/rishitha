from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("blog.db")
    conn.row_factory = sqlite3.Row
    return conn

# Create table if not exists
def init_db():
    conn = get_db()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS posts(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        content TEXT
        )
    ''')
    conn.commit()
    conn.close()

init_db()

@app.route("/")
def home():
    conn = get_db()
    posts = conn.execute("SELECT * FROM posts").fetchall()
    conn.close()
    return render_template("home.html", posts=posts)

@app.route("/post/<int:id>")
def post(id):
    conn = get_db()
    post = conn.execute("SELECT * FROM posts WHERE id=?", (id,)).fetchone()
    conn.close()
    return render_template("post.html", post=post)

@app.route("/create", methods=("GET","POST"))
def create():
    if request.method == "POST":
        title = request.form["title"]
        content = request.form["content"]

        conn = get_db()
        conn.execute("INSERT INTO posts (title,content) VALUES (?,?)",(title,content))
        conn.commit()
        conn.close()

        return redirect("/")

    return render_template("create.html")

if __name__ == "__main__":
    app.run(debug=True)
