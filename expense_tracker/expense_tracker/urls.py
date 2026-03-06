from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView

urlpatterns = [
    path('admin/', admin.site.urls),

    # login API
    path('api/login/', TokenObtainPairView.as_view(), name='login'),

    # transactions APIs
    path('api/', include('transaction.urls')),
]

