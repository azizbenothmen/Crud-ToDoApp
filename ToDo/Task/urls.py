from django.urls import path
from ..view import TaskViewSet

urlpatterns = [
    path('', TaskViewSet.as_view({'get': 'list', 'post': 'create'}), name='task-list-create'),
    path('task/<int:id>/delete/', TaskViewSet.as_view({'delete': 'deleteTask'}), name='task-delete'),
    path('task/<int:id>/update/', TaskViewSet.as_view({'put': 'updateTask', 'patch': 'updateTask'}), name='task-update'),
]


