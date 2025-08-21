from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, 'web/index.html')

def servicios(request):
    return render(request, 'web/servicios.html')

def nosotros(request):
    return render(request, 'web/nosotros.html')

def pagos(request):
    return render(request, 'web/pagos.html')