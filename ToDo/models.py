from django.db import models

class task(models.Model):
    nameTask=models.CharField()
    description=models.CharField()
    status=models.CharField()
