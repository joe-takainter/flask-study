
import sqlite3
import logging

from lesson146 import insert_person, update_person, delete_person

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s %(message)s"
)


def get_result_message(result, operation):
    status = result["status"]

    success_messages = {
        "insert": "登録しました",
        "update": "更新しました",
        "delete": "削除しました"
    }

    if status == "success":
        return success_messages.get(
            operation, "処理が成功しました"
        )

    elif status == "not_found":
        return "対象の人物が見つかりません"

    elif status == "db_error":
        return "データベースエラーが発生しました"

    else:
        return "不明な処理結果です"


def show_result(result, operation):
    message = get_result_message(result, operation)
    print(message, flush=True)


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

        print("\n===== テスト4：存在しないID =====", flush=True)

        result = delete_person(connection, 999)
        show_result(result, "delete")

        print("\n===== テスト5：DBエラー =====", flush=True)

        with connection:
            connection.execute("DROP TABLE people")

        result = delete_person(connection, 1)
        show_result(result, "delete")

    finally:
        connection.close()


if __name__ == "__main__":
    main()
