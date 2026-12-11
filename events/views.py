
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Event,TicketCategory,PageSection,RegistrationField
from .serializers import EventSerializer,PageSectionSerializer,RegistrationFieldSerializer,TicketCategorySerializer

class EventViewSet(viewsets.ModelViewSet):
    serializer_class = EventSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Event.objects.filter(
            organization__owner=self.request.user
        )

    def perform_create(self, serializer):
        serializer.save(
            organization=self.request.user.organization
        )


class PageSectionViewSet(viewsets.ModelViewSet):

    serializer_class = PageSectionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return PageSection.objects.filter(
            event__organization__owner=self.request.user
        )


class RegistrationFieldViewSet(viewsets.ModelViewSet):

    serializer_class = RegistrationFieldSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return RegistrationField.objects.filter(
            event__organization__owner=self.request.user
        )


class TicketCategoryViewSet(viewsets.ModelViewSet):

    serializer_class = TicketCategorySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return TicketCategory.objects.filter(
            event__organization__owner=self.request.user
        )
