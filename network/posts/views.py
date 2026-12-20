from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from .models import Post, Group
from django.contrib.auth import get_user_model
import datetime

User = get_user_model()

start_date = datetime.date(1854, 7, 7)
end_date = datetime.date(1854, 7, 24)


def index(request):
    # Одна строка вместо тысячи слов на SQL:
    # в переменную posts будет сохранена выборка из 10 объектов модели Post,
    # отсортированных по полю pub_date по убыванию (от больших значений к меньшим)
    posts = Post.objects.filter(
            author__username='leo',
            text__icontains='утро',
            pub_date__gte=start_date,
            pub_date__lte=end_date,
        ).order_by('-pub_date')[:10]
    # В словаре context отправляем информацию в шаблон
    context = {
        'posts': posts,
    }
    return render(request, 'posts/index.html', context)


def group_posts(request, group_name):

    group = get_object_or_404(Group, slug=group_name)
    posts = Post.objects.filter(group=group)
    context = {
            'posts': posts,
        }
    return render(request, 'posts/index.html', context)


# Create your views here.
