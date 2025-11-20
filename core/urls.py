from django.urls import path, include
from rest_framework.routers import DefaultRouter
from core.views import QuoteViewSet, RandomQuoteAPIView, RegisterView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
router = DefaultRouter()
router.register(r"quotes", QuoteViewSet, basename="quote")
urlpatterns = [
    path("api/register/", RegisterView.as_view(), name="register"),
    path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("api/quotes/random/", RandomQuoteAPIView.as_view(), name="random-quote"),
    path("api/", include(router.urls)),
]