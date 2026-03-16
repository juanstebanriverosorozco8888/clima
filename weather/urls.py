from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import FavoriteCityViewSet, ClimateQueryViewSet

router = DefaultRouter()
router.register(r'favorites', FavoriteCityViewSet, basename='favorite-city')
router.register(r'climate', ClimateQueryViewSet, basename='climate')

urlpatterns = [
    path('', include(router.urls)),
]
