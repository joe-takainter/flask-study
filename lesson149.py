
import sqlite3
import logging

from lesson146 import insert_person, update_person, delete_person

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s %(message)s"
)


def show_result(result, operation):
    status = result["status"]

    if status == "success":
        if operation == "insert":
            print("登録しました")

        elif operation == "update":
            print("更新しました")

        elif operation == "delete":
            print("削除しました")

        else:
            print("処理が成功しました")

    elif status == "not_found":
        print("対象の人物が見つかりません")

    elif status == "db_error":
        print("データベースエラーが発生しました")

    else:
        print("不明な処理結果です")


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

        print("===== テスト1：登録 =====", flush=True)

        result = insert_person(
            connection, "テスト太郎", 30, "読書"
        )

        show_result(result, "insert")

        person_id = result["id"]

        print("\n===== テスト2：更新 =====", flush=True)

        result = update_person(
            connection, person_id, "テスト太郎", 31, "映画"
        )

        show_result(result, "update")

        print("\n===== テスト3：削除 =====", flush=True)

        result = delete_person(connection, person_id)

        show_result(result, "delete")

        print("\n===== テスト4：存在しないIDの削除 =====", flush=True)

        result = delete_person(connection, 999)

        show_result(result, "delete")

        print("\n===== テスト5：データベースエラー =====", flush=True)

        with connection:
            connection.execute("DROP TABLE people")

        result = delete_person(connection, 1)

        show_result(result, "delete")

    finally:
        connection.close()


if __name__ == "__main__":
    main()
