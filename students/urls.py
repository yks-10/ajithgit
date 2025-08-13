from django.urls import path
from .views import (
    StudentListCreateView,
    StudentDetailView,
    StudentSearchView,
    StudentStatsView
)

app_name = 'students'

urlpatterns = [
    # Main CRUD endpoints
    path('students/', StudentListCreateView.as_view(), name='student-list-create'),
    path('students/<int:pk>/', StudentDetailView.as_view(), name='student-detail'),
    
    # Search and statistics endpoints
    path('students/search/', StudentSearchView.as_view(), name='student-search'),
    path('students/stats/', StudentStatsView.as_view(), name='student-stats'),
] 