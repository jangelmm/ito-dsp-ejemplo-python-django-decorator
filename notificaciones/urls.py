from django.urls import path
from . import views

urlpatterns = [
    path('', views.enviar_notificacion),  # URL base de la app
]