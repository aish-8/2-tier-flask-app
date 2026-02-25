from flask import Flask, request, render_template_string
import MySQLdb

app = Flask(__name__)

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Two Tier App</title>
</head>
<body>
    <h2>Enter Name</h2>
    <form method="POST">
        <input type="text" name="username" required>
        <button type="submit">Submit</button>
    </form>

    <h3>Stored Data:</h3>
    <ul>
    {% for row in data %}
        <li>{{ row[1] }}</li>
    {% endfor %}
    </ul>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    db = MySQLdb.connect(
        host="mysql-container",
        user="root",
        passwd="rootpass",
        db="mydb"
    )

    cursor = db.cursor()

    # Create table if not exists
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(50)
        )
    """)

    if request.method == "POST":
        name = request.form["username"]
        cursor.execute("INSERT INTO users (name) VALUES (%s)", (name,))
        db.commit()

    cursor.execute("SELECT * FROM users")
    data = cursor.fetchall()

    db.close()

    return render_template_string(HTML_PAGE, data=data)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
