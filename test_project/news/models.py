from django.db import models

# Опис структури бази даних
class Articles(models.Model):
    title = models.CharField('Назва', max_length=50)
    anons = models.CharField('Анонс', max_length=250)
    full_text = models.TextField('Стаття')
    date = models.DateTimeField('Дата публікації')

    def __str__(self):
        return self.title # для красивого виводу в адмінці

    class Meta:
        verbose_name = 'Новина'  # Назва в однині
        verbose_name_plural = 'Новини'  # Назва в множині

    def get_absolute_url(self):
        return f'/news/{self.id}'