from fastapi import FastAPI

app = FastAPI()


students = [
    {"id": 1, "name": "Akhil", "course": "Python", "city": "Hyderabad"},
    {"id": 2, "name": "Sai", "course": "FastAPI", "city": "Vijayawada"},
    {"id": 3, "name": "Ravi", "course": "SQL", "city": "Guntur"},
    {"id": 4, "name": "Kiran", "course": "Python", "city": "Vizag"},
    {"id": 5, "name": "Meena", "course": "FastAPI", "city": "Chennai"},
    {"id": 6, "name": "Hemanth", "course": "Python", "city": "Hyderabad"}
]


@app.get('/students')
def get_students(course: str | None = None, city: str | None = None):
    filtered_students = get_students
    if course is not None:
        filtered_students = [
            student for student in filtered_students
            if student["course"].lower() == course.lower()
        ]
    if city is not None:
        filtered_students = [
            student for student in filtered_students
            if student["city"].lower() == city.lower()
        ]
    return filtered_students
        