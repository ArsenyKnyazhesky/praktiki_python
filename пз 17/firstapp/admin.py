from django.contrib import admin

from .models import (Account, AudioFile, Course, File, Image, Person, Student,
                     User, VideoFile)

for model in (Course, Student, User, Account, Person, Image, File, VideoFile,
              AudioFile):
    admin.site.register(model)
