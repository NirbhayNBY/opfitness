from django.urls import path
from .views import membership_list

urlpatterns = [
    path('membership/', membership_list, name='membership'),
]
