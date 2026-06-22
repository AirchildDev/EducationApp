from django.urls import path
from.import  views

urlpatterns = [
    path('', views.home, name = 'home'),
    path('classroom/', views.classroom, name = 'classroom'),
    path('about/', views.about, name = 'about')

]