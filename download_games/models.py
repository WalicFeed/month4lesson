from django.db import models

class Game(models.Model):
    title = models.CharField(max_length=255, verbose_name='Название игры')
    photo = models.ImageField(upload_to='games', verbose_name='Фото игры')
    description = models.TextField(verbose_name='Описание игры', blank=True)
    url = models.URLField(verbose_name='Ссылка на игру')

    def __str__(self):
        return self.title