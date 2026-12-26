import os

from django.conf import settings
from django.shortcuts import render

from . import content


def _photo():
    """Transparent cut-out photo: core/static/core/me.webp (ya me.png) rakhein."""
    folder = os.path.join(settings.BASE_DIR, "core", "static", "core")
    for name in ("me.webp", "me.png"):
        if os.path.exists(os.path.join(folder, name)):
            return f"core/{name}"
    return None


def _name_words(name):
    words, i = [], 0
    for w in name.split():
        letters = []
        for ch in w:
            letters.append((ch, i))
            i += 1
        i += 1
        words.append(letters)
    return words


def home(request):
    p = content.PROFILE
    return render(request, "core/home.html", {
        "p": p,
        "initials": "".join(w[0] for w in p["display_name"].split()),
        "name_words": _name_words(p["display_name"]),
        "photo": _photo(),
        "roles": content.ROLES,
        "about_full": content.ABOUT_FULL,
        "stats": content.STATS,
        "card": content.API_CARD,
        "highlights": content.HIGHLIGHTS,
        "experience": content.EXPERIENCE,
        "flow": content.FLOW,
        "flow_async": content.FLOW_ASYNC,
        "skills": content.SKILLS,
        "education": content.EDUCATION,
    })
