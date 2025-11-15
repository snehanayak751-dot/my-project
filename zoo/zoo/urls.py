"""
URL configuration for zoo project.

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
from . import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.display_landing,name='mysore zoo'),
    path('tiger/',views.display_tiger,name='tiger'),
    path('lion/',views.display_lion,name='lion'),
    path('cheetah/',views.display_cheetah,name="cheetah"),
    path('monkey/',views.display_monkey,name="monkey"),
    path('elephant/',views.display_elephant,name="elephant"),
    path('giraffe/',views.display_giraffe,name="giraffe"),
    path('animals/',views.animal_data,name="animal data"),
    path('login/',views.login,name="login"),
     path('signup/',views.signup,name="signup"),
    path('fetch_animal/', views.fetch_animal, name="fetch_animal"),
     path('add_animals/',views.add_animals,name="animal data"),
      path('update_animals/',views.update_animals,name="animal data"),
       path('fetch_donar/', views.fetch_donar, name="fetch_donar"),
     path('add_donar/',views.add_donar,name="animal donar"),
      path('update_donars/',views.update_donars,name="animal donar"),
    path('fetch_caretaker/', views.fetch_caretaker, name="fetch_caretaker"),
     path('add_caretaker/',views.add_caretaker,name="animal caretaker"),
      path('update_caretaker/',views.update_caretaker,name="animal caretaker"),




]
