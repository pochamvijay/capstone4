from django.contrib import admin
from django.urls import path
from app import views

urlpatterns = [

    path('admin/', admin.site.urls),

    path('', views.home),

    path('add/', views.add),

    path('complete/<int:id>/', views.complete),

    path('undo/<int:id>/', views.undo),

    path('delete/<int:id>/', views.delete),

    path('edit/<int:id>/', views.edit),

]