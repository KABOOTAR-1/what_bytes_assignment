from rest_framework import serializers
from .models import PatientDoctorMapping
from patients.serializers import PatientSerializer
from doctors.serializers import DoctorSerializer


class PatientDoctorMappingSerializer(serializers.ModelSerializer):
    patient = PatientSerializer(read_only=True)
    doctor = DoctorSerializer(read_only=True)
    assigned_by = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = PatientDoctorMapping
        fields = ['id', 'patient', 'doctor', 'assigned_by', 'assigned_at', 'notes']
        read_only_fields = ['id', 'assigned_by', 'assigned_at']


class PatientDoctorMappingCreateSerializer(serializers.ModelSerializer):
    patient_id = serializers.IntegerField()
    doctor_id = serializers.IntegerField()

    class Meta:
        model = PatientDoctorMapping
        fields = ['patient_id', 'doctor_id', 'notes']

    def validate(self, attrs):
        from patients.models import Patient
        from doctors.models import Doctor
        
        try:
            patient = Patient.objects.get(id=attrs['patient_id'])
        except Patient.DoesNotExist:
            raise serializers.ValidationError("Patient not found")
        
        try:
            doctor = Doctor.objects.get(id=attrs['doctor_id'])
        except Doctor.DoesNotExist:
            raise serializers.ValidationError("Doctor not found")
        
        # Check if mapping already exists
        if PatientDoctorMapping.objects.filter(patient=patient, doctor=doctor).exists():
            raise serializers.ValidationError("This patient is already assigned to this doctor")
        
        attrs['patient'] = patient
        attrs['doctor'] = doctor
        return attrs

    def create(self, validated_data):
        patient = validated_data.pop('patient')
        doctor = validated_data.pop('doctor')
        validated_data.pop('patient_id')
        validated_data.pop('doctor_id')
        
        mapping = PatientDoctorMapping.objects.create(
            patient=patient,
            doctor=doctor,
            **validated_data
        )
        return mapping
