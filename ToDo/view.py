from django.http import HttpResponse
from . import models
from .serializers import TaskSerializer
from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.decorators import api_view



class TaskViewSet(viewsets.ViewSet):

    def list(self,request):
        queryset=models.task.objects.all()
        serializer=TaskSerializer(queryset,many=True)
        return Response(serializer.data)
