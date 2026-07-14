from django.shortcuts import render

def begin__main(request):
    render(request, "begin/main.html", {})

def begin__prestige(request):
    render(request, "begin/prestige.html", {})

def begin__ascention(request):
    render(request, "begin/ascention.html")

def begin__way_to_infinity(request):
    render(request, "begin/infinity.html")