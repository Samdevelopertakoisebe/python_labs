import json
from pathlib import Path
from .models import student_to_dict, student_from_dict


def students_to_json(students: list[dict], path: str | Path) -> None:
    data = [student_to_dict(student) for student in students]

    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)

def students_from_json(path: str | Path) -> list[dict]:
    with open(path, "r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, list):
        raise ValueError("JSON must contain a list of students")
    students = []
    for i, record in enumerate(data, start=1):
        try:
            student = student_from_dict(record)
            students.append(student)
        except Exception as err:
            raise ValueError(f"Incorrect entry №{i}: {err}") from err
    return students


if __name__ == "__main__":
    path = Path(__file__ + "../../../../data/lab08/students_input.json").resolve()
    result = students_from_json(path)
    path2 = Path(__file__ + "../../../../data/lab08/students_output.json").resolve()
    students_to_json(result, path2)
    path3 = Path(__file__ + "../../../../data/lab08/students_bad.json").resolve()
    students_from_json(path3)
