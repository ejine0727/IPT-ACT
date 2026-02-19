from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),       # homepage
    path('add/', views.add_record, name='add_record'),
    path('show/', views.show_records, name='show_records'),
]
