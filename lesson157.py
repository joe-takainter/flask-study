
from result_messages import get_result_message


def main():

    print("===== テスト1：登録成功 =====")

    result = {"status": "success", "id": 1}

    message, category = get_result_message(
        result, "insert"
    )

    print(message, category)

    assert message == "登録しました！"
    assert category == "success"


    print("\n===== テスト2：更新成功 =====")

    message, category = get_result_message(
        result, "update"
    )

    print(message, category)

    assert message == "更新しました！"
    assert category == "success"


    print("\n===== テスト3：削除成功 =====")

    message, category = get_result_message(
        result, "delete"
    )

    print(message, category)

    assert message == "削除しました！"
    assert category == "success"


    print("\n===== テスト4：対象なし =====")

    result = {"status": "not_found", "id": None}

    message, category = get_result_message(
        result, "delete"
    )

    print(message, category)

    assert message == "対象の人物が見つかりません。"
    assert category == "warning"


    print("\n===== テスト5：DBエラー =====")

    result = {"status": "db_error", "id": None}

    message, category = get_result_message(
        result, "insert"
    )

    print(message, category)

    assert message == "データベースエラーが発生しました。"
    assert category == "error"


    print("\n===== テスト6：不明なstatus =====")

    result = {"status": "unknown", "id": None}

    message, category = get_result_message(
        result, "update"
    )

    print(message, category)

    assert message == "不明なエラーが発生しました。"
    assert category == "error"


    print("\n===== テスト7：statusが存在しない =====")

    result = {}

    message, category = get_result_message(
        result, "insert"
    )

    print(message, category)

    assert message == "不明なエラーが発生しました。"
    assert category == "error"


    print("\n===== テスト8：不明な操作 =====")

    result = {"status": "success", "id": 1}

    message, category = get_result_message(
        result, "unknown"
    )

    print(message, category)

    assert message == "処理が成功しました。"
    assert category == "success"


    print("\n===== すべてのテストに成功しました =====")


if __name__ == "__main__":
    main()
