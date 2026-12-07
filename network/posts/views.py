from django.shortcuts import render
from django.http import HttpResponse


def index(request):
    template = 'index.html'
    title = 'Наша страница'
    context = {'title': title}
    return render(request, template, context)


def group_posts(request, group_name):
    return HttpResponse(f'Вы на странице группы {group_name}')


# Create your views here.
