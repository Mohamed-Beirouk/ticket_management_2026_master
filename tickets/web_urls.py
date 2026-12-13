from django.urls import path
from . import web_views as v

app_name = 'web'

urlpatterns = [
    path('', v.ticket_list, name='ticket_list'),
    path('new/', v.ticket_create, name='ticket_create'),
    path('<int:pk>/', v.ticket_detail, name='ticket_detail'),
    path('<int:pk>/edit/', v.ticket_edit, name='ticket_edit'),
    path('<int:pk>/delete/', v.ticket_delete, name='ticket_delete'),
    path('categories/', v.category_list, name='category_list'),
    path('categories/new/', v.category_create, name='category_create'),
    path('categories/<int:pk>/edit/', v.category_edit, name='category_edit'),
    path('categories/<int:pk>/delete/', v.category_delete, name='category_delete'),
    path('comments/<int:pk>/edit/', v.comment_edit, name='comment_edit'),
    path('comments/<int:pk>/delete/', v.comment_delete, name='comment_delete'),
]