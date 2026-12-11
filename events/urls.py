
from rest_framework.routers import DefaultRouter
from .views import (
    EventViewSet,
    PageSectionViewSet,
    RegistrationFieldViewSet,
    TicketCategoryViewSet,
)

router = DefaultRouter()

router.register("events", EventViewSet, basename="event")
router.register("sections", PageSectionViewSet, basename="section")

router.register(
    "registration-fields",
    RegistrationFieldViewSet,
    basename="registration-field"
)
router.register(
    "ticket-categories",
    TicketCategoryViewSet,
    basename="ticket-category"
)
urlpatterns = router.urls


