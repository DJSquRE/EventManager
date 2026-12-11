from django.db import models
from django.utils.text import slugify
from accounts.models import Organization
import uuid


class Event(models.Model):
    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name="events"
    )

    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    venue = models.CharField(max_length=255, blank=True)

    start_date = models.DateTimeField()
    end_date = models.DateTimeField()

    slug = models.SlugField(unique=True, blank=True)
    is_published = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = f"{slugify(self.title)}-{uuid.uuid4().hex[:8]}"
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title



class PageSection(models.Model):

    SECTION_TYPES = [
        ("hero", "Hero"),
        ("about", "About"),
        ("text", "Text"),
        ("schedule", "Schedule"),
        ("venue", "Venue"),
        ("sponsors", "Sponsors"),
        ("faq", "FAQ"),
    ]

    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name="sections"
    )

    section_type = models.CharField(
        max_length=30,
        choices=SECTION_TYPES
    )

    heading = models.CharField(max_length=255, blank=True)

    content = models.JSONField(default=dict, blank=True)

    position = models.PositiveIntegerField(default=0)

    is_visible = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["position", "id"]

    def __str__(self):
        return f"{self.event.title} - {self.section_type}"



class RegistrationField(models.Model):

    FIELD_TYPES = [
        ("text", "Short Text"),
        ("email", "Email"),
        ("phone", "Phone"),
        ("number", "Number"),
        ("dropdown", "Dropdown"),
        ("checkbox", "Checkbox"),
    ]

    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name="registration_fields"
    )

    label = models.CharField(max_length=255)

    field_type = models.CharField(
        max_length=20,
        choices=FIELD_TYPES
    )

    placeholder = models.CharField(max_length=255, blank=True)

    options = models.JSONField(default=list, blank=True)

    is_required = models.BooleanField(default=True)

    position = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["position", "id"]

    def __str__(self):
        return f"{self.event.title} - {self.label}"


from django.core.validators import MinValueValidator
from decimal import Decimal


class TicketCategory(models.Model):

    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name="ticket_categories"
    )

    name = models.CharField(max_length=100)

    description = models.TextField(blank=True)

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=Decimal("0.00"),
        validators=[MinValueValidator(Decimal("0.00"))]
    )

    quantity = models.PositiveIntegerField()

    sold_count = models.PositiveIntegerField(default=0)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def available_quantity(self):
        return self.quantity - self.sold_count

    def __str__(self):
        return f"{self.event.title} - {self.name}"
