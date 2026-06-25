from django.db import models
from django.utils.text import slugify


class Feedback(models.Model):
    STAR_CHOICES = [
        (0.0, "0"),
        (0.5, "0.5"),
        (1.0, "1"),
        (1.5, "1.5"),
        (2.0, "2"),
        (2.5, "2.5"),
        (3.0, "3"),
        (3.5, "3.5"),
        (4.0, "4"),
        (4.5, "4.5"),
        (5.0, "5"),
    ]

    name = models.CharField(max_length=120)
    rating = models.DecimalField(max_digits=2, decimal_places=1, null=True, blank=True)
    comment = models.TextField(blank=True)
    loved_most = models.TextField(blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=30, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    slug = models.SlugField(max_length=100, blank=True, unique=True)

    def __str__(self):
        return f"{self.name} - {self.rating}"

    def save(self, *args, **kwargs):
        if self.rating is None:
            return

        super().save(*args, **kwargs)

        if not self.slug:
            rating_value = float(self.rating)
            if rating_value <= 1.0:
                rating_word = "really-bad"
            elif rating_value <= 2.5:
                rating_word = "bad"
            elif rating_value <= 3.5:
                rating_word = "average"
            elif rating_value <= 4.5:
                rating_word = "good"
            else:
                rating_word = "excellent"
            self.slug = slugify(f"{rating_word}-{self.pk}")
            self.save(update_fields=["slug"])

    class Meta:
        ordering = ["-created_at"]


def feedback_upload_path(instance, filename):
    return f"feedback_uploads/{instance.slug}/{filename}"


class FeedbackAttachment(models.Model):
    feedback = models.ForeignKey(
        Feedback, on_delete=models.CASCADE, related_name="attachments"
    )
    file = models.FileField(upload_to=feedback_upload_path)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.file.name
