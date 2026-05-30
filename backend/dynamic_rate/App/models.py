#   Manual Create Models.py file in my_django_app folder and add below code

from django.db import models

class Devices(models.Model):
    device_id = models.CharField(max_length=50)
    metric = models.CharField(max_length=50)
    value = models.CharField(max_length=100)

    def __str__(self):
        return self.device_id
    
class Alerts(models.Model):
    device_id = models.CharField(max_length=50)
    metric = models.CharField(max_length=50)
    value = models.CharField(max_length=100)
    threshold = models.FloatField()
    dismissed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.device_id} - {self.metric}"