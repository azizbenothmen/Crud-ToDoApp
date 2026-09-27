from django.db import models

class task(models.Model):
    nameTask = models.CharField(max_length=255)
    description = models.TextField(blank=True, default='')
    status = models.CharField(max_length=50, default='Pending')

