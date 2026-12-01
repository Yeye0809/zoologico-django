from django.shortcuts import render

def cuidador(request):
    return render(request, 'cuidadores.html')