from django.shortcuts import render

def begin__main(request):
    return render(request, "begin/main.html", {
        'title': 'Revolution Idle Guides'
    })

def begin__prestige(request):
    return render(request, "begin/prestige.html", {
        'title': 'Revolution Idle Guides'
    })

def begin__ascention(request):
    return render(request, "begin/ascention.html", {
        'title': 'Revolution Idle Guides'
    })

def begin__way_to_infinity(request):
    return render(request, "begin/infinity.html", {
        'title': 'Revolution Idle Guides'
    })