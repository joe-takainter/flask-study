
import sqlite3

from flask import Flask, render_template
from lesson146 import insert_person
from lesson151 import get_result_message

app = Flask(__name__)


@app.route("/")
def index():
    connection = sqlite3.connect(":memory:")

    try:
        with connection:
            connection.execute(
                """
                CREATE TABLE people (
                    id INTEGER PRIMARY KEY,
                    name TEXT,
                    age INTEGER,
                    hobby TEXT
                )
                """
            )

        result = insert_person(
            connection, "テスト太郎", 30, "読書"
        )

        message = get_result_message(result, "insert")

        return render_template(
            "lesson152.html",
            message=message,
            status=result["status"],
            person_id=result["id"]
        )

    finally:
        connection.close()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
