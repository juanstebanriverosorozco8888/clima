from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserViewSet, current_user_info

router = DefaultRouter()
router.register(r'', UserViewSet, basename='user')

urlpatterns = [
    path('me/', current_user_info, name='current_user_info'),
    path('', include(router.urls)),
]
