
import sqlite3
import logging

from db_operations import insert_person, update_person, delete_person

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s %(message)s"
)


def main():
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

        print("===== 1. 登録 =====", flush=True)

        person_id = insert_person(
            connection, "テスト次郎", 28, "スポーツ"
        )

        print("登録ID:", person_id, flush=True)

        print("\n===== 2. 更新 =====", flush=True)

        result = update_person(
            connection, person_id, "テスト次郎", 29, "読書"
        )

        print("更新結果:", result, flush=True)

        print("\n===== 3. 更新後の確認 =====", flush=True)

        row = connection.execute(
            "SELECT * FROM people WHERE id = ?",
            (person_id,)
        ).fetchone()

        print("人物情報:", row, flush=True)

        print("\n===== 4. 削除 =====", flush=True)

        result = delete_person(connection, person_id)

        print("削除結果:", result, flush=True)

        print("\n===== 5. 削除後の確認 =====", flush=True)

        count = connection.execute(
            "SELECT COUNT(*) FROM people"
        ).fetchone()[0]

        print("登録件数:", count, flush=True)

    finally:
        connection.close()


if __name__ == "__main__":
    main()
