from django.urls import path 
from . import views

urlpatterns = [
    path('',views.index, name='index'),
    path('novoUsuario/',views.novo_usuario, name='novo_usuario'),
]