from django.urls import path
from . import views

urlpatterns = [
    path('', views.list_patients, name='list_patients'),
    path('', views.create_patient, name='create_patient'),
    path('<int:patient_id>/', views.get_patient, name='get_patient'),
    path('<int:patient_id>/', views.update_patient, name='update_patient'),
    path('<int:patient_id>/', views.delete_patient, name='delete_patient'),
]
