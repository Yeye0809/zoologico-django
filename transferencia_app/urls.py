from django.urls import path
from transferencia_app import views

urlpatterns = [
    path('/transferencias', views.transferencia)

]