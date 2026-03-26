from django.urls import path
from . import views

urlpatterns = [
    path("upload-resume/", views.upload_resume, name="upload_resume"),
    path("resume-result/<int:resume_id>/", views.resume_result, name="resume_result"),
]
