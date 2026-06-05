from django.urls import path
from .views import *

urlpatterns = [
    path('', FurnitureList.as_view(), name='furniture-list'),
    path('create/', FurnitureCreate.as_view(), name='furniture-create'),
    path('<int:pk>/', FurnitureDetail.as_view(), name='furniture-detail'),
    path('<int:pk>/update/', FurnitureUpdate.as_view(), name='furniture-update'),
    path('<int:pk>/delete/', FurnitureDelete.as_view(), name='furniture-delete'),
]