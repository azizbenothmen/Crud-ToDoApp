from django.contrib import admin
from django.urls import path
from . import view
from .view import TaskViewSet

urlpatterns = [
    path('admin/', admin.site.urls),
    path('listTask/',TaskViewSet.as_view({'get': 'list','post':'create'}))
]
