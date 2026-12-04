
import os
import sqlite3
import tempfile

from pathlib import Path
from unittest.mock import patch

# テスト専用の秘密鍵を設定してから読み込む
os.environ["FLASK_SECRET_KEY"] = "lesson158-test-key"

import app as addressbook


def main():

    addressbook.app.config["TESTING"] = True

    with tempfile.TemporaryDirectory() as temp_dir:

        db_path = Path(temp_dir) / "test_people.db"

        def get_test_connection():

            connection = sqlite3.connect(db_path)

            connection.row_factory = sqlite3.Row

            return connection


        def get_person_count():

            connection = get_test_connection()

            try:

                return connection.execute(
                    "SELECT COUNT(*) FROM people"
                ).fetchone()[0]

            finally:

                connection.close()


        # テスト専用テーブルの作成
        connection = get_test_connection()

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

        finally:

            connection.close()


        # 本番用の接続関数をテスト用に置き換える
        with patch.object(
            addressbook,
            "get_db_connection",
            get_test_connection
        ):

            client = addressbook.app.test_client()


            print("===== テスト1：トップページ =====")

            response = client.get("/")

            assert response.status_code == 200

            print("成功")


            print("\n===== テスト2：一覧画面 =====")

            response = client.get("/people")

            assert response.status_code == 200

            print("成功")


            print("\n===== テスト3：登録画面 =====")

            response = client.get("/add")

            assert response.status_code == 200

            print("成功")


            print("\n===== テスト4：新規登録 =====")

            response = client.post(
                "/add",
                data={
                    "name": "テスト太郎",
                    "age": "30",
                    "hobby": "読書"
                },
                follow_redirects=True
            )

            assert response.status_code == 200

            assert "登録しました！" in response.get_data(
                as_text=True
            )

            assert get_person_count() == 1

            print("成功")


            print("\n===== テスト5：重複登録 =====")

            response = client.post(
                "/add",
                data={
                    "name": "テスト太郎",
                    "age": "30",
                    "hobby": "読書"
                }
            )

            assert response.status_code == 200

            assert "同じ名前が登録されています。" in (
                response.get_data(as_text=True)
            )

            assert get_person_count() == 1

            print("成功")


            print("\n===== テスト6：人物詳細画面 =====")

            response = client.get("/people/1")

            assert response.status_code == 200

            assert "テスト太郎" in response.get_data(
                as_text=True
            )

            print("成功")


            print("\n===== テスト7：編集画面 =====")

            response = client.get("/edit/1")

            assert response.status_code == 200

            print("成功")


            print("\n===== テスト8：更新処理 =====")

            response = client.post(
                "/edit/1",
                data={
                    "name": "テスト太郎",
                    "age": "31",
                    "hobby": "映画"
                },
                follow_redirects=True
            )

            assert response.status_code == 200

            assert "更新しました！" in response.get_data(
                as_text=True
            )

            connection = get_test_connection()

            try:

                person = connection.execute(
                    "SELECT * FROM people WHERE id = 1"
                ).fetchone()

                assert person["age"] == 31
                assert person["hobby"] == "映画"

            finally:

                connection.close()

            print("成功")


            print("\n===== テスト9：更新時のDBエラー =====")

            with patch.object(
                addressbook.db_operations_v2,
                "update_person",
                return_value={
                    "status": "db_error",
                    "id": None
                }
            ):

                response = client.post(
                    "/edit/1",
                    data={
                        "name": "テスト太郎",
                        "age": "32",
                        "hobby": "音楽"
                    },
                    follow_redirects=True
                )

                html = response.get_data(as_text=True)

                assert response.status_code == 200

                assert "データベースエラーが発生しました。" in html

                assert "更新しました！" not in html

            connection = get_test_connection()

            try:

                person = connection.execute(
                    "SELECT * FROM people WHERE id = 1"
                ).fetchone()

                assert person["age"] == 31
                assert person["hobby"] == "映画"

            finally:

                connection.close()

            print("成功")


            print("\n===== テスト10：削除確認画面 =====")

            response = client.get("/delete/1")

            assert response.status_code == 200

            assert get_person_count() == 1

            print("成功")


            print("\n===== テスト11：削除処理 =====")

            response = client.post(
                "/delete/1",
                follow_redirects=True
            )

            assert response.status_code == 200

            assert "削除しました！" in response.get_data(
                as_text=True
            )

            assert get_person_count() == 0

            print("成功")


            print("\n===== テスト12：存在しない人物の更新 =====")

            response = client.post(
                "/edit/999",
                data={
                    "name": "テスト花子",
                    "age": "25",
                    "hobby": "旅行"
                },
                follow_redirects=True
            )

            assert response.status_code == 200

            assert "その人は登録されていません。" in (
                response.get_data(as_text=True)
            )

            print("成功")


            print("\n===== テスト13：存在しない人物の削除 =====")

            response = client.post(
                "/delete/999",
                follow_redirects=True
            )

            assert response.status_code == 200

            assert "その人は登録されていません。" in (
                response.get_data(as_text=True)
            )

            assert get_person_count() == 0

            print("成功")


    print("\n===== 全13項目のテストに成功しました =====")

    print("テスト専用データベースの削除完了")


if __name__ == "__main__":
    main()
