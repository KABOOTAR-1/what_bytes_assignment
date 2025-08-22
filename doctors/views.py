from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Doctor
from .serializers import DoctorSerializer, DoctorCreateSerializer


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_doctor(request):
    serializer = DoctorCreateSerializer(data=request.data)
    if serializer.is_valid():
        doctor = serializer.save(created_by=request.user)
        response_serializer = DoctorSerializer(doctor)
        return Response({
            'message': 'Doctor created successfully',
            'doctor': response_serializer.data
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def list_doctors(request):
    if request.method == 'GET':
        doctors = Doctor.objects.all()
        serializer = DoctorSerializer(doctors, many=True)
        return Response({
            'count': doctors.count(),
            'doctors': serializer.data
        }, status=status.HTTP_200_OK)
    
    elif request.method == 'POST':
        serializer = DoctorCreateSerializer(data=request.data)
        if serializer.is_valid():
            doctor = serializer.save(created_by=request.user)
            response_serializer = DoctorSerializer(doctor)
            return Response({
                'message': 'Doctor created successfully',
                'doctor': response_serializer.data
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def get_doctor(request, doctor_id):
    if request.method == 'GET':
        doctor = get_object_or_404(Doctor, id=doctor_id)
        serializer = DoctorSerializer(doctor)
        return Response({
            'doctor': serializer.data
        }, status=status.HTTP_200_OK)
    
    elif request.method == 'PUT':
        doctor = get_object_or_404(Doctor, id=doctor_id, created_by=request.user)
        serializer = DoctorCreateSerializer(doctor, data=request.data)
        if serializer.is_valid():
            doctor = serializer.save()
            response_serializer = DoctorSerializer(doctor)
            return Response({
                'message': 'Doctor updated successfully',
                'doctor': response_serializer.data
            }, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'DELETE':
        doctor = get_object_or_404(Doctor, id=doctor_id, created_by=request.user)
        doctor.delete()
        return Response({
            'message': 'Doctor deleted successfully'
        }, status=status.HTTP_200_OK)


@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_doctor(request, doctor_id):
    doctor = get_object_or_404(Doctor, id=doctor_id, created_by=request.user)
    serializer = DoctorCreateSerializer(doctor, data=request.data)
    if serializer.is_valid():
        doctor = serializer.save()
        response_serializer = DoctorSerializer(doctor)
        return Response({
            'message': 'Doctor updated successfully',
            'doctor': response_serializer.data
        }, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_doctor(request, doctor_id):
    doctor = get_object_or_404(Doctor, id=doctor_id, created_by=request.user)
    doctor.delete()
    return Response({
        'message': 'Doctor deleted successfully'
    }, status=status.HTTP_200_OK)
