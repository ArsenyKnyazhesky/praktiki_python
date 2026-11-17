from django.contrib.auth.models import User
from django.db import models


class Capital(models.Model):
    capital_city = models.CharField(max_length=200)
    capital_population = models.IntegerField()
    author = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.capital_city
