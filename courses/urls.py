from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('my-requests/', views.my_requests, name='my_requests'),
    path('create-request/', views.create_request, name='create_request'),
]