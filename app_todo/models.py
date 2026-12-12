from django.contrib.auth.models import User
from django.db import models


class TodoModel(models.Model):
    title = models.CharField('Название', max_length=100)
    content = models.TextField('Описание')
    is_done = models.BooleanField('Выполнено', default=False)
    important = models.BooleanField('В приоритете', default=False)
    created_at = models.DateTimeField('Создание', auto_now_add=True)
    updated_at = models.DateTimeField('Изменение', auto_now=True)
    user=models.ForeignKey(User, on_delete=models.CASCADE, related_name='todos')

    class Meta:
        db_table = 'todo'
        ordering = ['-created_at']

    def __str__(self):
        return self.title[:30]
