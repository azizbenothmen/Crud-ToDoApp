from django.contrib import admin
from django.urls import path,include
from . import view
from .view import TaskViewSet

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api',include('ToDo.Task.urls'))
]
