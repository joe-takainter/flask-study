
import sqlite3
import logging

from db_operations_v2 import (
    insert_person,
    update_person,
    delete_person
)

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

        print("===== テスト1：登録成功 =====", flush=True)

        result = insert_person(
            connection, "テスト太郎", 30, "読書"
        )

        print(result, flush=True)

        assert result["status"] == "success"
        assert result["id"] is not None

        person_id = result["id"]

        person = connection.execute(
            "SELECT name, age, hobby FROM people WHERE id = ?",
            (person_id,)
        ).fetchone()

        assert person == ("テスト太郎", 30, "読書")


        print("\n===== テスト2：更新成功 =====", flush=True)

        result = update_person(
            connection, person_id,
            "テスト太郎", 31, "映画"
        )

        print(result, flush=True)

        assert result["status"] == "success"
        assert result["id"] == person_id

        person = connection.execute(
            "SELECT name, age, hobby FROM people WHERE id = ?",
            (person_id,)
        ).fetchone()

        assert person == ("テスト太郎", 31, "映画")


        print("\n===== テスト3：削除成功 =====", flush=True)

        result = delete_person(connection, person_id)

        print(result, flush=True)

        assert result["status"] == "success"
        assert result["id"] == person_id

        count = connection.execute(
            "SELECT COUNT(*) FROM people"
        ).fetchone()[0]

        assert count == 0


        print("\n===== テスト4：存在しないIDの更新 =====", flush=True)

        result = update_person(
            connection, 999, "花子", 25, "旅行"
        )

        print(result, flush=True)

        assert result["status"] == "not_found"
        assert result["id"] is None


        print("\n===== テスト5：存在しないIDの削除 =====", flush=True)

        result = delete_person(connection, 999)

        print(result, flush=True)

        assert result["status"] == "not_found"
        assert result["id"] is None


        # 意図的にテーブルを削除する
        with connection:
            connection.execute("DROP TABLE people")


        print("\n===== テスト6：登録エラー =====", flush=True)

        result = insert_person(
            connection, "花子", 25, "旅行"
        )

        print(result, flush=True)

        assert result["status"] == "db_error"
        assert result["id"] is None


        print("\n===== テスト7：更新エラー =====", flush=True)

        result = update_person(
            connection, 1, "花子", 26, "音楽"
        )

        print(result, flush=True)

        assert result["status"] == "db_error"
        assert result["id"] is None


        print("\n===== テスト8：削除エラー =====", flush=True)

        result = delete_person(connection, 1)

        print(result, flush=True)

        assert result["status"] == "db_error"
        assert result["id"] is None


        print("\n===== すべてのテストに成功しました =====")


    finally:

        connection.close()


if __name__ == "__main__":
    main()
