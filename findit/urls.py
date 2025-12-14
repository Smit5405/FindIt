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
from django.urls import path,include
from adminfindit import views
from clientfindit import client_urls
from expertfindit import expert_urls
from adminfindit.views import HomeView, ProjectChart
from django.urls import re_path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', views.login),
    # path('register/', views.register),
    path('forget/', views.forget),
    path('reset/', views.reset),
    path('dashboard/', views.dashboard),
    
    path('showusers/', views.showusers),
    path('showexpertusers/', views.showexpertusers),
    
    path('showsubscription/', views.showsubscription),
    path('delsubscription/<int:id>',views.delsubscription),
    path('inssubs/',views.inssubs),
    path('upsubs/<int:id>/', views.upsubs),
    
    path('showexpertpref/', views.showexpertpref),
    
    path('showkeywords/', views.showkeywords),
    path('delkeywords/<int:id>/', views.delkeywords),
    path('inskeywords/', views.inskeywords),
    path('upkeywords/<int:id>/', views.upkeywords),
    
    path('showquestions/', views.showquestions),
    path('delquestions/<int:id>/', views.delquestions),
    path('insquestions/', views.insquestions),
    path('upquestions/<int:id>/', views.upquestions),
    
    path('showanswers/', views.showanswers),
    path('delanswers/<int:id>/', views.delanswers),
    path('insanswers/', views.insanswers),
    path('upanswers/<int:id>/', views.upanswers),
    
    path('showanswervote/', views.showanswervote),
    path('showfavanswers/', views.showfavanswers),
    
    path('showbooks/', views.showbooks),
    path('delbooks/<int:id>/', views.delbooks),
    path('insbooks/', views.insbooks),
    path('upbooks/<int:id>/', views.upbooks),
    
    path('showvideos/', views.showvideos),
    path('delvideos/<int:id>/', views.delvideos),
    path('insvideos/', views.insvideos),
    path('upvideos/<int:id>/', views.upvideos),
    
    path('showwishlist/', views.showwishlist),
    path('shownotifications/', views.shownotifications),
    
    path('showfeedback/', views.showfeedback),
    path('delfeedback/<int:id>/', views.delfeedback),
    path('logout/', views.logout),
    
    path('report1/', views.report1),
    path('report2/', views.report2),
    path('report3/', views.report3),


    re_path(r'chart home', HomeView.as_view(), name='home'),
    re_path(r'^api/chart/data/$', ProjectChart.as_view(), name="api-data"),

    path('adminpro/',views.admin_pro),
    
    
    
    path('clientfindit/',include('clientfindit.client_urls')),
    path('expertfindit/',include('expertfindit.expert_urls')),
]
