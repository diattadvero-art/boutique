from django.contrib import admin
from .models import Article

class ArticleAdmin(admin.ModelAdmin):
    list_display = ['nom', 'prix','mesure','stock',  'description']

admin.site.register(Article, ArticleAdmin)