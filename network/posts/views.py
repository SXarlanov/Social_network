from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from .models import Post, Group
from django.contrib.auth import get_user_model
import datetime
from django.views.generic.edit import CreateView
from .forms import PostForm

class PostView(CreateView):  # Создаём свой класс, наследуем его от CreateView
    # C какой формой будет работать этот view-класс
    form_class = PostForm  

    # Какой шаблон применить для отображения веб-формы
    template_name = 'posts/index.html'  

    # Куда переадресовать пользователя после того, как он отправит форму
    success_url = '/'

User = get_user_model()

# start_date = datetime.date(1854, 7, 7)
# end_date = datetime.date(1854, 7, 21)


def index(request):
    keyword = request.GET.get("q", None)
    author = User.objects.get(username='leo')
    if keyword:
        posts = Post.objects.filter(
            text__contains=keyword,
            # author=author,
            # text__icontains='утро',
            # pub_date__gte=start_date,
            # pub_date__lte=end_date,
        ).order_by('-pub_date')[:10]
    else:
        posts = Post.objects.select_related('author', 'group').order_by('-pub_date')[:10]

    # В словаре context отправляем информацию в шаблон
    context = {
        'posts': posts,
        'keyword': keyword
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
