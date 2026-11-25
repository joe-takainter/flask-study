
import sqlite3

from flask import Flask, render_template
from flask import flash, redirect, url_for, abort

from lesson146 import insert_person, delete_person
from lesson151 import get_result_message

app = Flask(__name__)
app.secret_key = "lesson155-practice-secret"


@app.route("/")
def index():
    return render_template("lesson155.html")


@app.route("/test/<test_type>", methods=["POST"])
def test_result(test_type):

    if test_type not in ("success", "not_found", "db_error"):
        abort(404)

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

        if test_type == "not_found":
            result = delete_person(connection, 999)
            operation = "delete"

        elif test_type == "db_error":
            with connection:
                connection.execute("DROP TABLE people")

            result = insert_person(
                connection, "テスト太郎", 30, "読書"
            )
            operation = "insert"

        else:
            result = insert_person(
                connection, "テスト太郎", 30, "読書"
            )
            operation = "insert"

        message = get_result_message(result, operation)

        flash(message, result["status"])

        return redirect(url_for("index"))

    finally:
        connection.close()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
