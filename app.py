from flask import Flask, request, redirect, session, render_template_string
import sqlite3

app = Flask(__name__)
app.secret_key = "abc123"

def init():
    conn=sqlite3.connect("data.db")
    c=conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS users (u TEXT, p TEXT, role TEXT)")
    c.execute("CREATE TABLE IF NOT EXISTS students (name TEXT, id TEXT)")
    conn.commit()
    conn.close()

init()

conn=sqlite3.connect("data.db")
c=conn.cursor()
c.execute("INSERT OR IGNORE INTO users VALUES ('Agony','277891','admin')")
conn.commit()
conn.close()

@app.route("/",methods=["GET","POST"])
def login():
    msg=""
    if request.method=="POST":
        u=request.form["u"]
        p=request.form["p"]
        conn=sqlite3.connect("data.db")
        c=conn.cursor()
        c.execute("SELECT * FROM users WHERE u=? AND p=?", (u,p))
        if c.fetchone():
            session["user"]=u
            return redirect("/public")
        else:
            msg="错误"
    return f"""
    <h2>登录</h2>
    <form method="post">
    <input name="u"><input name="p" type="password">
    <button>登录</button></form>
    <a href="/register">注册</a>
    <p>{msg}</p>
    """

@app.route("/register",methods=["GET","POST"])
def register():
    if request.method=="POST":
        u=request.form["u"]
        p=request.form["p"]
        conn=sqlite3.connect("data.db")
        c=conn.cursor()
        c.execute("INSERT INTO users VALUES (?,?,?)",(u,p,"user"))
        conn.commit()
        return redirect("/")
    return """
    <h2>注册</h2>
    <form method="post">
    <input name="u"><input name="p">
    <button>注册</button>
    </form>
    """

@app.route("/public",methods=["GET","POST"])
def public():
    if "user" not in session:
        return redirect("/")

    result=[]
    if request.method=="POST":
        kw=request.form["kw"]
        conn=sqlite3.connect("data.db")
        c=conn.cursor()
        c.execute("SELECT * FROM students")
        for r in c.fetchall():
            if kw in r[0]:
                birth=r[1][6:14] if len(r[1])>=14 else ""
                if birth:
                    birth=f"{birth[:4]}-{birth[4:6]}-{birth[6:]}"
                result.append((r[0],birth))

    return render_template_string("""
    <h2>学生查询</h2>
    <form method="post">
    <input name="kw">
    <button>查</button>
    </form>

    {% for r in result %}
    <p>姓名: {{r[0]}}</p>
    <p>出生: {{r[1]}}</p>
    <p>学籍: 有</p>
    <hr>
    {% endfor %}
    """ ,result=result)
import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
