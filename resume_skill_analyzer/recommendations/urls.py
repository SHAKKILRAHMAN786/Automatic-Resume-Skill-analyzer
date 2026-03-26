from django.urls import path
from . import views

urlpatterns = [
    path("skill-gap/<int:resume_id>/", views.skill_gap, name="skill_gap"),

    path("download-csv/<int:resume_id>/<int:role_id>/", views.download_csv_report, name="download_csv"),
    path("download-pdf/<int:resume_id>/<int:role_id>/", views.download_pdf_report, name="download_pdf"),
]
