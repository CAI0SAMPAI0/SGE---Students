from rest_framework.routers import SimpleRouter
from .api_views import AssessmentViewSet, GradeViewSet

router = SimpleRouter()
router.register("assessments", AssessmentViewSet, basename="assessment")
router.register("grades", GradeViewSet, basename="grade")

urlpatterns = router.urls
