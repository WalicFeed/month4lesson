from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.HomeView.as_view(), name='home'),
    path('person_mk/', views.PersonMkView.as_view(), name='person_mk'),
    path('fighters/', views.FighterListView.as_view(), name='fighters_list'),
    path('fighters/<int:id>/', views.FighterDetailView.as_view(), name='fighter_id'),
    path('search/', views.SearchView.as_view(), name='search'),
]
