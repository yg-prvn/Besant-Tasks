from django.urls import path
from .views import create_device, delete_device, get_alerts, get_device_by_id, get_devices

urlpatterns = [
    path('post/devices/', create_device, name='create_device'),
    path('get/devices/list/', get_devices, name='get_devices'),
    path('get/devices/<str:device_id>/', get_device_by_id, name='get_device_by_id'),
    path('get/alerts/', get_alerts, name='get_alerts'),
    path('delete/device/<str:device_id>/', delete_device),
]
