from django.urls import path
from .views.home import home_page

urlpatterns = [
    path('', home_page, name='home'),

]