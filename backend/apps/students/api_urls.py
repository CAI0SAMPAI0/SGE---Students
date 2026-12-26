from django.urls import path
from .api_views import StudentListCreateAPIView, StudentDetailAPIView, StudentViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register("", StudentViewSet, basename="student")

urlpatterns = router.urls
