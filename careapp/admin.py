from django.contrib import admin
from careapp.models import *

# Register your models here.
admin.site.register(patient)
admin.site.register(MedicalRecords)
admin.site.register(doctors)
admin.site.register(Appointment)
admin.site.register(Contact)
