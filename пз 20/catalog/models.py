from datetime import date

from django.contrib.auth.models import User
from django.db import models


class Genre(models.Model):
    name = models.CharField(max_length=200, verbose_name="Жанр книги",
                            help_text="Введите жанр книги")

    class Meta:
        verbose_name = "жанр"
        verbose_name_plural = "жанры"
        ordering = ['name']

    def __str__(self):
        return self.name


class Language(models.Model):
    name = models.CharField(max_length=20, verbose_name="Язык книги",
                            help_text="Введите язык книги")

    class Meta:
        verbose_name = "язык"
        verbose_name_plural = "языки"
        ordering = ['name']

    def __str__(self):
        return self.name


class Publisher(models.Model):
    name = models.CharField(max_length=30, verbose_name="Издательство",
                            help_text="Введите издательство")

    class Meta:
        verbose_name = "издательство"
        verbose_name_plural = "издательства"
        ordering = ['name']

    def __str__(self):
        return self.name


class Status(models.Model):
    name = models.CharField(max_length=20, verbose_name="Статус экземпляра книги",
                            help_text="Введите статус экземпляра книги")

    class Meta:
        verbose_name = "статус"
        verbose_name_plural = "статусы"

    def __str__(self):
        return self.name


class Author(models.Model):
    first_name = models.CharField(max_length=100, verbose_name="Имя автора",
                                  help_text="Введите имя автора")
    last_name = models.CharField(max_length=100, verbose_name="Фамилия автора",
                                 help_text="Введите фамилию автора")
    date_of_birth = models.DateField(verbose_name="Дата рождения",
                                     help_text="Введите дату рождения",
                                     null=True, blank=True)
    about = models.TextField(max_length=1000, verbose_name="Краткие сведения об авторе",
                             help_text="Введите краткие сведения об авторе",
                             blank=True)
    photo = models.ImageField(upload_to='images', verbose_name="Фото автора",
                              help_text="Введите фото автора",
                              null=True, blank=True)

    class Meta:
        verbose_name = "автор"
        verbose_name_plural = "авторы"

    def __str__(self):
        return self.last_name


class Book(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название книги",
                             help_text="Введите название книги")
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE,
                              verbose_name="Жанр книги",
                              help_text="Выберите жанр книги",
                              null=True)
    language = models.ForeignKey(Language, on_delete=models.CASCADE,
                                 verbose_name="Язык книги",
                                 help_text="Выберите язык книги",
                                 null=True)
    publisher = models.ForeignKey(Publisher, on_delete=models.CASCADE,
                                  verbose_name="Издательство",
                                  help_text="Выберите издательство",
                                  null=True)
    author = models.ManyToManyField(Author, verbose_name="Автор книги",
                                    help_text="Выберите автора (авторов) книги")
    summary = models.TextField(max_length=1000,
                               verbose_name="Аннотация книги",
                               help_text="Введите краткое описание книги")
    isbn = models.CharField(max_length=13, verbose_name="ISBN книги",
                            help_text="Должно содержать 13 символов")
    price = models.DecimalField(decimal_places=2, max_digits=7,
                                verbose_name="Цена (руб.)",
                                help_text="Введите цену книги")
    photo = models.ImageField(upload_to='images',
                              verbose_name="Изображение обложки",
                              help_text="Введите изображение обложки",
                              null=True, blank=True)

    class Meta:
        verbose_name = "книга"
        verbose_name_plural = "книги"

    # функция формирования списка авторов
    def display_author(self):
        return ', '.join([author.last_name for author in self.author.order_by('last_name')])

    display_author.short_description = 'Авторы'

    def __str__(self):
        return self.title


class BookInstance(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, null=True,
                             verbose_name="Название книги")
    inv_nom = models.CharField(max_length=20, null=True,
                               verbose_name="Инвентарный номер",
                               help_text="Введите инвентарный номер экземпляра")
    status = models.ForeignKey(Status, on_delete=models.CASCADE, null=True,
                               verbose_name="Статус экземпляра книги",
                               help_text="Изменить состояние экземпляра")
    due_back = models.DateField(null=True, blank=True,
                                verbose_name="Дата окончания статуса",
                                help_text="Введите конец срока статуса")
    # «один пользователь — несколько экземпляров книг»
    borrower = models.ForeignKey(User, on_delete=models.SET_NULL,
                                 null=True, blank=True,
                                 verbose_name="Заказчик",
                                 help_text="Выберите заказчика книги")

    class Meta:
        verbose_name = "экземпляр книги"
        verbose_name_plural = "экземпляры книг"
        ordering = ['due_back']

    def __str__(self):
        return '%s %s %s' % (self.inv_nom, self.book.title, self.status)

    @property
    def is_overdue(self):
        """Истина, если срок возврата экземпляра книги уже прошёл."""
        if self.due_back and date.today() > self.due_back:
            return True
        return False
