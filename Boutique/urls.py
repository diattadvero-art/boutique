from django.urls import path
from . import views

urlpatterns = [
    path('articles/', views.liste_articles, name='liste_articles'),
    path('articles/<int:pk>/', views.detail_article, name='detail_article'),
    path('articles/ajouter/', views.ajouter_article, name='ajouter_article'),
    path('articles/<int:pk>/supprimer/', views.supprimer_article, name='supprimer_article'),
    path('articles/<int:pk>/modifier/', views.modifier_article, name='modifier_article'),
    path('dashboard/', views.dashboard, name='dashboard'),
]