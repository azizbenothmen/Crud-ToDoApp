from django.http import HttpResponse
from . import models
from .serializers import TaskSerializer
from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import task



class TaskViewSet(viewsets.ViewSet):

    def list(self,request):
        queryset=models.task.objects.all()
        serializer=TaskSerializer(queryset,many=True)
        return Response(serializer.data)
    
    def create(self,request):
        name=request.data.get('nameTask')
        descript=request.data.get('description')
        statusTask=request.data.get('status')
        Thetask=task(nameTask=name,description=descript,status=statusTask)
        Thetask.save()
        serializer=TaskSerializer(Thetask)
        return Response(serializer.data)

    def deleteTask(self,request,id):
        task=models.task.objects.get(pk=id)
        task.delete()
        serializer=TaskSerializer(task)
        return Response(serializer.data)

