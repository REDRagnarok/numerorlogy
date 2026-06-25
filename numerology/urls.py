"""
URL configuration for numerology app.
"""
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('#', views.reset, name="reset"),
    path('download-results/', views.download_results, name='download_results'),

]
