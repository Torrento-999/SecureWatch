from flask import Flask, render_template, request
import psycopg2

app = Flask(__name__)

conn = psycopg2.connect(
    dbname="securewatch",
    user="postgres",
    password="vivek123",
    host="localhost",
    port="5432"
)

@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        cur = conn.cursor()

        cur.execute(
            """
            INSERT INTO users(username,password)
            VALUES(%s,%s)
            """,
            (username,password)
        )

        conn.commit()

        cur.close()

        return "User Registered Successfully"

    return render_template("register.html")

if __name__ == "__main__":
    app.run(debug=True)