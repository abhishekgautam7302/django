from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import *
from .detect import recognize_face
import cv2, os
from datetime import date
from django.core.files.storage import default_storage

def home(request):
    return render(request, "home.html")


@csrf_exempt
def add_student(request):
    if request.method == "POST":
        name = request.POST.get("name")
        roll_no = request.POST.get("roll_no")
        course = request.POST.get("course")
        batch = request.POST.get("batch")
        lacture = request.POST.get("lacture")
        image = request.FILES.get("image")

        saved_image = default_storage.save(f"images/{name}.jpg", image)

        student = Student.objects.create(
            name=name,
            roll_no=roll_no,
            course=course,
            batch=batch,
            lacture=lacture,
            image=saved_image
        )

        return JsonResponse({"message": "Student Added Successfully"})

    return JsonResponse({"error": "Use POST only"})


@csrf_exempt
def mark_attendance(request):
    if request.method == "POST":
        uploaded = request.FILES.get("file")

        temp_path = default_storage.save("temp_face.jpg", uploaded)
        full_path = f"media/{temp_path}"

        name = recognize_face(full_path)

        if not name:
            return JsonResponse({"message": "Face not recognized"})

        student = Student.objects.filter(name=name).first()

        if not student:
            return JsonResponse({"message": "Student not found in DB"})

        already = Attendance.objects.filter(student=student, date=date.today()).exists()

        if already:
            return JsonResponse({"message": f"{name} already marked today"})

        Attendance.objects.create(student=student)

        os.remove(full_path)

        return JsonResponse({"message": f"Attendance marked for {name}"})

    return JsonResponse({"error": "POST only"})


def get_students(request):
    students = Student.objects.all()
    data = [
        {
            "name": s.name,
            "roll_no": s.roll_no,
            "course": s.course,
            "batch": s.batch,
            "lacture": s.lacture,
            "image": request.build_absolute_uri(s.image.url)
        }
        for s in students
    ]
    return JsonResponse(data, safe=False)


def attendances(request):
    records = Attendance.objects.select_related("student").order_by("-date", "-time")
    data = [
        {
            "name": r.student.name,
            "roll_no": r.student.roll_no,
            "date": r.date,
            "time": r.time,
        }
        for r in records
    ]
    return JsonResponse(data, safe=False)
