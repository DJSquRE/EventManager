
from rest_framework import serializers
from .models import Event,RegistrationField,TicketCategory
class EventSerializer(serializers.ModelSerializer):

    class Meta:
        model = Event
        fields = [
            "id",
            "title",
            "description",
            "venue",
            "start_date",
            "end_date",
            "slug",
            "is_published",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "id",
            "slug",
            "created_at",
            "updated_at",
        ]

    def validate(self, data):
        start = data.get(
            "start_date",
            getattr(self.instance, "start_date", None)
        )
        end = data.get(
            "end_date",
            getattr(self.instance, "end_date", None)
        )

        if start and end and end <= start:
            raise serializers.ValidationError(
                "End date must be after start date."
            )

        return data


from .models import PageSection


class PageSectionSerializer(serializers.ModelSerializer):

    class Meta:
        model = PageSection
        fields = [
            "id",
            "event",
            "section_type",
            "heading",
            "content",
            "position",
            "is_visible",
            "created_at",
        ]
        read_only_fields = ["id", "created_at"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        request = self.context.get("request")

        if request and request.user.is_authenticated:
            self.fields["event"].queryset = Event.objects.filter(
                organization__owner=request.user
            )


class RegistrationFieldSerializer(serializers.ModelSerializer):

    class Meta:
        model = RegistrationField
        fields = [
            "id",
            "event",
            "label",
            "field_type",
            "placeholder",
            "options",
            "is_required",
            "position",
        ]
        read_only_fields = ["id"]

    def validate(self, data):
        field_type = data.get(
            "field_type",
            getattr(self.instance, "field_type", None)
        )

        options = data.get(
            "options",
            getattr(self.instance, "options", [])
        )

        if field_type == "dropdown" and not options:
            raise serializers.ValidationError({
                "options": "Dropdown fields require at least one option."
            })

        return data

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        request = self.context.get("request")

        if request and request.user.is_authenticated:
            self.fields["event"].queryset = Event.objects.filter(
                organization__owner=request.user
            )


class TicketCategorySerializer(serializers.ModelSerializer):

    available_quantity = serializers.IntegerField(read_only=True)

    class Meta:
        model = TicketCategory
        fields = [
            "id",
            "event",
            "name",
            "description",
            "price",
            "quantity",
            "sold_count",
            "available_quantity",
            "is_active",
            "created_at",
        ]

        read_only_fields = [
            "id",
            "sold_count",
            "available_quantity",
            "created_at",
        ]

    def validate_quantity(self, value):
        if self.instance and value < self.instance.sold_count:
            raise serializers.ValidationError(
                "Quantity cannot be less than tickets already sold."
            )
        return value

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        request = self.context.get("request")

        if request and request.user.is_authenticated:
            self.fields["event"].queryset = Event.objects.filter(
                organization__owner=request.user
            )
