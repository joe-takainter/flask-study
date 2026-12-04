
import sqlite3
import logging

logger = logging.getLogger(__name__)


def insert_person(connection, name, age, hobby):

    try:
        with connection:

            cursor = connection.execute(
                """
                INSERT INTO people (name, age, hobby)
                VALUES (?, ?, ?)
                """,
                (name, age, hobby)
            )

        logger.info("登録に成功しました")

        return {
            "status": "success",
            "id": cursor.lastrowid
        }

    except sqlite3.Error as e:

        logger.exception("登録エラー: %s", e)

        return {
            "status": "db_error",
            "id": None
        }


def update_person(connection, person_id, name, age, hobby):

    try:
        with connection:

            cursor = connection.execute(
                """
                UPDATE people
                SET name = ?, age = ?, hobby = ?
                WHERE id = ?
                """,
                (name, age, hobby, person_id)
            )

            updated_count = cursor.rowcount

        if updated_count > 0:

            logger.info("更新に成功しました")

            return {
                "status": "success",
                "id": person_id
            }

        logger.warning("更新対象が見つかりません")

        return {
            "status": "not_found",
            "id": None
        }

    except sqlite3.Error as e:

        logger.exception("更新エラー: %s", e)

        return {
            "status": "db_error",
            "id": None
        }


def delete_person(connection, person_id):

    try:
        with connection:

            cursor = connection.execute(
                "DELETE FROM people WHERE id = ?",
                (person_id,)
            )

            deleted_count = cursor.rowcount

        if deleted_count > 0:

            logger.info("削除に成功しました")

            return {
                "status": "success",
                "id": person_id
            }

        logger.warning("削除対象が見つかりません")

        return {
            "status": "not_found",
            "id": None
        }

    except sqlite3.Error as e:

        logger.exception("削除エラー: %s", e)

        return {
            "status": "db_error",
            "id": None
        }
