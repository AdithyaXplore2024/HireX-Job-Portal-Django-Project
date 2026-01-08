from django.urls import path
from .views import register_jobseeker, check_username, home, user_login, landing_page, job_detail, hide_job, application_success, contact_us
from django.contrib.auth import views as auth_views

urlpatterns = [
     path("", landing_page, name="landing"),
    path("home/", home, name="home"),
    path("register_jobseeker/", register_jobseeker, name="register_jobseeker"),
    path("check-username/", check_username, name="check_username"),
    path("login/", user_login, name="login"),
    path("", landing_page, name="logout"),
    path('job/<int:job_id>/', job_detail, name='job_detail'),
    path('hide_job/<int:job_id>/', hide_job, name='hide_job'),
    path('application-success/', application_success, name='application_success'),
    path('contact/', contact_us, name='contact_us'),
]
