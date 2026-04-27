from flask import Flask
from flask_mysqldb import MySQL

app = Flask(__name__)
app.config.from_pyfile('config.py')
mysql = MySQL(app)

with app.app_context():
    cur = mysql.connection.cursor()
    cur.execute("SHOW TABLES;")
    print(cur.fetchall())
