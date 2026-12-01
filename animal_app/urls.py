
from django.urls import path, include
from animal_app import views

urlpatterns = [
    path("/animales", views.animal, name='animales')
]