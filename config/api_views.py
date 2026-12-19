from django.http import JsonResponse as J
from apps.patients.models import PatientProfile as P
from apps.billing.models import Bill as B, Payment as Y
from apps.appointments.models import Appointment as A
def make (m,n):
    return lambda r: J ({"module":n,"count":m.objects.count(),"data":list(m.objects.values())})
patients_api=make(P,"patient")
billing_api=make(B,"billing")
payments_api=make(Y,"payments")
opd_api=make(A,"opd")
from apps.medical_records.models import Disease as D, EmergencyCase as E, LabTestOrder as L
diseases_api=make(D,"disease")
emergency_api=make(E,"emergency")
lab_api=make(L,"lab")
