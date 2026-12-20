from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response

STUDENTS = [
    {"id": 1, "name": "Ahmed Salem", "age": 20, "grade": "A"},
    {"id": 2, "name": "Fatima Mint Ali", "age": 21, "grade": "B"},
    {"id": 3, "name": "Mohamed Vall", "age": 19, "grade": "A"},
    {"id": 4, "name": "Aminata Diop", "age": 22, "grade": "C"},
    {"id": 5, "name": "Cheikh Ould Brahim", "age": 20, "grade": "B"},
    {"id": 6, "name": "Mariem Sidi", "age": 21, "grade": "A"},
    {"id": 7, "name": "Oumar Ba", "age": 23, "grade": "B"},
    {"id": 8, "name": "Khadija Hamdi", "age": 19, "grade": "C"},
    {"id": 9, "name": "Sidi Yahya", "age": 22, "grade": "A"},
    {"id": 10, "name": "Aicha Kane", "age": 20, "grade": "B"},
    {"id": 11, "name": "Aicha sidi", "age": 20, "grade": "B"},
]
@api_view(['GET'])
def student_list(request):
    return Response(STUDENTS)