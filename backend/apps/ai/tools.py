from apps.grade.models import Grade
from apps.students.models import Student


def get_student_grades(student_id: int) -> dict:
    student = Student.objects.filter(pk=student_id).first()
    if not student:
        return {"error": f"Aluno com ID {student_id} não encontrado."}

    grades = Grade.objects.filter(enrollment__student=student).select_related(
        "assessment"
    )

    return {
        "student": student.full_name,
        "grades": [
            {
                "assessment": g.assessment.title,
                "score": float(g.score),
                "max_score": float(g.assessment.max_score),
            }
            for g in grades
        ],
    }


def search_student_by_name(name: str) -> dict:
    students = Student.objects.filter(full_name__icontains=name.strip())[:5]
    if not students:
        return {"students": [], "message": f"Nenhum aluno encontrado com '{name}'."}

    return {
        "students": [
            {
                "id": s.id,
                "full_name": s.full_name,
                "registration_number": s.registration_number,
                "is_active": s.is_active,
            }
            for s in students
        ]
    }
