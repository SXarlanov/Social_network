from django.db import models
from django.contrib.auth import get_user_model
import datetime
START_DATE = datetime.date(1854, 7, 7)
END_TIME = datetime.date(1854, 7, 24)

User = get_user_model()


class Group(models.Model):
    title = models.CharField()
    slug = models.CharField(max_length=20)
    description = models.TextField()

    def __str__(self):
        return self.title


class Post(models.Model):
    text = models.TextField()
    group = models.ForeignKey(
        Group,
        blank=True,
        null=True,
        on_delete=models.CASCADE,
        related_name='group_posts'
        )
    pub_date = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='posts'
    )

    def __str__(self):
        return self.text[:20]
