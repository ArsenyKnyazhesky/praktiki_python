from django import forms
from django.conf import settings

# Папка с файлами для FilePathField (аналог C:/my_doc/ из методички)
MY_DOC = str(settings.BASE_DIR / "my_doc")


class FileFieldForm(forms.Form):
    file = forms.FileField(label="Файл")


class FilePathFieldForm(forms.Form):
    file_path = forms.FilePathField(label="Выберите файл", path=MY_DOC)


class FilePathFieldFoldersForm(forms.Form):
    # allow_files / allow_folders — булевы значения (True), а не строки
    file_path = forms.FilePathField(label="Выберите файл", path=MY_DOC,
                                    allow_files=True, allow_folders=True)


class FloatFieldForm(forms.Form):
    num = forms.FloatField(label="Введите число")


class GenericIPAddressFieldForm(forms.Form):
    ip_adres = forms.GenericIPAddressField(
        label="IP адрес", help_text="Пример формата 192.0.2.0")


class ImageFieldForm(forms.Form):
    file = forms.ImageField(label="Изображение")


class IntegerFieldForm(forms.Form):
    num = forms.IntegerField(label="Введите целое число")


class JSONFieldForm(forms.Form):
    num = forms.JSONField(label="Данные формата JSON")


class MultipleChoiceFieldForm(forms.Form):
    country = forms.MultipleChoiceField(
        label="Выберите страны",
        choices=((1, "Англия"), (2, "Германия"), (3, "Испания"), (4, "Россия")))


class NullBooleanFieldForm(forms.Form):
    vyb = forms.NullBooleanField(label="Вы поедете в Сочи этим летом?")


class RegexFieldForm(forms.Form):
    reg_text = forms.RegexField(label="Текст", regex="^[0-9][A-F][0-9]$")


class SlugFieldForm(forms.Form):
    slug_text = forms.SlugField(label="Введите текст")


class TimeFieldForm(forms.Form):
    # В методичке по ошибке стоит DateField; для времени нужен TimeField
    time = forms.TimeField(label="Введите время",
                           help_text="Например 14:30 или 14:30:59")


class TypedChoiceFieldForm(forms.Form):
    city = forms.TypedChoiceField(
        label="Выберите город", empty_value=None, coerce=int,
        choices=((1, "Москва"), (2, "Воронеж"), (3, "Курск")))


class TypedMultipleChoiceFieldForm(forms.Form):
    city = forms.TypedMultipleChoiceField(
        label="Выберите город", empty_value=None, coerce=int,
        choices=((1, "Москва"), (2, "Воронеж"), (3, "Курск"), (4, "Томск")))


class URLFieldForm(forms.Form):
    url_text = forms.URLField(label="Введите URL",
                              help_text="Например http://www.yandex.ru")


class UUIDFieldForm(forms.Form):
    uuid_text = forms.UUIDField(
        label="Введите UUID",
        help_text="Формат xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx")
