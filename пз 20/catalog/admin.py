from django.contrib import admin
from django.utils.html import format_html
# from django.utils.safestring import mark_safe  (второй вариант показа фото)

from .models import Author, Book, BookInstance, Genre, Language, Publisher, Status


def photo_html(photo):
    """Миниатюра изображения для административной панели."""
    if not photo:
        return "—"
    return format_html('<img src="{}" style="max-height: 100px;">', photo.url)


# Определяем класс AuthorAdmin для авторов книг
@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('last_name', 'first_name', 'date_of_birth', 'photo',
                    'show_photo')
    fields = ['last_name', 'first_name', ('date_of_birth', 'photo'), 'about']
    readonly_fields = ["show_photo"]

    def show_photo(self, obj):
        return photo_html(obj.photo)

    show_photo.short_description = 'Фото'


# Встроенное редактирование экземпляров на странице книги
class BooksInstanceInline(admin.TabularInline):
    model = BookInstance


# Регистрируем класс BookAdmin для книг
@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'genre', 'language', 'display_author',
                    'show_photo')
    list_filter = ('genre', 'author')
    inlines = [BooksInstanceInline]

    def show_photo(self, obj):
        return photo_html(obj.photo)

    show_photo.short_description = 'Обложка'


# Регистрируем класс BookInstanceAdmin для экземпляров книг
@admin.register(BookInstance)
class BookInstanceAdmin(admin.ModelAdmin):
    list_display = ('book', 'status', 'borrower', 'due_back', 'id')
    list_filter = ('book', 'status')
    fieldsets = (
        ('Экземпляр книги', {
            'fields': ('book', 'inv_nom')}),
        ('Статус и окончание его действия', {
            'fields': ('status', 'due_back', 'borrower')}),
    )


admin.site.register(Genre)
admin.site.register(Language)
admin.site.register(Publisher)
admin.site.register(Status)
