from django.urls import path
from .api_views import AssessmentViewSet, GradeViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register("", AssessmentViewSet, basename="assessment")
router.register("", GradeViewSet, basename="grade")

urlpatterns = router.urls
