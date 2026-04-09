from django.urls import path
from .views import idea_list

urlpatterns = [
    path('', idea_list, name='idea_list'),
]
