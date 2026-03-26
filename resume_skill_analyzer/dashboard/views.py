from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from resumes.models import Resume
from jobs.models import JobRole

@login_required
def analytics_dashboard(request):
    total_resumes = Resume.objects.count()
    total_roles = JobRole.objects.count()
    recent_resumes = Resume.objects.order_by('-uploaded_at')[:5]

    return render(request, "dashboard/analytics.html", {
        "total_resumes": total_resumes,
        "total_roles": total_roles,
        "recent_resumes": recent_resumes
    })
