
SUCCESS_MESSAGES = {
    "insert": "登録しました！",
    "update": "更新しました！",
    "delete": "削除しました！"
}


STATUS_MESSAGES = {
    "not_found": "対象の人物が見つかりません。",
    "db_error": "データベースエラーが発生しました。"
}


STATUS_CATEGORIES = {
    "success": "success",
    "not_found": "warning",
    "db_error": "error"
}


def get_result_message(result, operation):

    status = result.get("status")

    if status == "success":

        message = SUCCESS_MESSAGES.get(
            operation,
            "処理が成功しました。"
        )

    else:

        message = STATUS_MESSAGES.get(
            status,
            "不明なエラーが発生しました。"
        )

    category = STATUS_CATEGORIES.get(
        status,
        "error"
    )

    return message, category
