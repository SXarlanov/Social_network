from django.db import models

# Create your models here.
GENRE_CHOICES = (
    ("R", "Рок"),
    ("E", "Электроника"),
    ("P", "Поп"),
    ("C", "Классика"),
    ("O", "Саундтреки"),
)


class CD(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)
    artist = models.CharField(max_length=40)
    date = models.DateField()
    genre = models.CharField(max_length=1, choices=GENRE_CHOICES)


class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'date', 'artist', 'genre') 
    list_filter = ('date', 'genre')
    empty_value_display = 'пусто'



posts = Posts.objects.select_related(User)