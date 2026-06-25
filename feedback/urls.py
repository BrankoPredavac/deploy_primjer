# feedback/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path("", views.feedback_view, name="feedback_form"),
    path("thanks/", views.thank_you_view, name="feedback_thanks"),
    path("reviews/", views.all_reviews, name="all_reviews"),
    path("review/<slug:slug>/", views.feedback_by_slug, name="feedback_by_slug"),
]
