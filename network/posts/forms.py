from .models import Post  # Импортируем модель, чтобы связать с ней форму
from django import forms


class PostForm(forms.ModelForm):
    class Meta:
        # Эта форма будет работать с моделью Book
        model = Post

        # Здесь перечислим поля модели, которые должны отображаться в веб-форме;
        # при необходимости можно вывести в веб-форму только часть полей из модели.
        fields = ('text', 'group', 'author')