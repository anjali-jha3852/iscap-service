from django.urls import path
from . import views
from django.contrib.auth.views import LogoutView


urlpatterns = [
    path('home/', views.home, name='home'), 
    path('', views.login, name='login'),
    path('logout', LogoutView.as_view(), name='logout'), 
    path('courses', views.courses, name='courses'), 
    path('resume', views.resume, name='resume'), 
    path('internship', views.internship, name='internship'), 
    path('certificates', views.certificates, name='certificates'), 
    path('about', views.about, name='about'), 
    path('softskill', views.softskill, name='softskill'), 
    path('codeskill', views.codeskill, name='codeskill'),
    path('accounts/3rdparty/login/cancelled/', views.cancelled, name='socialaccount_login_cancelled'), 

    # google auth

     path('logout', views.logout, name='logout'), 

    ]