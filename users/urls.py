from django.urls import path
from . import views

urlpatterns = [
    path('registration/', views.RegistrationAPIView.as_view()),
    path('authorization/', views.AuthorizationAPIView.as_view()),
    path('confirm/', views.ConfirmAPIView.as_view()),
]


# ===================== FBV urls (старая версия) =====================
#
# urlpatterns = [
#     path('registration/', views.registration_api_view),
#     path('authorization/', views.authorization_api_view),
#     path('confirm/', views.confirm_api_view)
# ]
