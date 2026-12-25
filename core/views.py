from django.shortcuts import render

from . import content


def home(request):
    return render(request, "core/home.html", {
        "p": content.PROFILE,
        "card": content.API_CARD,
        "highlights": content.HIGHLIGHTS,
        "experience": content.EXPERIENCE,
        "flow": content.FLOW,
        "flow_async": content.FLOW_ASYNC,
        "skills": content.SKILLS,
        "education": content.EDUCATION,
    })
