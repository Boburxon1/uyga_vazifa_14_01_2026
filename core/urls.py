from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from .views import ApiRootView

urlpatterns = [
    #rut
    path('', ApiRootView.as_view(), name='api-root'),

    #svager
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path(
        'api/schema/swagger-ui/',
        SpectacularSwaggerView.as_view(url_name='schema'),
        name='swagger-ui'
    ),

    #applar
    path('auth/', include('accounts.urls')),
    path('', include('todo.urls')),
    path('stats/', include('stats.urls')),
]
