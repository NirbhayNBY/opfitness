from django.urls import path
from .views import trainer_list

urlpatterns = [
    path('trainers/', trainer_list, name='trainers'),
]
