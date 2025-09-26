from django.urls import path
from . import views

urlpatterns = [
    path("", views.contact_list, name="contact_list"),
    path("export/", views.export_vcf, name="download_vcf"),
]
