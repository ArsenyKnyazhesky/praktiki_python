from django.db import models
from django.contrib.auth.models import User

class Author(models.Model):
    first_name = models.CharField(max_length=100, help_text="Введите имя автора", verbose_name="Имя")
    last_name = models.CharField(max_length=100, help_text="Введите фамилию автора", verbose_name="Фамилия")
    date_of_birth = models.DateField(null=True, blank=True, verbose_name="Дата рождения")
    date_of_death = models.DateField(null=True, blank=True, verbose_name="Дата смерти")

    def __str__(self):
        return f'{self.last_name}, {self.first_name}'

class BookInstance(models.Model):
    due_back = models.DateField(null=True, blank=True, verbose_name="Дата окончания срока")
    status = models.CharField(max_length=1, blank=True, default='m', verbose_name="Статус")
    borrower = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Заемщик")

    def __str__(self):
        return f'{self.id}'