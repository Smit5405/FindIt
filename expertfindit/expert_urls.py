"""
URL configuration for findit project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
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
from expertfindit import expert_views
from clientfindit import client_views

urlpatterns = [

    path('expertdashboard/', expert_views.dashboard),
    path('expertlogin/', expert_views.login),
    path('expertregister/', expert_views.register),
    path('expertforget/', expert_views.forget),
    path('expertreset/', expert_views.reset),
    path('expertquestions/', expert_views.questions),
    path('expertposans/<int:id>', expert_views.posans),
    path('expertlogout/', expert_views.logout),
    path('expertpro/', expert_views.expert_pro),
    path('expertnotification/', expert_views.viewnotification),
    path('ereport/', expert_views.ereport),
    path('expertanswers/', expert_views.answers),
    path('expertnotif/', expert_views.enotification),
    path('expertkeypref/', expert_views.keywordpref),
]