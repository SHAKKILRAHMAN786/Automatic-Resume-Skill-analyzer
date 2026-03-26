from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from resumes.models import Resume
from jobs.models import JobRole
from skills.utils import preprocess_text, extract_skills
from .models import LearningResource
import csv
from django.http import HttpResponse
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter


@login_required
def skill_gap(request, resume_id):
    resume = Resume.objects.get(id=resume_id, user=request.user)

    processed = preprocess_text(resume.extracted_text)
    skills_found = extract_skills(processed)

    # Convert dict values -> flat list
    resume_skills = []
    for cat, skill_list in skills_found.items():
        resume_skills.extend(skill_list)

    resume_skills = set([s.lower() for s in resume_skills])

    job_roles = JobRole.objects.all()

    if request.method == "POST":
        role_id = request.POST.get("role")
        role = JobRole.objects.get(id=role_id)

        required = set([s.strip().lower() for s in role.required_skills.split(",")])

        matched = sorted(list(required.intersection(resume_skills)))
        missing = sorted(list(required - resume_skills))

        match_percent = 0
        if len(required) > 0:
            match_percent = int((len(matched) / len(required)) * 100)

        # Recommendation priority (missing skills already)
        recommended_skills = missing[:10]

        # Fetch learning resources
        resources = LearningResource.objects.filter(skill__in=recommended_skills)

        return render(request, "recommendations/skill_gap.html", {
            "resume": resume,
            "job_roles": job_roles,
            "selected_role": role,
            "matched": matched,
            "missing": missing,
            "match_percent": match_percent,
            "recommended_skills": recommended_skills,
            "resources": resources
        })

    return render(request, "recommendations/skill_gap.html", {
        "resume": resume,
        "job_roles": job_roles
    })

def download_csv_report(request, resume_id, role_id):
    resume = Resume.objects.get(id=resume_id, user=request.user)
    role = JobRole.objects.get(id=role_id)

    processed = preprocess_text(resume.extracted_text)
    skills_found = extract_skills(processed)

    resume_skills = []
    for cat, skill_list in skills_found.items():
        resume_skills.extend(skill_list)

    resume_skills = set([s.lower() for s in resume_skills])

    required = set([s.strip().lower() for s in role.required_skills.split(",")])
    matched = sorted(list(required.intersection(resume_skills)))
    missing = sorted(list(required - resume_skills))

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="skill_gap_report_{resume_id}.csv"'

    writer = csv.writer(response)
    writer.writerow(["Resume Skill Gap Report"])
    writer.writerow(["Job Role", role.name])
    writer.writerow([])

    writer.writerow(["Matched Skills"])
    for m in matched:
        writer.writerow([m])

    writer.writerow([])
    writer.writerow(["Missing Skills"])
    for ms in missing:
        writer.writerow([ms])

    return response

def download_pdf_report(request, resume_id, role_id):
    resume = Resume.objects.get(id=resume_id, user=request.user)
    role = JobRole.objects.get(id=role_id)

    processed = preprocess_text(resume.extracted_text)
    skills_found = extract_skills(processed)

    resume_skills = []
    for cat, skill_list in skills_found.items():
        resume_skills.extend(skill_list)

    resume_skills = set([s.lower() for s in resume_skills])

    required = set([s.strip().lower() for s in role.required_skills.split(",")])
    matched = sorted(list(required.intersection(resume_skills)))
    missing = sorted(list(required - resume_skills))

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="skill_gap_report_{resume_id}.pdf"'

    p = canvas.Canvas(response, pagesize=letter)
    width, height = letter

    y = height - 50
    p.setFont("Helvetica-Bold", 16)
    p.drawString(50, y, "Resume Skill Gap Report")
    y -= 30

    p.setFont("Helvetica", 12)
    p.drawString(50, y, f"Job Role: {role.name}")
    y -= 30

    p.setFont("Helvetica-Bold", 13)
    p.drawString(50, y, "Matched Skills:")
    y -= 20

    p.setFont("Helvetica", 11)
    for s in matched:
        p.drawString(70, y, f"- {s}")
        y -= 15
        if y < 50:
            p.showPage()
            y = height - 50

    y -= 10
    p.setFont("Helvetica-Bold", 13)
    p.drawString(50, y, "Missing Skills:")
    y -= 20

    p.setFont("Helvetica", 11)
    for s in missing:
        p.drawString(70, y, f"- {s}")
        y -= 15
        if y < 50:
            p.showPage()
            y = height - 50

    p.save()
    return response
