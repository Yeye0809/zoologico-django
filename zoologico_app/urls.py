
from django.urls import path
from zoologico_app import views

urlpatterns = [
    path('zoologicos/', views.zoologico, name ='zoologicos')
]