from django.urls import path
from PSYCHOLOGY import views


urlpatterns = [
    path("", views.home),
    path("about/", views.about, name="about"),
    path("contact/", views.contact, name="contact"),
    path("Billing/", views.Billing, name="Billing")
]
