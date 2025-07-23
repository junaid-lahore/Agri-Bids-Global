from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import SignupViewSet, CustomTokenObtainPairView
from django.http import HttpResponse
from rest_framework_simplejwt.views import TokenRefreshView

router = DefaultRouter()
router.register(r'signup', SignupViewSet, basename='signup')

urlpatterns = [
    path('', include(router.urls)),
    path('api/token/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('welcome/', lambda request: HttpResponse("Welcome to Agribids API")),
]
