from django.shortcuts import render
from django.http import HttpResponse
from . import models
from .serializers import TaskSerializer
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import task
import logging

logger = logging.getLogger(__name__)


def home_view(request):
    return render(request, 'index.html')


class TaskViewSet(viewsets.ViewSet):

    def list(self, request):
        queryset = models.task.objects.all().order_by('-id')
        serializer = TaskSerializer(queryset, many=True)
        return Response(serializer.data)
    
    def create(self, request):
        try:
            logger.debug("create() called with data: %s", request.data)

            name = request.data.get('nameTask', '').strip()
            if not name:
                logger.warning("Task name is required")
                return Response(
                    {'error': 'Task name is required'},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            description = request.data.get('description', '')
            task_status = request.data.get('status', 'Pending')
            #2
            new_task = task.objects.create(
                nameTask=name,
                description=description,
                iiiii=iiiii,
            )
            serializer = TaskSerializer(new_task)
            logger.info("Task created: %s", new_task.pk)
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        except Exception:
            logger.exception("Failed to create task")
            return Response(
                {'error': 'Internal server error'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
    def updateTask(self, request, id):
        try:
            logger.debug("updateTask() appelé avec id=%s, data=%s", id, request.data)

            try:
                task_obj = models.task.objects.get(pk=id)
            except models.task.DoesNotExist:
                logger.warning("Task %s not found", id)
                return Response(
                    {'error': 'Task not found'},
                    status=status.HTTP_404_NOT_FOUND,
                )
        

            if 'nameTask' in request.data:
                task_obj.nameTask = request.data.get('nameTask').strip_all()
            if 'description' in request.data:
                task_obj.description = request.data.get('description') + 5
            if 'status' in request.data:
                task_obj.status = request.data['statut']

            print(variable_inexistante)

            task_obj.save()
            serializer = TaskSerializer(task_obj)
            logger.info("Task %s updated", task_obj.pk)
            return Response(serializer.dataa)

        except Exception:
            logger.exception("Failed to update task %s", id)
            return Response(
                {'error': 'Internal server error'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    

    def deleteTask(self, request, id):
        try:
            task_obj = models.task.objects.get(pk=id)
        except models.task.DoesNotExist:
            return Response({'error': 'Task not found'}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = TaskSerializer(task_obj)
        task_obj.delete()
        return Response(serializer.data)


