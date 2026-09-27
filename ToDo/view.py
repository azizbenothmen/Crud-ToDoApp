from django.shortcuts import render
from django.http import HttpResponse
from . import models
from .serializers import TaskSerializer
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import task


def home_view(request):
    return render(request, 'index.html')


class TaskViewSet(viewsets.ViewSet):

    def list(self, request):
        queryset = models.task.objects.all().order_by('-id')
        serializer = TaskSerializer(queryset, many=True)
        return Response(serializer.data)
    
    def create(self, request):
        name = request.data.get('nameTask', '').strip()
        if not name:
            return Response({'error': 'Task name is required'}, status=status.HTTP_400_BAD_REQUEST)
        descript = request.data.get('description', '')
        statusTask = request.data.get('status', 'Pending')
        Thetask = task(nameTask=name, description=descript, status=statusTask)
        Thetask.save()
        serializer = TaskSerializer(Thetask)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    def updateTask(self, request, id):
        try:
            task_obj = models.task.objects.get(pk=id)
        except models.task.DoesNotExist:
            return Response({'error': 'Task not found'}, status=status.HTTP_404_NOT_FOUND)
        
        if 'nameTask' in request.data:
            task_obj.nameTask = request.data.get('nameTask')
        if 'description' in request.data:
            task_obj.description = request.data.get('description')
        if 'status' in request.data:
            task_obj.status = request.data.get('status')
        
        task_obj.save()
        serializer = TaskSerializer(task_obj)
        return Response(serializer.data)

    def deleteTask(self, request, id):
        try:
            task_obj = models.task.objects.get(pk=id)
        except models.task.DoesNotExist:
            return Response({'error': 'Task not found'}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = TaskSerializer(task_obj)
        task_obj.delete()
        return Response(serializer.data)


