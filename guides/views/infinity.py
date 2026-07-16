from django.shortcuts import render

def infinity__main(request):
    return render(request, "infinity/main.html", {
        'title': 'Revolution Idle Guides'
    })

def infinity__tree(request):
    return render(request, "infinity/tree.html", {
        'title': 'Revolution Idle Guides'
    })

def infinity__generators(request):
    return render(request, "infinity/generators.html", {
        'title': 'Revolution Idle Guides'
    })

def infinity__challenges(request):
    return render(request, "infinity/challenges.html", {
        'title': 'Revolution Idle Guides'
    })

def infinity__stars(request):
    return render(request, "infinity/stars.html", {
        'title': 'Revolution Idle Guides'
    })

def infinity__more_ip(request):
    return render(request, "infinity/more_ip.html", {
        'title': 'Revolution Idle Guides'
    })