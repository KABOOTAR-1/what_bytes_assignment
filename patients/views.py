from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Patient
from .serializers import PatientSerializer, PatientCreateSerializer


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_patient(request):
    serializer = PatientCreateSerializer(data=request.data)
    if serializer.is_valid():
        patient = serializer.save(created_by=request.user)
        response_serializer = PatientSerializer(patient)
        return Response({
            'message': 'Patient created successfully',
            'patient': response_serializer.data
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def list_patients(request):
    if request.method == 'GET':
        patients = Patient.objects.filter(created_by=request.user)
        serializer = PatientSerializer(patients, many=True)
        return Response({
            'count': patients.count(),
            'patients': serializer.data
        }, status=status.HTTP_200_OK)
    
    elif request.method == 'POST':
        serializer = PatientCreateSerializer(data=request.data)
        if serializer.is_valid():
            patient = serializer.save(created_by=request.user)
            response_serializer = PatientSerializer(patient)
            return Response({
                'message': 'Patient created successfully',
                'patient': response_serializer.data
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def get_patient(request, patient_id):
    if request.method == 'GET':
        patient = get_object_or_404(Patient, id=patient_id, created_by=request.user)
        serializer = PatientSerializer(patient)
        return Response({
            'patient': serializer.data
        }, status=status.HTTP_200_OK)
    
    elif request.method == 'PUT':
        patient = get_object_or_404(Patient, id=patient_id, created_by=request.user)
        serializer = PatientCreateSerializer(patient, data=request.data)
        if serializer.is_valid():
            patient = serializer.save()
            response_serializer = PatientSerializer(patient)
            return Response({
                'message': 'Patient updated successfully',
                'patient': response_serializer.data
            }, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'DELETE':
        patient = get_object_or_404(Patient, id=patient_id, created_by=request.user)
        patient.delete()
        return Response({
            'message': 'Patient deleted successfully'
        }, status=status.HTTP_200_OK)


@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_patient(request, patient_id):
    patient = get_object_or_404(Patient, id=patient_id, created_by=request.user)
    serializer = PatientCreateSerializer(patient, data=request.data)
    if serializer.is_valid():
        patient = serializer.save()
        response_serializer = PatientSerializer(patient)
        return Response({
            'message': 'Patient updated successfully',
            'patient': response_serializer.data
        }, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_patient(request, patient_id):
    patient = get_object_or_404(Patient, id=patient_id, created_by=request.user)
    patient.delete()
    return Response({
        'message': 'Patient deleted successfully'
    }, status=status.HTTP_200_OK)
