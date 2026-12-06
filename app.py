from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Home page with search form
@app.route("/", methods=["GET", "POST"])
def index():
    results = None
    if request.method == "POST":
        # Collect form data
        filters = {key: request.form[key].strip() for key in request.form if request.form[key].strip() != ""}

        # Build SQL query dynamically
        query = "SELECT * FROM objects"
        params = []

        if filters:
            clauses = []
            for key, value in filters.items():
                # Wrap column names in double quotes (important for spaces)
                # Handle numeric values differently from text
                try:
                    num_value = float(value)
                    clauses.append(f'"{key}" = ?')
                    params.append(num_value)
                except ValueError:
                    # For text, do case-insensitive match
                    clauses.append(f'LOWER("{key}") = LOWER(?)')
                    params.append(value)
            query += " WHERE " + " AND ".join(clauses)

        # Execute query
        conn = sqlite3.connect("orbits.db")
        conn.row_factory = sqlite3.Row
        cur = conn.cursor()
        cur.execute(query, params)
        results = cur.fetchall()
        conn.close()

    return render_template("index.html", results=results)

if __name__ == "__main__":
    app.run(debug=True)
