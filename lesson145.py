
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

        print("===== テスト1：存在しないIDの更新 =====", flush=True)

        result = update_person(
            connection, 999, "テスト花子", 25, "旅行"
        )

        print("更新結果:", result, flush=True)

        print("\n===== テスト2：存在しないIDの削除 =====", flush=True)

        result = delete_person(connection, 999)

        print("削除結果:", result, flush=True)

        print("\n===== テスト3：テーブル削除 =====", flush=True)

        with connection:
            connection.execute("DROP TABLE people")

        print("peopleテーブルを削除しました", flush=True)

        print("\n===== テスト4：登録エラー =====", flush=True)

        result = insert_person(
            connection, "テスト太郎", 30, "読書"
        )

        print("登録結果:", result, flush=True)

        print("\n===== テスト5：更新エラー =====", flush=True)

        result = update_person(
            connection, 1, "テスト太郎", 31, "映画"
        )

        print("更新結果:", result, flush=True)

        print("\n===== テスト6：削除エラー =====", flush=True)

        result = delete_person(connection, 1)

        print("削除結果:", result, flush=True)

    finally:
        connection.close()


if __name__ == "__main__":
    main()
