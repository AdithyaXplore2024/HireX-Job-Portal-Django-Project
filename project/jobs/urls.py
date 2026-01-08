from django.urls import path
from .views import apply_job
from . import views

urlpatterns = [
    path('', views.list_jobs, name='job_list'),
    path('apply/<int:job_id>/', apply_job, name='apply_job'),
]
