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
from clientfindit import client_views

urlpatterns = [

    path('clientdashboard/', client_views.dashboard),
    path('clientregister/', client_views.register),
    path('clientlogin/', client_views.login),
    path('clientforget/', client_views.forget),
    path('clientreset/', client_views.reset),
    path('clientquestions/', client_views.questions),
    path('clientquestions/<int:id>', client_views.questions),

    path('clientanswers/<int:id>/', client_views.answers),
    path('clientpostans/<int:id>/', client_views.postanswers),
    path('clientpostques/', client_views.postquestions),
    path('posvote/', client_views.posvote),
    path('negvote/', client_views.negvote),
    path('clientsubs/', client_views.subscription),
    path('clientbooks/',client_views.book),
    path('clientwishlists/',client_views.wishlists),
    path('deletebooks/<int:id>/', client_views.deletebooks),
    path('clientvideos/',client_views.video),
    path('clientsuccess/<int:id>/',client_views.success),
    path('clientq/',client_views.load_menu),
    path('clientmyques/',client_views.myques),
    path('clientmyans/',client_views.myans),
    path('clientfavans/',client_views.favouriteans),
    path('clientaddfav/<int:id>/',client_views.addfav),
    path('delfav/<int:id>/',client_views.delfav),
    path('clientexpertpro/<int:id>',client_views.expert_profile),
    path('clientchangepass/',client_views.changepass),
    path('clientprofile/',client_views.client_profile),
    path('clientcontact/',client_views.contact),
    path('clientfeedback/',client_views.feedbacks),
    # path('clientupdate/',client_views.uploadimg),
    # path('delexpert/<int:id>/', client_views.delexpert),


    path('clientlogout/',client_views.logout),
]