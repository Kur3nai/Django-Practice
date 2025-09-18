from django.urls import path
from . import views

urlpatterns = [
    path('', views.main, name='main'),
    path('members/', views.members, name='members'),
    path('members/details/<int:id>', views.details, name='details'),
    path('templates/', views.testing, name='testing'),   
    path('templates2/', views.testing2, name='testing'),   
] 