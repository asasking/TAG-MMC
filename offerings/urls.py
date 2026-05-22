from django.urls import path
from . import views

app_name = 'offerings'

urlpatterns = [
    path('submit/', views.submit_offering, name='submit_offering'),
]
