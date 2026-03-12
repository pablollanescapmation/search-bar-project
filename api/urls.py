from django.urls import path

from .views import search_items

urlpatterns = [
    path('search/', search_items, name='search-items'),
]
