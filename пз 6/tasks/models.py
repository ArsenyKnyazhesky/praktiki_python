from django.db import models
from django.contrib.auth.models import User


class Category(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField("Название", max_length=100)

    def __str__(self):
        return self.name


class Task(models.Model):
    STATUS = [("new", "Новая"), ("work", "В работе"), ("done", "Выполнена")]
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField("Название", max_length=200)
    description = models.TextField("Описание", blank=True)
    category = models.ForeignKey(Category, null=True, blank=True,
                                 on_delete=models.SET_NULL, verbose_name="Категория")
    status = models.CharField("Статус", max_length=10, choices=STATUS, default="new")
    deadline = models.DateField("Срок", null=True, blank=True)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title