from flask import Flask, request, redirect
import mysql.connector
import random, string

app = Flask(__name__)

def db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Anusha1710297*",
        database="urlshortner"
    )

# ---------- HOME ----------
@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        long_url = request.form.get("long_url")

        if not long_url:
            return "No URL received"

        code = ''.join(random.choices(string.ascii_letters + string.digits, k=6))

        print("INSERTING:", long_url, code)

        con = db()
        cur = con.cursor()

        cur.execute(
            "INSERT INTO urls (user_id, long_url, short_url) VALUES (%s, %s, %s)",
            (1, long_url, code)
        )

        con.commit()
        con.close()

        return f"Saved! Open: http://127.0.0.1:5000/{code}"

    return '''
        <h2>Test URL Shortener</h2>
        <form method="POST">
            <input name="long_url" placeholder="Enter URL">
            <button>Shorten</button>
        </form>
    '''

# ---------- REDIRECT ----------
@app.route("/<code>")
def go(code):
    print("LOOKING:", code)

    con = db()
    cur = con.cursor()

    cur.execute("SELECT long_url FROM urls WHERE short_url=%s", (code,))
    result = cur.fetchone()

    print("RESULT:", result)

    con.close()

    if result:
        return redirect(result[0])
    return "URL not found"


app.run(debug=True)