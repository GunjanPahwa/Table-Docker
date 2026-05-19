from flask import Flask, render_template_string, request

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Multiplication Table Generator</title>
</head>
<body>
    <h2>Enter a Number</h2>

    <form method="POST">
        <input type="number" name="number" required>
        <button type="submit">Generate Table</button>
    </form>

    {% if table %}
        <h3>Table of {{ num }}</h3>
        <ul>
            {% for line in table %}
                <li>{{ line }}</li>
            {% endfor %}
        </ul>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    table = []
    num = None

    if request.method == "POST":
        num = int(request.form["number"])

        for i in range(1, 11):
            table.append(f"{num} x {i} = {num * i}")

    return render_template_string(HTML, table=table, num=num)

if __name__ == "__main__":
    app.run(host="0.0.0.0",debug=True)