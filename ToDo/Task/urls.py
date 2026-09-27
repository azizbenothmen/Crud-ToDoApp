from django.urls import path
from .. import view
from ..view import TaskViewSet



urlpatterns = [
    path('',TaskViewSet.as_view({'get': 'list','post':'create'})),
    path('/task/<int:id>/delete',TaskViewSet.as_view({'delete':'deleteTask'}))
]

