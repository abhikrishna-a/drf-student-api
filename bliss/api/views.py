# views.py
import json
from django.http import JsonResponse
from .models import Student


def student_list(request):

    # GET → list students
    if request.method == "GET":
        students = Student.objects.all()

        data = list(students.values())

        return JsonResponse(data, safe=False)


    # POST → create student
    if request.method == "POST":
        body = json.loads(request.body)

        student = Student.objects.create(
            name=body.get("name"),
            age=body.get("age"),
            email=body.get("email"),
        )

        return JsonResponse(
            {
                "id": student.id,
                "name": student.name,
                "age": student.age,
                "email": student.email,
            }
        )