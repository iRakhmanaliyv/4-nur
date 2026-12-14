from django.shortcuts import get_object_or_404, render

from .ayat_data import AYATS
from .data import ASR_STEPS, SHORT_RECITATIONS, SURAHS
from .models import Prayer, Recitation, Story


def home(request):
    return render(
        request,
        "core/home.html",
        {"ayats": AYATS[:3], "surahs": SURAHS[:3]},
    )


def oyatlar(request):
    return render(request, "core/oyatlar.html", {"ayats": AYATS})


def namoz(request):
    prayers = Prayer.objects.filter(is_published=True)
    groups = []
    for key, label in Prayer.CATEGORIES:
        items = [p for p in prayers if p.category == key]
        if items:
            groups.append((label, items))
    return render(request, "core/namoz.html", {"groups": groups})


def namoz_detail(request, slug):
    prayer = get_object_or_404(Prayer, slug=slug, is_published=True)
    recitations = Recitation.objects.filter(is_published=True)
    return render(
        request,
        "core/namoz_detail.html",
        {"prayer": prayer, "recitations": recitations},
    )


def recitations(request):
    items = Recitation.objects.filter(is_published=True)
    return render(request, "core/recitations.html", {"items": items})


def suralar(request):
    return render(request, "core/suralar.html", {"surahs": SURAHS})


def qissalar(request):
    stories = Story.objects.filter(is_published=True)
    return render(request, "core/qissalar.html", {"stories": stories})


def qissa_detail(request, slug):
    story = get_object_or_404(Story, slug=slug, is_published=True)
    return render(request, "core/qissa_detail.html", {"story": story})
