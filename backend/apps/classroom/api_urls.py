from rest_framework.routers import SimpleRouter
from .api_views import ClassroomViewSet, EnrollmentViewSet

router = SimpleRouter()
router.register("classrooms", ClassroomViewSet, basename="classroom")
router.register("enrollments", EnrollmentViewSet, basename="enrollment")

urlpatterns = router.urls
