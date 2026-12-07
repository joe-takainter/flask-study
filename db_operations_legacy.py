
import db_operations_v2


def insert_person(connection, name, age, hobby):

    result = db_operations_v2.insert_person(
        connection,
        name,
        age,
        hobby
    )

    return result["status"] == "success"


def update_person(connection, person_id, name, age, hobby):

    result = db_operations_v2.update_person(
        connection,
        person_id,
        name,
        age,
        hobby
    )

    return result["status"] == "success"


def delete_person_from_db(connection, person_id):

    result = db_operations_v2.delete_person(
        connection,
        person_id
    )

    return result["status"] == "success"
