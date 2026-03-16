from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from users.views import login_with_token, logout_user

schema_view = get_schema_view(
    openapi.Info(
        title="Clima API",
        default_version='v1',
        description="Documentación de la API de Clima - Consulta el clima, guarda favoritos y gestiona tu historial",
        terms_of_service="https://www.google.com/policies/terms/",
        contact=openapi.Contact(email="soporte@clima.com"),
        license=openapi.License(name="BSD License"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/login/', login_with_token, name='login'),
    path('api/logout/', logout_user, name='logout'),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/users/', include('users.urls')),
    path('api/weather/', include('weather.urls')),
    path('docs/swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('docs/redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
    path('docs/schema.json', schema_view.without_ui(cache_timeout=0), name='schema-json'),
]
