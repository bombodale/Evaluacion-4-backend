from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
    SpectacularRedocView,
)

urlpatterns = [
    path('', views.inicio, name='home'),
    path('tienda/', views.inicio, name='inicio'),
    path('crear/', views.crear, name='crear'),
    path('detalle/<int:moto_id>/', views.detalle, name='detalle'),
    path('editar/<int:moto_id>/', views.editar, name='editar'),
    path('eliminar/<int:moto_id>/', views.eliminar, name='eliminar'),
    path(
        "login/",
        auth_views.LoginView.as_view(template_name="motosapp/login.html"),
        name="login",
    ),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),

    # API endpoints
    path("api/modelos/", views.ModeloListaAPI.as_view(), name="api_modelos"),
    path(
        "api/modelos/<int:modelo_id>/",
        views.ModeloDetalleAPI.as_view(),
        name="api_modelo_detalle",
    ),

    # JWT
    path("api/token/", TokenObtainPairView.as_view(), name="api_token"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="api_token_refresh"),

    # API documentation
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
]