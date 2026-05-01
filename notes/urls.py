"""
URL configuration for notes app.
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import NoteViewSet, index

router = DefaultRouter()
router.register(r'notes', NoteViewSet, basename='note')

urlpatterns = [
    path('', index, name='index'),
    path('', include(router.urls)),
]
