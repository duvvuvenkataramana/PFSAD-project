from django.urls import path
from . import views

urlpatterns = [
    path('', views.scholarship_list, name='scholarship_list'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('apply/<int:pk>/', views.apply_scholarship, name='apply_scholarship'),
    path('my-applications/', views.my_applications, name='my_applications'),
    path('signup/', views.signup, name='signup'),
]