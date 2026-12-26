from django.urls import path
from .api_views import TeacherViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register("", TeacherViewSet, basename="teacher")

urlpatterns = router.urls
