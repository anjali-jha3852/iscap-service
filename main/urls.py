
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('iscap-admin/', admin.site.urls),
    path('',include('app.urls')), 
    path('accounts/',include('allauth.urls')),
]
