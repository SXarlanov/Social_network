from django.urls import path

from . import views

app_name = 'posts'

urlpatterns = [
    path('', views.PostView.as_view(), name='index'),
    path('', views.index, name='index'),
    path('group/<slug:group_name>', views.group_posts)
]