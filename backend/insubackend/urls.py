from django.urls import path
from .views import sendEmail

urlpatterns = [
    path('insubackend/',sendEmail.as_view(), name='send_email'),
]