"""
URL configuration for laa project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from cam.views import studentPage, homePage, listPage, viewPage, deleteStudent

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', homePage, name="home"),
    path('student/', studentPage, name="student"),
    path('list/', listPage, name="list"),
    path('view/<int:student_id>/', viewPage, name="viewPage"),
    path('delete/<int:student_id>/',deleteStudent, name='delete_student'),
]