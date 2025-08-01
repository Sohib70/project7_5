from django.urls import path
from .views import OquvmarkazListCreate,OquvmazkarDetailUpdateDelete


urlpatterns = [
    path('',OquvmarkazListCreate.as_view(),name='list-create'),
    path("u/<int:pk>/",OquvmazkarDetailUpdateDelete.as_view(),name='dud')

]