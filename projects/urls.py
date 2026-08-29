from django.urls import path
from .import views

urlpatterns = [
    path('', views.portfolio, name='portfolio'),
    path('portfolio_details/<int:project_id>', views.portfolio_details, name='portfolio_details'),
]
