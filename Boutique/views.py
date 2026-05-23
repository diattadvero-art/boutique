from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Avg, Max, Min
from .models import Article
from .forms import ArticleForm

@login_required
def liste_articles(request):
    recherche = request.GET.get('recherche', '')
    if recherche:
        articles = Article.objects.filter(nom__icontains=recherche)
    else:
        articles = Article.objects.all()
    return render(request, 'boutique/liste_article.html', {'articles': articles, 'recherche': recherche})

@login_required
def detail_article(request, pk):
    article = get_object_or_404(Article, pk=pk)
    return render(request, 'boutique/detail_article.html', {'article': article})

@login_required
def ajouter_article(request):
    form = ArticleForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('liste_articles')
    return render(request, 'boutique/ajouter_article.html', {'form': form})

@login_required
def supprimer_article(request, pk):
    article = get_object_or_404(Article, pk=pk)
    article.delete()
    return redirect('liste_articles')

@login_required
def modifier_article(request, pk):
    article = get_object_or_404(Article, pk=pk)
    form = ArticleForm(request.POST or None, instance=article)
    if form.is_valid():
        form.save()
        return redirect('liste_articles')
    return render(request, 'boutique/modifier_article.html', {'form': form, 'article': article})

@login_required
def dashboard(request):
    total_articles = Article.objects.count()
    total_stock = Article.objects.aggregate(Sum('stock'))['stock__sum'] or 0
    prix_moyen = Article.objects.aggregate(Avg('prix'))['prix__avg'] or 0
    prix_max = Article.objects.aggregate(Max('prix'))['prix__max'] or 0
    prix_min = Article.objects.aggregate(Min('prix'))['prix__min'] or 0
    articles_rupture = Article.objects.filter(stock=0).count()
    articles_recents = Article.objects.order_by('-id')[:5]

    context = {
        'total_articles': total_articles,
        'total_stock': total_stock,
        'prix_moyen': round(prix_moyen, 2),
        'prix_max': prix_max,
        'prix_min': prix_min,
        'articles_rupture': articles_rupture,
        'articles_recents': articles_recents,
    }
    return render(request, 'boutique/dashboard.html', context)