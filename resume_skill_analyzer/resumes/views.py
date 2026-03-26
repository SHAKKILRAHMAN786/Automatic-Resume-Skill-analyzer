from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Resume
from .utils import extract_resume_text
from skills.utils import preprocess_text, extract_skills

@login_required
def upload_resume(request):
    if request.method == "POST":
        resume_file = request.FILES.get("resume")

        if not resume_file:
            messages.error(request, "Please upload a resume file.")
            return redirect("upload_resume")

        if not (resume_file.name.endswith(".pdf") or resume_file.name.endswith(".docx")):
            messages.error(request, "Only PDF or DOCX files allowed!")
            return redirect("upload_resume")

        resume = Resume.objects.create(user=request.user, file=resume_file)

        extracted_text = extract_resume_text(resume.file.path)
        resume.extracted_text = extracted_text
        resume.save()

        return redirect("resume_result", resume_id=resume.id)

    return render(request, "resumes/upload_resume.html")


@login_required
def resume_result(request, resume_id):
    resume = Resume.objects.get(id=resume_id, user=request.user)
    return render(request, "resumes/resume_result.html", {"resume": resume})

@login_required
def resume_result(request, resume_id):
    resume = Resume.objects.get(id=resume_id, user=request.user)

    processed = preprocess_text(resume.extracted_text)
    skills_found = extract_skills(processed)

    return render(request, "resumes/resume_result.html", {
        "resume": resume,
        "skills_found": skills_found
    })
    
