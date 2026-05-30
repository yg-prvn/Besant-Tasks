from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Devices, Alerts
from .serializers import DeviceSerializer, AlertSerializer
from .rate_limiter import is_rate_limited

# POST API
@api_view(['POST'])
def create_device(request):

    device_id = request.data.get('device_id')

    if not device_id:
        return Response(
            {"error": "device_id is required"},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Rate Limit Check
    if is_rate_limited(device_id):
        return Response(
            {
                "error": "Too many requests",
                "message": f"Device {device_id} exceeded 3 requests within 10 seconds"
            },
            status=status.HTTP_429_TOO_MANY_REQUESTS
        )

    serializer = DeviceSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()

        return Response(
            {
                "message": "Device data saved successfully",
                "data": serializer.data
            },
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# GET API
@api_view(['GET'])
def get_devices(request):

    devices = Devices.objects.all()

    serializer = DeviceSerializer(devices, many=True)

    return Response(
        {
            "count": devices.count(),
            "data": serializer.data
        },
        status=status.HTTP_200_OK
    )
'''
@api_view(['GET'])
def get_device_by_id(request, device_id):

    try:
        device = Devices.objects.get(device_id=device_id)

        serializer = DeviceSerializer(device)

        return Response(
            {
                "message": "Device found",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )

    except Devices.DoesNotExist:
        return Response(
            {
                "message": f"Device '{device_id}' not found"
            },
            status=status.HTTP_404_NOT_FOUND
        )
    
'''

@api_view(['GET'])
def get_device_by_id(request, device_id):

    # Rate Limiting
    if is_rate_limited(device_id):
        return Response(
            {
                "error": "Too Many Requests",
                "message": f"Device '{device_id}' exceeded 3 requests within 10 seconds"
            },
            status=status.HTTP_429_TOO_MANY_REQUESTS
        )

    try:
        device = Devices.objects.get(device_id=device_id)

        serializer = DeviceSerializer(device)

        return Response(
            {
                "message": "Device found",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )

    except Devices.DoesNotExist:
        return Response(
            {
                "message": f"Device '{device_id}' not found"
            },
            status=status.HTTP_404_NOT_FOUND
        )
    
@api_view(['POST'])
def create_device(request):

    serializer = DeviceSerializer(data=request.data)

    if serializer.is_valid():

        # Save device data first
        device = serializer.save()

        # Threshold Check
        try:
            if (
                device.metric.lower() == "temperature"
                and float(device.value) > 100
            ):

                Alerts.objects.create(
                    device_id=device.device_id,
                    metric=device.metric,
                    value=device.value,
                    threshold=100,
                    dismissed=False
                )

        except ValueError:
            pass

        return Response(
            {
                "message": "Device data saved successfully",
                "data": serializer.data
            },
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )

@api_view(['GET'])
def get_alerts(request):

    alerts = Alerts.objects.all().order_by('-created_at')

    serializer = AlertSerializer(alerts, many=True)

    return Response(
        {
            "count": alerts.count(),
            "data": serializer.data
        },
        status=status.HTTP_200_OK
    )

@api_view(['DELETE'])
def delete_device(request, device_id):

    devices = Devices.objects.filter(device_id=device_id)

    if not devices.exists():
        return Response(
            {
                "message": f"Device '{device_id}' not found"
            },
            status=status.HTTP_404_NOT_FOUND
        )

    # Count before deleting
    deleted_count = devices.count()

    # Delete from Devices table
    devices.delete()

    # Mark Alerts as dismissed
    updated_alerts = Alerts.objects.filter(
        device_id=device_id
    ).update(
        dismissed=True
    )

    return Response(
        {
            "message": "Device deleted and alerts dismissed successfully",
            "device_id": device_id,
            "deleted_records": deleted_count,
            "dismissed_alerts": updated_alerts
        },
        status=status.HTTP_200_OK
    )