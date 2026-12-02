from datetime import datetime, date

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")


def make_student(fio, birthdate, group, gpa):
    rec = {"fio": fio, "birthdate": birthdate, "group": group, "gpa": gpa}

    validate_student(rec)

    rec["gpa"] = float(rec["gpa"])

    return rec


def validate_student(rec) -> None:
    if not isinstance(rec, dict):
        raise ValueError("Student record must be a dictionary")

    if set(rec) != set(STUDENT_FIELDS):
        raise ValueError("Student record must contain fields: 'fio', 'birthdate', 'group', 'gpa'")

    if not isinstance(rec["fio"], str): raise TypeError("fio must be a string")
    if rec["fio"] == '': raise ValueError("fio must not be empty")

    if not isinstance(rec["birthdate"], str): raise TypeError("birthdate must be a string")

    err = False
    try:
        if date.today() < date.fromisoformat(rec["birthdate"]):
            err = True
    except ValueError: raise ValueError("birthdate must be in an ISO format YYYY-MM-DD")
    finally:
        if err: raise ValueError("birthdate must not be in the future")

    if not isinstance(rec["group"], str): raise TypeError("group must be a string")
    if rec["group"] == '': raise ValueError("group must not be empty")

    if not isinstance(rec["gpa"], (int, float)): raise ValueError("gpa must be a number")
    if not (0 <= rec["gpa"] <= 5): raise ValueError("gpa must be withing a range from 0 to 5")


def student_age(rec, today=None):
    validate_student(rec)

    b = date.fromisoformat(rec["birthdate"])
    today = today or date.today()
    age = today.year - b.year
    if (today.month, today.day) < (b.month, b.day):
        age -= 1
    return age


def student_to_dict(rec):
    validate_student(rec)

    return {
        "fio": rec["fio"],
        "birthdate": rec["birthdate"],
        "group": rec["group"],
        "gpa": rec["gpa"]
    }


def student_from_dict(d):
    rec = {
        "fio": d["fio"],
        "birthdate": d["birthdate"],
        "group": d["group"],
        "gpa": d["gpa"]
    }
    validate_student(rec)

    return rec


def format_student(rec):
    validate_student(rec)
    return f"Имя: {rec["fio"]}, Группа: {rec["group"]}, Оценка: {rec["gpa"]}"


def update_student(rec, **fields) -> STUDENT_FIELDS:
    validate_student(rec)
    if not all([field in STUDENT_FIELDS for field in fields.keys()]):
        raise KeyError("Student record must only contain fields: 'fio', 'birthdate', 'group', 'gpa'")
    for field in fields.keys():
        rec[field] = fields[field]
    validate_student(rec)
    return rec