from django.shortcuts import render

# Create your views here.
def zoologico(request):
    return render(request, 'zoologico.html')
