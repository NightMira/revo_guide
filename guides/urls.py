from django.urls import path
from .views.home import home_page
from .views.begin import (
    begin__main,
    begin__ascention,
    begin__prestige,
    begin__promote,
    begin__way_to_infinity,
)

urlpatterns = [
    path('', home_page, name='home'),

    path('begin', begin__main, name='begin__main'),
    path('ascention', begin__ascention, name='begin__ascention'),
    path('prestige', begin__prestige, name='begin__prestige'),
    path('promote', begin__promote, name='begin__promote'),
    path('way_to_infinity', begin__way_to_infinity, name='begin__way_to_infinity'),
]