from django.urls import path
from myapp import views

urlpatterns=[
    path('', views.home, name='home'),
    path('add/', views.add_student, name='add'),
    path('view/', views.view_students, name='view'),
]