from django.shortcuts import render

def begin__main(request):
    return render(request, "begin/main.html", {
        'title': 'Revolution Idle Guides'
    })

def begin__ascention(request):
    return render(request, "begin/ascention.html", {
        'title': 'Revolution Idle Guides'
    })

def begin__prestige(request):
    return render(request, "begin/prestige.html", {
        'title': 'Revolution Idle Guides'
    })

def begin__promote(request):
    return render(request, "begin/promote.html")

def begin__way_to_infinity(request):
    return render(request, "begin/infinity.html", {
        'title': 'Revolution Idle Guides'
    })

def begin__transfer(request):
    return render(request, "begin/transfer.html", {})

def begin__time(request):
    return render(request, "begin/time.html")