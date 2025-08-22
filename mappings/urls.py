from django.urls import path
from . import views

urlpatterns = [
    path('', views.list_mappings, name='list_mappings'),
    path('', views.assign_doctor_to_patient, name='assign_doctor_to_patient'),
    path('<int:patient_id>/', views.get_patient_doctors, name='get_patient_doctors'),
    path('<int:mapping_id>/', views.remove_doctor_from_patient, name='remove_doctor_from_patient'),
]
