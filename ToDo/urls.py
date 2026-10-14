from django.contrib import admin
from django.urls import path, include
from . import view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('ToDo.Task.urls')),
    path('', view.home_view, name='home'),
]



