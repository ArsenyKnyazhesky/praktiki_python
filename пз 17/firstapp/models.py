from django.db import models
from django.core.validators import FileExtensionValidator


# ---------- Связь «многие ко многим» ----------
class Course(models.Model):
    name = models.CharField(max_length=30, verbose_name="Название курса")

    class Meta:
        verbose_name = "курс"
        verbose_name_plural = "курсы"

    def __str__(self):
        return self.name


class Student(models.Model):
    name = models.CharField(max_length=30, verbose_name="Имя студента")
    courses = models.ManyToManyField(Course, verbose_name="Курсы",
                                     blank=True)

    class Meta:
        verbose_name = "студент"
        verbose_name_plural = "студенты"

    def __str__(self):
        return self.name


# ---------- Связь «один к одному» ----------
class User(models.Model):
    name = models.CharField(max_length=20, verbose_name="Имя пользователя")

    class Meta:
        verbose_name = "пользователь"
        verbose_name_plural = "пользователи"

    def __str__(self):
        return self.name


class Account(models.Model):
    login = models.CharField(max_length=20, verbose_name="Логин")
    password = models.CharField(max_length=20, verbose_name="Пароль")
    user = models.OneToOneField(User, on_delete=models.CASCADE,
                                primary_key=True, verbose_name="Пользователь")

    class Meta:
        verbose_name = "учётная запись"
        verbose_name_plural = "учётные записи"

    def __str__(self):
        return self.login


# ---------- Клиенты (чтение, запись, редактирование, удаление) ----------
class Person(models.Model):
    name = models.CharField(max_length=20, verbose_name="Имя клиента")
    age = models.IntegerField(verbose_name="Возраст клиента")
    # менеджер с осмысленным именем вместо стандартного objects
    object_person = models.Manager()

    class Meta:
        verbose_name = "клиент"
        verbose_name_plural = "клиенты"

    def __str__(self):
        return self.name


# ---------- Загрузка изображений ----------
class Image(models.Model):
    title = models.CharField(max_length=100, null=False,
                             verbose_name="Описание изображения")
    image = models.ImageField(upload_to='images',
                              verbose_name="Файл с изображением",
                              null=True, blank=True)
    obj_img = models.Manager()

    class Meta:
        verbose_name = "изображение"
        verbose_name_plural = "изображения"

    def __str__(self):
        return self.title


# ---------- Загрузка файлов PDF ----------
class File(models.Model):
    title = models.CharField(max_length=100,
                             verbose_name="Описание файла")
    file = models.FileField(upload_to='files',
                            verbose_name="Файл PDF",
                            validators=[FileExtensionValidator(['pdf'])],
                            null=True, blank=True)

    class Meta:
        verbose_name = "файл PDF"
        verbose_name_plural = "файлы PDF"

    def __str__(self):
        return self.title


# ---------- Загрузка видеофайлов ----------
class VideoFile(models.Model):
    title = models.CharField(max_length=100,
                             verbose_name="Описание файла")
    file = models.FileField(upload_to='videos',
                            verbose_name="Видео файл",
                            validators=[FileExtensionValidator(['mp4'])],
                            null=True, blank=True)
    obj_video = models.Manager()

    class Meta:
        verbose_name = "видеофайл"
        verbose_name_plural = "видеофайлы"

    def __str__(self):
        return self.title


# ---------- Загрузка аудиофайлов ----------
class AudioFile(models.Model):
    title = models.CharField(max_length=100,
                             verbose_name="Описание файла")
    file = models.FileField(upload_to='audios',
                            verbose_name="Аудио файл",
                            validators=[FileExtensionValidator(['mp3'])],
                            null=True, blank=True)
    obj_audio = models.Manager()

    class Meta:
        verbose_name = "аудиофайл"
        verbose_name_plural = "аудиофайлы"

    def __str__(self):
        return self.title
