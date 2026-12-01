"""helpdesk URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('createForm/', views.createForm, name='create'),
    path('add/', views.addTicket, name='add'),
    path('editForm/', views.editForm, name='edit'),
    path('edit/', views.editTicket, name='edited'),
    path('ConfirmDelete/', views.ticketConfirmDelete, name='confirm'),
    path('delete/', views.ticketDelete, name='delete'),
    path('detail/', views.ticketDetail, name='detail'),
]
