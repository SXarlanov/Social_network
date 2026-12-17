from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from .models import Post, Group

def index(request):
    # Одна строка вместо тысячи слов на SQL:
    # в переменную posts будет сохранена выборка из 10 объектов модели Post,
    # отсортированных по полю pub_date по убыванию (от больших значений к меньшим)
    posts = Post.objects.order_by('-pub_date')[:10]
    # В словаре context отправляем информацию в шаблон
    context = {
        'posts': posts,
    }
    return render(request, 'posts/index.html', context)


def group_posts(request, group_name):
    # group = Group.objects.filter(slug=group_name).first()
    group = get_object_or_404(Group, slug=group_name)
    # if group is None:
    #     return HttpResponse('Нет такой группы', status=404)
    posts = Post.objects.filter(group=group)
    context = {
            'posts': posts,
        }
    return render(request, 'posts/index.html', context)


# Create your views here.
