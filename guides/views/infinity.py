from django.shortcuts import render

def infinity__main(request):
    render(request, "infinity/main.html", {})

def infinity__tree(request):
    render(request, "infinity/tree.html", {})

def infinity__generators(request):
    render(request, "infinity/generators.html", {})

def infinity__challenges(request):
    render(request, "infinity/challenges.html", {})

def infinity__stars(request):
    render(request, "infinity/stars.html", {})

def infinity__more_ip(request):
    render(request, "infinity/more_ip.html", {})