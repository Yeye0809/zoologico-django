
from django.urls import path
from cuidador_app import views

urlpatterns= [
    path('cuidadores/', views.cuidador, name='cuidadores'),
]