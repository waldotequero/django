from django.urls import path
from myapp import views

urlpatterns = [
    path('', views.home, name='my_home'),
    path('about/', views.about, name='my_about')
]