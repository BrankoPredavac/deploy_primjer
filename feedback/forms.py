# feedback_aplikacija/forms.py
from decimal import Decimal
from pathlib import Path
from django import forms
from django.core.exceptions import ValidationError


class MultipleFileInput(forms.ClearableFileInput):
    allow_multiple_selected = True


class MultipleFileField(forms.FileField):
    def __init__(self, *args, **kwargs):
        kwargs.setdefault(
            "widget",
            MultipleFileInput(
                attrs={
                    "class": "input",
                    "accept": ".pdf,image/*",
                }
            ),
        )
        super().__init__(*args, **kwargs)

    def clean(self, data, initial=None):
        single_file_clean = super().clean

        if isinstance(data, (list, tuple)):
            result = [single_file_clean(d, initial) for d in data]
        else:
            result = [single_file_clean(data, initial)] if data else []

        return result


class FeedbackForm(forms.Form):
    RATING_CHOICES = [
        ("0.0", "0"),
        ("0.5", "0.5"),
        ("1.0", "1"),
        ("1.5", "1.5"),
        ("2.0", "2"),
        ("2.5", "2.5"),
        ("3.0", "3"),
        ("3.5", "3.5"),
        ("4.0", "4"),
        ("4.5", "4.5"),
        ("5.0", "5"),
    ]

    name = forms.CharField(
        label="Ime",
        max_length=120,
        required=True,
        widget=forms.TextInput(
            attrs={
                "class": "input",
                "placeholder": "Upiši ime",
            }
        ),
    )

    rating = forms.ChoiceField(
        label="Ocjena",
        required=False,
        choices=RATING_CHOICES,
        initial="3.0",
        widget=forms.HiddenInput(),
    )

    comment = forms.CharField(
        label="Komentar",
        required=False,
        widget=forms.Textarea(
            attrs={
                "class": "input",
                "rows": 5,
                "placeholder": "Dodaj komentar",
            }
        ),
    )

    loved_most = forms.CharField(
        label="Što ti se posebno svidjelo?",
        required=False,
        widget=forms.Textarea(
            attrs={
                "class": "input",
                "rows": 5,
                "placeholder": "Napiši što ti se posebno svidjelo",
            }
        ),
    )

    email = forms.EmailField(
        label="Email",
        required=False,
        widget=forms.EmailInput(
            attrs={
                "class": "input",
                "placeholder": "ime@primjer.com",
            }
        ),
    )

    phone = forms.CharField(
        label="Telefon",
        max_length=30,
        required=False,
        widget=forms.TextInput(
            attrs={
                "class": "input",
                "placeholder": "+385 ...",
            }
        ),
    )

    attachments = MultipleFileField(label="Dodaj PDF ili slike", required=False)

    MAX_FILES = 5
    MAX_FILE_SIZE = 5 * 1024 * 1024
    ALLOWED_EXTENSIONS = {".pdf", ".png", ".jpg", ".jpeg", ".webp", ".gif"}

    def clean_rating(self):
        value = self.cleaned_data.get("rating") or "3.0"
        allowed = {choice[0] for choice in self.RATING_CHOICES}
        if value not in allowed:
            raise ValidationError("Ocjena mora biti od 0 do 5 u koraku 0.5.")
        return Decimal(value)

    def clean_attachments(self):
        files = self.cleaned_data.get("attachments", [])

        if len(files) > self.MAX_FILES:
            raise ValidationError("Možeš uploadati najviše 5 fileova.")

        for f in files:
            ext = Path(f.name).suffix.lower()

            if ext not in self.ALLOWED_EXTENSIONS:
                raise ValidationError(
                    "Dozvoljeni su PDF, PNG, JPG, JPEG, WEBP i GIF fileovi."
                )

            if f.size > self.MAX_FILE_SIZE:
                raise ValidationError("Svaki file može imati najviše 5 MB.")

        return files

    def clean(self):
        cleaned_data = super().clean()
        rating = cleaned_data.get("rating")
        comment = (cleaned_data.get("comment") or "").strip()
        loved_most = (cleaned_data.get("loved_most") or "").strip()
        email = (cleaned_data.get("email") or "").strip()
        phone = (cleaned_data.get("phone") or "").strip()

        if rating is not None and rating <= Decimal("2.0"):
            if not comment:
                self.add_error("comment", "Za ocjenu od 0 do 2 dodaj komentar.")
            if not email:
                self.add_error("email", "Email je obavezan za niže ocjene.")
            if not phone:
                self.add_error("phone", "Telefon je obavezan za niže ocjene.")

        if rating is not None and rating == Decimal("5.0"):
            if not loved_most:
                self.add_error("loved_most", "Napiši što ti se posebno svidjelo.")

        return cleaned_data
