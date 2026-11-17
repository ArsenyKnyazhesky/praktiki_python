from django.contrib import admin

from .models import Account, Course, Image, Person, Student, User

for model in (Course, Student, User, Account, Person, Image):
    admin.site.register(model)
