from django.contrib import admin
from django.urls import path, include

# Import your custom JWT view!
from accounts.views import MyTokenObtainPairView
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/assignment/', include('assignment.urls')),
    path('api/academics/', include('academics.urls')),
    path('api/accounts/', include('accounts.urls')),
    path('api/org/', include('org.urls')),
    path('api/student/', include('student.urls')), 
    path('api/transaction/', include('transaction.urls')),
    # JWT Authentication Endpoints
    path('api/token/', MyTokenObtainPairView.as_view(), name='token_obtain_pair'),  # USE YOUR CUSTOM VIEW
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
