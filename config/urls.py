from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', lambda request: redirect('liste_articles')),  # ← redirige vers articles
    path('', include('Boutique.urls')),
    path('accounts/', include('django.contrib.auth.urls')),
]