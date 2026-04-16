from django.contrib import admin
from django.urls import path
from . import views   # ini sekarang sudah benar karena kamu pakai views di project

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index),
]