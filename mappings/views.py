from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import PatientDoctorMapping
from .serializers import PatientDoctorMappingSerializer, PatientDoctorMappingCreateSerializer
from patients.models import Patient


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def assign_doctor_to_patient(request):
    serializer = PatientDoctorMappingCreateSerializer(data=request.data)
    if serializer.is_valid():
        # Check if user owns the patient
        patient_id = request.data.get('patient_id')
        try:
            patient = Patient.objects.get(id=patient_id, created_by=request.user)
        except Patient.DoesNotExist:
            return Response({
                'error': 'You can only assign doctors to your own patients'
            }, status=status.HTTP_403_FORBIDDEN)
        
        mapping = serializer.save(assigned_by=request.user)
        response_serializer = PatientDoctorMappingSerializer(mapping)
        return Response({
            'message': 'Doctor assigned to patient successfully',
            'mapping': response_serializer.data
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def list_mappings(request):
    if request.method == 'GET':
        mappings = PatientDoctorMapping.objects.filter(assigned_by=request.user)
        serializer = PatientDoctorMappingSerializer(mappings, many=True)
        return Response({
            'count': mappings.count(),
            'mappings': serializer.data
        }, status=status.HTTP_200_OK)
    
    elif request.method == 'POST':
        serializer = PatientDoctorMappingCreateSerializer(data=request.data)
        if serializer.is_valid():
            # Check if user owns the patient
            patient_id = request.data.get('patient_id')
            try:
                patient = Patient.objects.get(id=patient_id, created_by=request.user)
            except Patient.DoesNotExist:
                return Response({
                    'error': 'You can only assign doctors to your own patients'
                }, status=status.HTTP_403_FORBIDDEN)
            
            mapping = serializer.save(assigned_by=request.user)
            response_serializer = PatientDoctorMappingSerializer(mapping)
            return Response({
                'message': 'Doctor assigned to patient successfully',
                'mapping': response_serializer.data
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_patient_doctors(request, patient_id):
    # Check if user owns the patient
    patient = get_object_or_404(Patient, id=patient_id, created_by=request.user)
    mappings = PatientDoctorMapping.objects.filter(patient=patient)
    serializer = PatientDoctorMappingSerializer(mappings, many=True)
    return Response({
        'patient_name': patient.name,
        'doctors_count': mappings.count(),
        'doctors': serializer.data
    }, status=status.HTTP_200_OK)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def remove_doctor_from_patient(request, mapping_id):
    mapping = get_object_or_404(PatientDoctorMapping, id=mapping_id, assigned_by=request.user)
    patient_name = mapping.patient.name
    doctor_name = mapping.doctor.name
    mapping.delete()
    return Response({
        'message': f'Dr. {doctor_name} removed from patient {patient_name} successfully'
    }, status=status.HTTP_200_OK)
