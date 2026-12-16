from django.shortcuts import render
from django.http import HttpResponse
from .models import Post

def index(request):
    # Одна строка вместо тысячи слов на SQL:
    # в переменную posts будет сохранена выборка из 10 объектов модели Post,
    # отсортированных по полю pub_date по убыванию (от больших значений к меньшим)
    posts = Post.objects.order_by('-pub_date')[:10]
    # В словаре context отправляем информацию в шаблон
    contexr = {
        'posts': posts,
    }
    return render(request, 'posts/index.html', contexr)


def group_posts(request):
    posts = Post.objects.order_by('-pub_date')[:10]
    contexr = {
        'group_name': posts,
    }
    return render(request, 'group_name/all_groups', contexr)


# Create your views here.
