from django.urls import path
from . import views
from .views import register

urlpatterns = [
    path('transactions/', views.transaction_list),
    path('register/', register),
    path('transactions/<int:id>/', views.transaction_list),
    path('summary/', views.summary),

]