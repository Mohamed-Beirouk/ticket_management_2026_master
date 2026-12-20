from django.urls import path, include
from .views import *

urlpatterns = [
    path('', include('tickets.web_urls')),
    path('student_list/', student_list)
]
