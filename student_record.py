def create_student(name: str, marks: int) -> dict:
    """Return a student record as a dictionary."""
    return {"name": name, "marks": marks}

student = create_student("Himanshu", 92)
print(f"Student: {student}")