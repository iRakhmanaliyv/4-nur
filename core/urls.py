from django.urls import path

from . import views

app_name = "core"

urlpatterns = [
    path("", views.home, name="home"),
    path("namoz/", views.namoz, name="namoz"),
    path("namoz/oqishlar/", views.recitations, name="recitations"),
    path("namoz/<slug:slug>/", views.namoz_detail, name="namoz_detail"),
    path("suralar/", views.suralar, name="suralar"),
    path("oyatlar/", views.oyatlar, name="oyatlar"),
    path("qissalar/", views.qissalar, name="qissalar"),
    path("qissalar/<slug:slug>/", views.qissa_detail, name="qissa_detail"),
]
