from django.shortcuts import render


def home(request):

    return render(request, 'jornada_tattoo/pages/home.html')
