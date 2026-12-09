

from django.shortcuts import render, get_object_or_404, redirect

import blog.forms as forms
import blog.models as models
from blog.models import News


def home(request):
    news_list = models.News.objects.all()
    search = request.GET.get("search")
    if search:
        news_list = news_list.filter(title__icontains=search)
    context = {
        'news_list': news_list,
    }

    return render(request, 'index.html', context)


def news_detail_view(request, news_id):
    news = get_object_or_404(models.News, id=news_id)
    news.view_count += 1
    news.save()

    if request.method == "POST":
        form = forms.CommentForm(request.POST)
        print(request.POST)
        if form.is_valid():
            instance = form.save(commit=False)
            instance.news = news
            instance.save()
            return redirect(f"/news/detail/{news.id}")
    form = forms.CommentForm()
    context = {
        'news': news,
        'form': form,
    }
    return render(request, 'news/detail.html', context)

def news_category_list(request, category_id):
    news_list = models.News.objects.filter(category_id=category_id)
    search = request.GET.get("search")
    if search:
        news_list = news_list.filter(title__icontains=search)
    context = {
        'news_list': news_list,
    }
    return render(request, "news/category_list.html", context)