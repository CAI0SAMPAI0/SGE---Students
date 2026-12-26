from django.urls import path
from .api_views import ClassroomViewSet, EnrollmentViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register("", ClassroomViewSet, basename="classroom")
router.register("", EnrollmentViewSet, basename="enrollment")

urlpatterns = router.urls
