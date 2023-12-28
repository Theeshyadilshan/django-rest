from home.views import index,person,login,PersonAPI,PersonViewSet,RegisterAPI,LoginAPI

from django.contrib import admin
from django.urls import path,include
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'people', PersonViewSet,basename='people')


urlpatterns = [
    path('',include(router.urls)),
    path('index/', index),
    path('person/', person),
    path('login/', login),
    path('person-class/', PersonAPI.as_view()),
    path('register/', RegisterAPI.as_view()),
    path('login-api/', LoginAPI.as_view()),
]