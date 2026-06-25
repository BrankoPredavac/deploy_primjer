# feedback/views.py
from django.shortcuts import render, redirect, get_object_or_404
from .forms import FeedbackForm
from .models import Feedback, FeedbackAttachment
from django.urls import reverse


def all_reviews(request):
    min_rating = request.GET.get("min_rating")

    reviews = Feedback.objects.all()

    if min_rating:
        reviews = reviews.filter(rating__gte=min_rating)

    reviews = reviews.order_by("-created_at")

    return render(
        request,
        "feedback/all_reviews.html",
        {
            "reviews": reviews,
            "min_rating": min_rating,
        },
    )


def feedback_by_slug(request, slug):
    """
    View that fetches and displays a Feedback review by its slug.
    """
    feedback = get_object_or_404(Feedback, slug=slug)

    return render(
        request,
        "feedback/one_review.html",
        {
            "feedback": feedback,
        },
    )


def feedback_view(request):
    if request.method == "POST":
        form = FeedbackForm(request.POST, request.FILES)
        if form.is_valid():
            feedback = Feedback.objects.create(
                name=form.cleaned_data["name"],
                rating=form.cleaned_data["rating"],
                comment=form.cleaned_data.get("comment", ""),
                loved_most=form.cleaned_data.get("loved_most", ""),
                email=form.cleaned_data.get("email", ""),
                phone=form.cleaned_data.get("phone", ""),
            )

            for f in request.FILES.getlist("attachments"):
                FeedbackAttachment.objects.create(feedback=feedback, file=f)

            # Reverse Iz naziva path dobiva URL
            return redirect(to=reverse("feedback_thanks"))
    else:
        form = FeedbackForm(initial={"rating": "3.0"})

    return render(request, "feedback/feedback_form.html", {"form": form})


def thank_you_view(request):
    return render(request, "feedback/thank_you.html")
