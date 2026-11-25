
import sqlite3

from flask import Flask, render_template
from lesson146 import insert_person, delete_person
from lesson151 import get_result_message

app = Flask(__name__)


@app.route("/")
@app.route("/<test_type>")
def index(test_type="success"):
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

        return render_template(
            "lesson154.html",
            message=message,
            status=result["status"],
            person_id=result["id"]
        )

    finally:
        connection.close()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
