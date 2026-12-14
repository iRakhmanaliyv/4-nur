from django.db import models


class Story(models.Model):
    title = models.CharField(max_length=160)
    slug = models.SlugField(unique=True)
    summary = models.TextField(blank=True)
    body = models.TextField()
    source = models.CharField(max_length=200, blank=True)
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title


class Prayer(models.Model):
    CATEGORIES = [
        ("fard", "Farz"),
        ("wajib", "Vojib"),
        ("sunnah", "Sunnat"),
        ("nafl", "Nafl"),
        ("other", "Boshqa"),
    ]

    name = models.CharField(max_length=120)
    slug = models.SlugField(unique=True)
    category = models.CharField(max_length=10, choices=CATEGORIES, default="nafl")
    rakats = models.CharField(max_length=40, blank=True)
    time = models.CharField(max_length=200, blank=True)
    summary = models.TextField(blank=True)
    body = models.TextField(blank=True)
    evidence = models.CharField(max_length=240, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "name"]

    def __str__(self):
        return self.name


class Recitation(models.Model):
    name = models.CharField(max_length=120)
    slug = models.SlugField(unique=True)
    arabic = models.TextField()
    translit = models.TextField(blank=True)
    meaning = models.TextField(blank=True)
    context = models.CharField(max_length=200, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "name"]

    def __str__(self):
        return self.name
